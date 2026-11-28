"""GeoPackage export, shore distances and three coast-to-inlet transects."""

import csv
import gzip
import json

import numpy as np
from osgeo import gdal, ogr, osr
from pyproj import Geod, Transformer
from shapely import from_wkb, to_wkb
from shapely.geometry import LineString, Point, box, shape
from shapely.ops import nearest_points, unary_union
from shapely.ops import transform as project
from shapely.strtree import STRtree

from .basins import LAYOUTS, footprint
from .dem import CACHE, LANDMARKS, OUT, lonlat, pixel, row_areas, transform
from .osm_extract import EXTRACT, extract

GEO = Geod(ellps="WGS84")
TO_UTM = Transformer.from_crs(4326, 32635, always_xy=True).transform
FROM_UTM = Transformer.from_crs(32635, 4326, always_xy=True).transform
MOGHRA_BOX = box(28 + 20 / 60, 30, 29 + 20 / 60, 30 + 25 / 60)
WATER_WELLS = [
    (28 + 51 / 60 + 38.8 / 3600, 30 + 18 / 60 + 46.4 / 3600),
    (28 + 52 / 60 + 17.3 / 3600, 30 + 18 / 60 + 13.4 / 3600),
    (28 + 52 / 60 + 56.5 / 3600, 30 + 17 / 60 + 40.4 / 3600),
    (28 + 51 / 60 + 40.5 / 3600, 30 + 18 / 60 + 13.9 / 3600),
]


def csv_write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


class Package:
    def __init__(self):
        p = OUT / "basins.gpkg"
        if p.exists():
            p.unlink()
        self.db = ogr.GetDriverByName("GPKG").CreateDataSource(str(p))
        self.crs = osr.SpatialReference()
        self.crs.ImportFromEPSG(4326)
        self.layers = {}

    def layer(self, name, fields, kind=ogr.wkbUnknown):
        ly = self.db.CreateLayer(name, self.crs, kind)
        for k, t in fields.items():
            ly.CreateField(
                ogr.FieldDefn(k, {"i": ogr.OFTInteger, "f": ogr.OFTReal, "s": ogr.OFTString}[t])
            )
        self.layers[name] = ly
        return ly

    def add(self, layer, geom, props):
        ly = self.layers[layer]
        f = ogr.Feature(ly.GetLayerDefn())
        if geom is not None:
            f.SetGeometry(ogr.CreateGeometryFromWkb(bytes(to_wkb(geom))))
        for k, v in props.items():
            if v is not None:
                f.SetField(k, v)
        ly.CreateFeature(f)


def polygon(mask, r, c, gt=None):
    gt = transform(3) if gt is None else gt
    ds = gdal.GetDriverByName("MEM").Create("", mask.shape[1], mask.shape[0], 1, gdal.GDT_Byte)
    ds.SetGeoTransform((gt[0] + c * gt[1], gt[1], 0, gt[3] + r * gt[5], 0, gt[5]))
    band = ds.GetRasterBand(1)
    band.WriteArray(mask.astype("uint8"))
    vector = ogr.GetDriverByName("Memory").CreateDataSource("")
    layer = vector.CreateLayer("wet", geom_type=ogr.wkbPolygon)
    gdal.Polygonize(band, band, layer, -1, [])
    shapes = [from_wkb(bytes(f.GetGeometryRef().ExportToWkb())) for f in layer]
    # Four-connected raster outlines can touch themselves at individual corners.
    from shapely import make_valid
    from shapely.geometry import MultiPolygon

    def pieces(g):
        if g.geom_type == "Polygon":
            yield g
        elif hasattr(g, "geoms"):
            for part in g.geoms:
                yield from pieces(part)

    parts = [p for g in shapes for p in pieces(g if g.is_valid else make_valid(g))]
    return parts[0] if len(parts) == 1 else MultiPolygon(parts)


def add_base_layers(pkg, nodes, terrain):
    fields = dict(node_id="i", parent_id="i", seed_z_m="f", rim_m="f", area_km2="f", volume_km3="f")
    pkg.layer("cuvettes", fields)
    pkg.layer("deversoirs", fields, ogr.wkbPoint)
    pkg.layer("arbre", {"child": "i", "parent": "i"}, ogr.wkbNone)
    fixed = {}
    selected = {i for ids in LAYOUTS.values() for i in ids[:2]}
    for n in nodes.values():
        p = dict(
            node_id=n["id"],
            parent_id=n["parent"],
            seed_z_m=n["bottom_m"],
            rim_m=n["z"],
            area_km2=n["A"],
            volume_km3=n["V"],
        )
        mask, r, c = footprint(n, terrain)
        geom = polygon(mask, r, c)
        pkg.add("cuvettes", geom.simplify(0.00065, preserve_topology=True), p)
        if n["id"] in selected:
            fixed[n["id"]] = geom
        if n["spill_lonlat"]:
            pkg.add("deversoirs", Point(n["spill_lonlat"]), p)
            pkg.add("arbre", None, {"child": n["id"], "parent": n["parent"]})
    pkg.layer("reperes", {"nom": "s"}, ogr.wkbPoint)
    for name, xy in LANDMARKS.items():
        pkg.add("reperes", Point(xy), {"nom": name})
    pkg.layer("emprise_etude_nappe", {"source": "s", "nature": "s"})
    source = "https://jes.journals.ekb.eg/article_406818_f92ce643885dae07ed125152a8294808.pdf"
    pkg.add(
        "emprise_etude_nappe",
        MOGHRA_BOX,
        {"source": source, "nature": "Rectangle publié du secteur étudié"},
    )
    pkg.layer("puits_nappe_moghra", {"puits": "i", "source": "s"}, ogr.wkbPoint)
    for i, xy in enumerate(WATER_WELLS, 1):
        pkg.add("puits_nappe_moghra", Point(xy), {"puits": i, "source": source})
    pkg.layer("concessions_EGPC", {"TODO": "s"}, ogr.wkbMultiPolygon)
    return fixed


def osm_layers(pkg):
    extract()
    with gzip.open(EXTRACT, "rt") as f:
        obj = json.load(f)
    observed = {}
    pkg.layer("osm", {"osm_id": "s", "kind": "s", "substance": "s", "tags": "s"})
    for f in obj["features"]:
        p = f["properties"]
        g = shape(f["geometry"])
        kind = p["kind"]
        sub = p["tags"].get("substance")
        observed.setdefault(kind, []).append(project(TO_UTM, g))
        if kind == "pipeline" and sub == "oil":
            observed.setdefault("oil_pipeline", []).append(project(TO_UTM, g))
        pkg.add(
            "osm", g, dict(osm_id=p["osm_id"], kind=kind, substance=sub, tags=json.dumps(p["tags"]))
        )
    return obj["snapshot"], observed


def measure(poly, indices):
    projected = project(TO_UTM, poly)
    edge = projected.boundary
    distances = {}
    for name, idx in indices.items():
        nearest = idx.geometries[idx.nearest(edge)]
        distances[name + "_km"] = edge.distance(nearest) / 1000
        distances[name + "_intersects"] = bool(len(idx.query(projected, predicate="intersects")))
    return distances


def routes(pkg, nodes, observed):
    terrain = np.load(CACHE / "smooth.npy", mmap_mode="r")
    gt = transform()
    coast = unary_union(observed["coastline"])
    pkg.layer("profils_cote", {"implantation": "s", "km": "f", "haut_m": "f", "chute_m": "f"})
    samples = []
    summary = []
    for (name, ids), coast_guess in zip(
        LAYOUTS.items(), [(28.72, 30.95), (29.07, 30.86), (28.95, 30.84)]
    ):
        start = project(
            FROM_UTM, nearest_points(coast, project(TO_UTM, Point(coast_guess)))[0]
        ).coords[0]
        n = nodes[ids[0]]
        end = n["bottom_lonlat"]
        _, _, length = GEO.inv(*start, *end)
        pts = [start, *GEO.npts(*start, *end, int(length / 100)), end]
        z = np.array([terrain[pixel(pt, gt)] for pt in pts])
        for j, (pt, h) in enumerate(zip(pts, z)):
            samples.append(
                dict(
                    layout=name,
                    km=j / (len(pts) - 1) * length / 1000,
                    lon=pt[0],
                    lat=pt[1],
                    z_m=float(h),
                )
            )
        head = -n["z"]
        p = dict(implantation=name, km=length / 1000, haut_m=float(z.max()), chute_m=head)
        summary.append(
            {
                **p,
                "depart_lonlat": start,
                "entree_lonlat": end,
                "pente_charge_m_km": head / (length / 1000),
                "fond_entree_m": float(z[-1]),
            }
        )
        pkg.add("profils_cote", LineString(pts), p)
    csv_write(OUT / "route_profiles.csv", samples)
    return summary


def routed_paths(pkg, nodes, terrain):
    """Export the actual minimax predecessor chain used to screen each layout."""
    downstream = np.memmap(CACHE / "drain_next.bin", dtype="int32", mode="r", shape=terrain.shape)
    gt = transform(3)
    pkg.layer(
        "passages_intercellules",
        {"layout": "s", "C1_C2_km": "f", "chute_m": "f", "pente_m_km": "f"},
        ogr.wkbLineString,
    )
    records = []
    for name, (inlet, mid, terminal) in LAYOUTS.items():
        indices = []
        idx = nodes[inlet]["spill"]
        while idx >= 0:
            indices.append(idx)
            idx = downstream.flat[idx]
        if indices[-1] != nodes[terminal]["seed"]:
            raise ValueError("Route does not end at the global minimum")
        mask, row, col = footprint(nodes[mid], terrain)
        y, x = np.divmod(indices, terrain.shape[1])
        inside = (y >= row) & (y < row + mask.shape[0]) & (x >= col) & (x < col + mask.shape[1])
        wet = np.zeros(y.shape, bool)
        wet[inside] = mask[y[inside] - row, x[inside] - col]
        crossings = np.flatnonzero(wet)
        if not np.isclose(
            terrain.flat[indices[crossings[-1] + 1]], nodes[mid]["z"], rtol=0, atol=0.001
        ):
            raise ValueError("Intermediate pool is bypassed at its outlet")
        coords = [lonlat(i, terrain.shape, gt) for i in indices]
        distance = GEO.line_length(*np.array(coords[: crossings[0] + 1]).T) / 1000
        drop = nodes[inlet]["z"] - nodes[mid]["z"]
        props = {
            "layout": name,
            "C1_C2_km": distance,
            "chute_m": drop,
            "pente_m_km": drop / distance,
        }
        pkg.add("passages_intercellules", LineString(coords), props)
        records.append(props)
    return records


def export(nodes, terrain, results, geoms):
    pkg = Package()
    pkg.db.StartTransaction()
    fixed = add_base_layers(pkg, nodes, terrain)
    snapshot, obs = osm_layers(pkg)
    lines = routes(pkg, nodes, obs)
    paths = routed_paths(pkg, nodes, terrain)
    indices = {
        k: STRtree(v) for k, v in obs.items() if k in ["petroleum_well", "oil_pipeline", "pipeline"]
    }
    for name, xy in LANDMARKS.items():
        indices[name] = STRtree([project(TO_UTM, Point(xy))])
    indices["puits_nappe"] = STRtree([project(TO_UTM, Point(p)) for p in WATER_WELLS])
    d_fixed = {i: measure(v, indices) for i, v in fixed.items()}
    pkg.layer(
        "contours",
        dict(
            layout="s",
            Q_m3s="i",
            trap="s",
            epoch="s",
            cell="i",
            level_m="f",
            side_m="f",
            A_model="f",
            A_raster="f",
        ),
    )
    weights = row_areas(terrain.shape[0], transform(3))
    fixed_areas = {}
    for idx in fixed:
        mask, rr, _ = footprint(nodes[idx], terrain)
        fixed_areas[idx] = float(np.dot(mask.sum(axis=1), weights[rr : rr + mask.shape[0]]))
    distances = []
    for row in results:
        m = row["fixed_bed"]
        g = geoms[row["layout"]]
        meta = {k: row[k] for k in ["layout", "Q_m3s", "trap"]}
        if m["status"] != "horizon":
            snapshots = {}
        else:
            snapshots = {"an_300": m["final"]}
        if m["year100"]:
            snapshots["an_100"] = m["year100"]
        if m["status"] == "horizon" and m["steady_upstream_and_A3"]:
            s1, s2, area = m["steady_upstream_and_A3"]
            if 0 < area < g.areas[-1]:
                volume = float(np.interp(area, g.areas, g.volumes))
                m["equilibrium_analytic"] = dict(
                    s1_g_L=s1,
                    s2_g_L=s2,
                    s3_g_L=320.0,
                    A3_km2=area,
                    A_total_km2=area + row["A1_km2"] + row["A2_km2"],
                    occupied_km3=volume,
                    z3_m=g.height(volume),
                )
                snapshots["equilibre"] = m["equilibrium_analytic"]
        for epoch, state in snapshots.items():
            head, side, mask = g.state(state["occupied_km3"])
            terminal = polygon(mask, g.r, g.c)
            fixed_ids = row["ids"][:2]
            cell_dist = []
            for j, (poly, level, area) in enumerate(
                [
                    (fixed[fixed_ids[0]], row["z1_m"], row["A1_km2"]),
                    (fixed[fixed_ids[1]], row["z2_m"], row["A2_km2"]),
                    (terminal, head, state["A3_km2"]),
                ],
                1,
            ):
                actual = (
                    float(np.dot(mask.sum(axis=1), weights[g.r : g.r + mask.shape[0]]))
                    if j == 3
                    else fixed_areas[fixed_ids[j - 1]]
                )
                pkg.add(
                    "contours",
                    poly.simplify(0.0003),
                    {
                        **meta,
                        "epoch": epoch,
                        "cell": j,
                        "level_m": level,
                        "side_m": side if j == 3 else level,
                        "A_model": area,
                        "A_raster": actual,
                    },
                )
                d = measure(poly, indices) if j == 3 else d_fixed[fixed_ids[j - 1]]
                distances.append({**meta, "epoch": epoch, "cell": j, **d})
                cell_dist.append(d)
            state["shore_km"] = {
                k: min(dd[k] for dd in cell_dist) for k in cell_dist[0] if k.endswith("_km")
            }
            state["footprint_intersects"] = {
                k: any(dd[k] for dd in cell_dist) for k in cell_dist[0] if k.endswith("_intersects")
            }
    pkg.db.CommitTransaction()
    pkg.db = None
    csv_write(OUT / "distances.csv", distances)
    meta = dict(
        snapshot=snapshot,
        osm_counts={k: len(v) for k, v in obs.items()},
        routes=lines,
        intercell_paths=paths,
    )
    (OUT / "overlay_audit.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    return meta
