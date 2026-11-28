"""Reverse-osmosis concentrate routing, salt return pipeline and terrace screening."""

import csv
import json
import math

import numpy as np
from osgeo import ogr, osr
from shapely import from_wkb, make_valid, to_wkb
from shapely.geometry import LineString, Point, shape
from shapely.ops import transform as project
from shapely.ops import unary_union

from .basins import footprint
from .dem import ATTR, CACHE, OUT, ROOT, pixel, transform
from .extensions import FLOW, extended_run, fresh_design, loaded_inputs
from .overlays import FROM_UTM, GEO, TO_UTM, WATER_WELLS, csv_write, polygon


def reverse_osmosis(qf, recovery=0.45):
    feed = qf / recovery
    reject = feed - qf
    concentration = (38 * feed - 0.5 * qf) / reject
    return dict(
        permeate_m3s=qf, feed_m3s=feed, concentrate_m3s=reject, concentrate_g_L=concentration
    )


def routing(nodes, g):
    ext = json.loads((OUT / "extensions_results.json").read_text())
    marsh = ext["T2_sites"]["Ouest_10"]
    qf = fresh_design(10)["Qf_m3s"]
    ro = reverse_osmosis(qf)
    cases = []
    for name in ("external", "C2", "C3"):
        br = None if name == "external" else (name, ro["concentrate_m3s"], ro["concentrate_g_L"])
        sim = extended_run(
            50,
            nodes[261],
            nodes[96],
            g,
            marsh=(10, marsh["V_km3"], qf),
            fresh_initial=1.0,
            concentrate=br,
            years=100,
        )
        r = sim["end"]
        assert r["year"] == 100 and sim["status"] == "horizon"
        vals = dict(
            s1_g_L=r["s1_g_L"],
            s2_g_L=r["s2_g_L"],
            s3_g_L=r["s3_g_L"],
            A3_km2=r["A3_km2"],
            total_including_C0_km2=10 + nodes[261]["A"] + nodes[96]["A"] + r["A3_km2"],
            halite_Mt=r["gross_precip_Mt"],
        )
        if not cases:
            base = vals
        cases.append(
            dict(
                injection=name,
                year100=vals,
                delta={k: v - base[k] for k, v in vals.items()},
                max_water_residual=sim["max_relative_water_residual"],
                max_salt_residual=sim["max_relative_salt_residual"],
            )
        )
    old = next(r for r in ext["T2_freshwater"] if r["site"] == "Ouest_10")["simulation"]["year100"]
    assert base["halite_Mt"] == old["gross_precip_Mt"]
    return dict(ro=ro, cases=cases)


def read_geom(db, layer, where=None):
    ly = db.GetLayerByName(layer)
    ly.SetAttributeFilter(where)
    return [from_wkb(bytes(f.GetGeometryRef().ExportToWkb())) for f in ly]


def intake(db):
    return read_geom(
        db,
        "contours",
        "layout='Ouest' AND Q_m3s=50 AND trap='central' AND epoch='equilibre' AND cell=3",
    )[0]


def sample_dem(coords):
    grid = np.load(CACHE / "smooth.npy", mmap_mode="r")
    gt = transform()
    return np.array([float(grid[pixel(p, gt)]) for p in coords])


def axis_segment(start, end):
    d = GEO.inv(*start, *end)[2]
    return [start, *GEO.npts(*start, *end, max(1, int(d / 70))), end]


def pumping(q, D, length_km, z0, z, chain_m):
    speed = 4 * q / (math.pi * D**2)
    gradient = 0.012 / D * speed**2 / (2 * 9.81)
    friction = gradient * length_km * 1000
    lift = max(z) - z0
    # Maintain nonnegative gauge head at every high point, including the outlet.
    head = float(max(np.asarray(z) - z0 + gradient * np.asarray(chain_m)))
    return dict(
        D_m=D,
        velocity_m_s=speed,
        length_km=length_km,
        static_crest_m=float(lift),
        friction_m=friction,
        head_pressurised_m=head,
        power_MW=1200 * 9.81 * q * head / 0.80 / 1e6,
        conservative_MW=1200 * 9.81 * q * (lift + friction) / 0.80 / 1e6,
    )


def pipeline(db, nodes):
    shore = intake(db)
    path = list(read_geom(db, "passages_intercellules", "layout='Ouest'")[0].coords)
    # Start at the first crossing of the terminal equilibrium shoreline from upstream.
    edge = shore.boundary
    for i, (a, b) in enumerate(zip(path, path[1:])):
        cross = LineString([a, b]).intersection(edge)
        if not cross.is_empty:
            pts = list(cross.geoms) if cross.geom_type == "MultiPoint" else [cross]
            p = min(pts, key=Point(a).distance)
            path = list(reversed(path[: i + 1] + [p.coords[0]]))
            break
    else:
        raise ValueError("Transfer alignment misses terminal lake")
    with (OUT / "route_profiles.csv").open() as f:
        coast = [
            (float(r["lon"]), float(r["lat"])) for r in csv.DictReader(f) if r["layout"] == "Ouest"
        ][::-1]
    join = axis_segment(path[-1], coast[0])
    coords = path + join[1:] + coast[1:]
    xp, yp = np.array(coords).T
    ds = GEO.inv(xp[:-1], yp[:-1], xp[1:], yp[1:])[2]
    chain = np.r_[0.0, ds.cumsum()]
    j1 = len(path) - 1
    j2 = len(path) + len(join) - 2
    z = sample_dem(coords)
    eq = next(
        r
        for r in json.loads((OUT / "scenarios_results.json").read_text())
        if (r["layout"], r["Q_m3s"], r["trap"]) == ("Ouest", 50, "central")
    )["fixed_bed"]["equilibrium_analytic"]["z3_m"]
    jmid = min(
        range(len(path)), key=lambda i: Point(path[i]).distance(Point(nodes[96]["spill_lonlat"]))
    )
    graded = np.interp(
        chain,
        [0, chain[jmid], chain[j1], chain[j2], chain[-1]],
        [eq, nodes[96]["z"], nodes[261]["z"], nodes[261]["z"], 0],
    )
    # Tunnel case: preserve terrain along the rest of the existing transfer corridor.
    surface = z.copy()
    surface[0] = eq
    surface[-1] = 0
    tunnel = surface.copy()
    tunnel[j2:] = graded[j2:]
    tunnel[0] = eq
    q = 50 * 38 / 320
    cases = []
    for label, profile in [
        ("tunnel_cotier", tunnel),
        ("surface_crete", surface),
        ("profil_gradue", graded),
    ]:
        for d in [2.0, 2.5, 3.0]:
            row = pumping(q, d, chain[-1] / 1000, eq, profile, chain)
            cases.append(dict(alignment=label, ratio_to_Pmax=row["power_MW"] / 39.1, **row))
    csv_write(
        OUT / "salt_return_profile.csv",
        [
            dict(km=s / 1000, lon=x, lat=y, DEM_m=h, tunnel_m=t, graded_m=g)
            for s, x, y, h, t, g in zip(chain, xp, yp, z, tunnel, graded)
        ],
    )
    return dict(
        source_z_m=eq,
        q_m3s=q,
        length_km=chain[-1] / 1000,
        intercell_km=chain[j1] / 1000,
        connector_km=(chain[j2] - chain[j1]) / 1000,
        coast_km=(chain[-1] - chain[j2]) / 1000,
        coast_crest_m=float(max(z[j2:])),
        max_tunnel_overburden_m=float(max(z[j2:] - graded[j2:])),
        max_graded_above_ground_m=float(max(graded - z)),
        cases=cases,
        mixing=[
            dict(
                target_g_L=s,
                seawater_m3s=q * (320 - s) / (s - 38),
                total_m3s=q * (320 - 38) / (s - 38),
            )
            for s in [50, 70]
        ],
    )


def polys(geom):
    if geom.geom_type == "Polygon":
        return [geom]
    if hasattr(geom, "geoms"):
        return [p for g in geom.geoms for p in polys(g)]
    return []


def osm_wells():
    """Read the bundled OSM wells extract or regenerate it from the Egypt snapshot."""
    import osmium
    from shapely.geometry import Polygon, box, mapping

    path = ROOT / "inputs" / "salt_osm_wells.geojson"
    if not path.exists():
        from .osm_extract import SOURCE

        pbf = CACHE / "egypt.osm.pbf"
        if not pbf.exists():
            import subprocess

            subprocess.run(["curl", "-fLsS", "--retry", "2", SOURCE, "-o", str(pbf)], check=True)
        features = []
        roi = box(25, 28, 30, 31)

        def is_well(tags):
            return (
                tags.get("man_made")
                in {
                    "water_well",
                    "petroleum_well",
                    "well",
                    "borehole",
                    "monitoring_well",
                    "gas_well",
                    "oil_well",
                }
                or tags.get("waterway") == "well"
                or tags.get("water_source") == "well"
            )

        class Handler(osmium.SimpleHandler):
            def save(self, obj, geom, typ):
                if roi.intersects(geom):
                    features.append(
                        dict(
                            type="Feature",
                            geometry=mapping(geom.intersection(roi)),
                            properties=dict(osm_id=f"{typ}/{obj.id}", tags=dict(obj.tags)),
                        )
                    )

            def node(self, obj):
                if is_well(obj.tags):
                    self.save(obj, Point(obj.location.lon, obj.location.lat), "node")

            def way(self, obj):
                if is_well(obj.tags):
                    coords = [(p.lon, p.lat) for p in obj.nodes if p.location.valid()]
                    if len(coords) >= 2:
                        geom = (
                            Polygon(coords)
                            if len(coords) >= 4 and coords[0] == coords[-1]
                            else LineString(coords)
                        )
                        self.save(obj, make_valid(geom), "way")

        Handler().apply_file(
            str(pbf),
            locations=True,
            idx="sparse_mem_array",
            filters=[osmium.filter.KeyFilter("man_made", "water_source", "waterway")],
        )
        reader = osmium.io.Reader(str(pbf))
        snapshot = reader.header().get("osmosis_replication_timestamp")
        reader.close()
        path.write_text(
            json.dumps(
                dict(type="FeatureCollection", source=SOURCE, snapshot=snapshot, features=features),
                ensure_ascii=False,
            )
        )
    return [shape(f["geometry"]) for f in json.loads(path.read_text())["features"]]


def closed_hollows(terrain, r0, r1, c0, c1, seed):
    """Identify pixels below their lowest escape saddle to C3 (including perched hollows)."""
    import os
    import subprocess
    from pathlib import Path
    from tempfile import TemporaryDirectory

    from .hypsometry import compile_cpp

    # Work well past the candidate buffer. A path confined to this larger tile
    # certifies drainage; an alternative external outlet could relax the exclusion.
    pad = 160
    rr = max(0, r0 - pad)
    cc = max(0, c0 - pad)
    local = terrain[rr : r1 + pad, cc : c1 + pad]
    shifted = local - np.float32(np.ceil(local.max()) + 1)
    y, x = divmod(seed, terrain.shape[1])
    index = np.ravel_multi_index((y - rr, x - cc), local.shape)
    with TemporaryDirectory(dir=CACHE) as folder:
        path = Path(folder)
        np.save(path / "surface.npy", shifted)
        np.save(path / "rows.npy", np.ones(shifted.shape[0], dtype=float))
        subprocess.run(
            [
                compile_cpp("flood"),
                str(path / "surface.npy"),
                str(path / "rows.npy"),
                *map(str, local.shape),
                str(index),
                str(path / "curve"),
                str(path / "saddles"),
            ],
            check=True,
            env={**os.environ, "QATTARA_DRAINAGE": str(path / "drain")},
        )
        levels = np.fromfile(path / "drain_level.bin", dtype="float32").reshape(local.shape)
    return (levels > shifted)[r0 - rr : r1 - rr, c0 - cc : c1 - cc]


def terrace(db, nodes, t):
    from matplotlib import pyplot as plt
    from shapely.plotting import plot_polygon

    lake = project(TO_UTM, intake(db))
    zone = lake.buffer(5000, quad_segs=32).difference(lake)
    wells = osm_wells() + [Point(p) for p in WATER_WELLS]
    wells = [project(TO_UTM, g) for g in wells]
    # Small buffer expansion bounds the chord approximation of the 10 km exclusion.
    wellfree = zone.difference(
        unary_union([p.buffer(10004, quad_segs=32) for p in wells if p.distance(zone) < 10004])
    )
    bbox = project(FROM_UTM, zone).bounds
    gt = transform(3)
    r0, c0 = pixel((bbox[0], bbox[3]), gt)
    r1, c1 = pixel((bbox[2], bbox[1]), gt)
    r0 -= 3
    c0 -= 3
    r1 += 4
    c1 += 4
    tile = t[r0:r1, c0:c1]
    lat = gt[3] + (np.arange(r0, r1) + 0.5) * gt[5]
    dx = GEO.inv(np.zeros_like(lat), lat, np.full_like(lat, gt[1]), lat)[2]
    dy = GEO.inv(np.zeros_like(lat), lat, np.zeros_like(lat), lat + gt[5])[2]
    gy, gx = np.gradient(tile.astype(float))
    slope = np.hypot(gy / dy[:, None], gx / dx[:, None])
    flat = project(TO_UTM, polygon(slope < 0.02, r0, c0))
    # All merge-tree basins are subsets of the connected root at sea level.
    root = next(n for n in nodes.values() if n["parent"] == -1)
    m, rr, cc = footprint(root, t)
    subset = (
        m[r0 - rr : r1 - rr, c0 - cc : c1 - cc]
        if r0 >= rr and c0 >= cc and r1 <= rr + m.shape[0] and c1 <= cc + m.shape[1]
        else None
    )
    if subset is None:
        subset = np.zeros(tile.shape, bool)
        lo = max(rr, r0)
        hi = min(rr + m.shape[0], r1)
        left = max(cc, c0)
        right = min(cc + m.shape[1], c1)
        subset[lo - r0 : hi - r0, left - c0 : right - c0] = m[
            lo - rr : hi - rr, left - cc : right - cc
        ]
    excluded = project(TO_UTM, polygon(subset, r0, c0))
    wet = unary_union(
        [
            project(TO_UTM, g)
            for g in read_geom(
                db,
                "contours",
                "layout='Ouest' AND Q_m3s=50 AND epoch='equilibre' AND trap='central'",
            )
        ]
    )
    coarse_candidates = wellfree.intersection(flat).difference(excluded.union(wet))
    terminal = int(
        next(
            r
            for r in json.loads((OUT / "scenarios_results.json").read_text())
            if (r["layout"], r["Q_m3s"], r["trap"]) == ("Ouest", 50, "central")
        )["ids"][2]
    )
    hollow_mask = closed_hollows(t, r0, r1, c0, c1, nodes[terminal]["seed"])
    # Polygonize the new exclusions only where the previous screen had candidates.
    locally_excluded = project(
        TO_UTM, polygon(hollow_mask & ~subset & (slope < 0.02), r0, c0)
    ).intersection(coarse_candidates)
    feasible = coarse_candidates.difference(locally_excluded)
    parts = sorted(polys(make_valid(feasible)), key=lambda g: -g.area)
    path = OUT / "salt_terraces.gpkg"
    if path.exists():
        path.unlink()
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(str(path))
    srs = osr.SpatialReference()
    srs.ImportFromEPSG(32635)

    def add_layer(name, geoms):
        ly = ds.CreateLayer(name, srs, ogr.wkbUnknown)
        ly.CreateField(ogr.FieldDefn("area_km2", ogr.OFTReal))
        ly.StartTransaction()
        for g in geoms:
            f = ogr.Feature(ly.GetLayerDefn())
            f.SetField("area_km2", g.area / 1e6)
            f.SetGeometry(ogr.CreateGeometryFromWkb(bytes(to_wkb(g))))
            ly.CreateFeature(f)
        ly.CommitTransaction()

    add_layer("candidats", parts)
    add_layer("rayon_5_km", [zone])
    add_layer("exclusion_cuvettes", [excluded])
    add_layer("creux_perches", [locally_excluded])
    add_layer("C3", [lake])
    ds = None
    fig, ax = plt.subplots(figsize=(10, 7))
    for geom, col in [
        (zone, "#efe5b5"),
        (zone.intersection(excluded), "#d7c6b2"),
        (locally_excluded, "#bd8668"),
        (lake, "#407a9a"),
    ]:
        plot_polygon(geom, ax=ax, add_points=False, facecolor=col, edgecolor="none")
    for p in parts:
        plot_polygon(p, ax=ax, add_points=False, facecolor="#167249", edgecolor="none")
    from matplotlib.patches import Patch

    ax.legend(
        handles=[
            Patch(color=color, label=label)
            for color, label in [
                ("#407a9a", "Cellule terminale"),
                ("#d7c6b2", "Cuvettes exclues"),
                ("#efe5b5", "Bande à 5 km"),
                ("#bd8668", "Creux perchés exclus"),
                ("#167249", "Emprises admissibles"),
            ]
        ],
        fontsize=8,
    )
    ax.set(
        title="Ouest · emprises de terrasse dans un rayon de 5 km de C3",
        xlabel="Est UTM 35N (m)",
        ylabel="Nord UTM 35N (m)",
        aspect="equal",
    )
    fig.text(0.02, 0.015, ATTR, fontsize=6)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    fig.savefig(OUT / "figs/salt_terraces.png", dpi=160)
    plt.close(fig)
    annual = 50 * FLOW * 38
    total = feasible.area / 1e6
    inventory = next(
        r
        for r in json.loads((OUT / "scenarios_results.json").read_text())
        if (r["layout"], r["Q_m3s"], r["trap"]) == ("Ouest", 50, "central")
    )["fixed_bed"]["year100"]["halite_Mt"]
    return dict(
        osm_wells_count=len(wells) - len(WATER_WELLS),
        aquifer_wells_count=len(WATER_WELLS),
        patches_largest=[
            dict(
                area_km2=p.area / 1e6,
                interior_lonlat=list(project(FROM_UTM, p.representative_point()).coords[0]),
            )
            for p in parts[:3]
        ],
        area_search_km2=zone.area / 1e6,
        wellfree_km2=wellfree.area / 1e6,
        outside_root_km2=wellfree.difference(excluded).area / 1e6,
        area_before_perched_km2=coarse_candidates.area / 1e6,
        perched_excluded_km2=locally_excluded.area / 1e6,
        area_eligible_km2=total,
        patches=len(parts),
        largest_km2=max((p.area / 1e6 for p in parts), default=0.0),
        max_PV_GWp=total * 0.040,
        salt_Mt_y=annual,
        first_century_Mt=inventory,
        rows=[
            dict(
                height_m=h,
                year_km2=annual / 1.3 / h,
                century_km2=annual * 100 / 1.3 / h,
                startup_century_km2=inventory / 1.3 / h,
                PV_added_GWp_y=annual / 1.3 / h * 0.040,
                PV_century_GWp=annual * 100 / 1.3 / h * 0.040,
                years_screen=total / (annual / 1.3 / h),
            )
            for h in [10, 15, 20]
        ],
        PV_needs=[
            dict(use=label, GWp=gw, area_needed_km2=gw / 0.040)
            for label, gw in [
                ("B", 0.7),
                ("C0_10", 0.0479452),
                ("C0_20", 0.0958904),
                ("C0_50", 0.239726),
            ]
        ],
    )


def run():
    nodes, t, gs = loaded_inputs()
    db = ogr.Open(str(OUT / "basins.gpkg"))
    d = dict(T5=routing(nodes, gs["Ouest"]), T6=pipeline(db, nodes), T7=terrace(db, nodes, t))
    (OUT / "salt_pathways.json").write_text(json.dumps(d, indent=2, allow_nan=False))
    rows = []
    for r in d["T5"]["cases"]:
        rows.append(
            dict(
                task="T5",
                mode=r["injection"],
                **r["year100"],
                **{"delta_" + k: v for k, v in r["delta"].items()},
            )
        )
    for r in d["T6"]["cases"]:
        rows.append(dict(task="T6", **r))
    for r in d["T7"]["rows"]:
        rows.append(dict(task="T7", eligible_km2=d["T7"]["area_eligible_km2"], **r))
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with (OUT / "salt_pathways_summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    run()
