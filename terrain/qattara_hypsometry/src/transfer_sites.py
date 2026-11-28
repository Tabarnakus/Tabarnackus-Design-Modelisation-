"""Apply the connected GLO-30 terrain and three-cell tests to two receiving basins."""

import csv
import json
import math
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from osgeo import gdal, ogr
from scipy import ndimage
from scipy.optimize import brentq

from .basins import Storage, footprint
from .cells_model import SAT, evaporation, simulate
from .dem import CACHE, OUT, ROOT, lonlat, pixel, row_areas
from .extensions import startup_flow
from .hypsometry import compile_cpp

SITES = {
    "Tah": dict(bounds=(-13.5, 27.0, -12.0, 28.5), coast=(-12.924, 27.936), target=(-12.91, 27.68)),
    "Melrhir": dict(
        bounds=(5.6, 33.25, 10.25, 34.95), coast=(10.075, 33.898), target=(6.30, 34.29)
    ),
}
BASE = CACHE / "transfer"


def tile(lat, lon):
    label = f"Copernicus_DSM_COG_10_N{lat:02d}_00_{'W' if lon < 0 else 'E'}{abs(lon):03d}_00_DEM"
    path = BASE / (label + ".tif")
    if not path.exists():
        url = f"https://copernicus-dem-30m.s3.amazonaws.com/{label}/{label}.tif"
        tmp = path.with_suffix(".part")
        subprocess.run(
            ["curl", "-fsSL", "--retry", "3", "--max-time", "240", url, "-o", str(tmp)], check=True
        )
        if gdal.Open(str(tmp)) is None:
            raise ValueError(label)
        tmp.replace(path)
    return path


def downloads():
    BASE.mkdir(parents=True, exist_ok=True)
    (OUT / "figs").mkdir(parents=True, exist_ok=True)
    coords = set()
    for site in SITES.values():
        x, y, X, Y = site["bounds"]
        coords.update(
            (lat, lon)
            for lat in range(math.floor(y), math.ceil(Y))
            for lon in range(math.floor(x), math.ceil(X))
        )
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda p: tile(*p), sorted(coords)))


def prepare_site(name):
    cfg = SITES[name]
    folder = BASE / name
    folder.mkdir(exist_ok=True)
    x, y, X, Y = cfg["bounds"]
    paths = [
        str(tile(lat, lon))
        for lat in range(math.floor(y), math.ceil(Y))
        for lon in range(math.floor(x), math.ceil(X))
    ]
    vrt = gdal.BuildVRT(str(folder / "tiles.vrt"), paths)
    step = 1 / 3600
    gt = (x - step / 2, step, 0, Y + step / 2, 0, -step)
    roi = gdal.Warp(
        "",
        vrt,
        format="MEM",
        outputBounds=(gt[0], y + step / 2, X - step / 2, gt[3]),
        xRes=step,
        yRes=step,
        resampleAlg="near",
        overviewLevel="NONE",
        dstNodata=-9999,
    )
    raw = roi.ReadAsArray()
    roi = None
    if np.min(raw) < -1000 or not np.isfinite(raw).all():
        raise ValueError("Missing GLO-30 postings")
    rows, cols = raw.shape
    g3 = [gt[0], 3 * step, 0, gt[3], 0, -3 * step]
    # Anchor the receiving site by the connected negative component of its representative.
    # The wider corridor contains unrelated minima.
    rr, cc = pixel(cfg["target"], gt)
    rough = raw[1::3, 1::3]
    labels, _ = ndimage.label(rough < 0)
    label = labels[rr // 3, cc // 3]
    if not label:
        raise ValueError(f"Dry site anchor {name}")
    sub = labels == label
    seed = int(np.argmin(np.where(np.repeat(np.repeat(sub, 3, axis=0), 3, axis=1), raw, np.inf)))
    args = [str(rows), str(cols), str(seed)]
    weights = row_areas(rows, gt)
    np.save(folder / "weight.npy", weights)
    exe = compile_cpp("flood")

    def curve(a, tag):
        np.save(folder / "native.npy", a)
        subprocess.run(
            [
                exe,
                str(folder / "native.npy"),
                str(folder / "weight.npy"),
                *args,
                str(OUT / f"transfer_{name}_{tag}.csv"),
                str(folder / "join.txt"),
            ],
            check=True,
        )

    curve(raw, "raw")
    smooth = np.empty_like(raw)
    for s in range(0, rows, 90):
        a, b = max(0, s - 2), min(rows, s + 92)
        chunk = raw[a:b]
        flat = (ndimage.maximum_filter(chunk, 3) - ndimage.minimum_filter(chunk, 3) <= 2) & (
            chunk < 0
        )
        smooth[s : s + 90] = np.where(flat, ndimage.uniform_filter(chunk, 3), chunk)[
            s - a : s - a + min(90, rows - s)
        ]
    smooth.flat[seed] = raw.flat[seed]
    curve(smooth, "hypsometry")
    coarse = smooth.reshape(rows // 3, 3, cols // 3, 3).mean(axis=(1, 3))
    np.save(folder / "coarse.npy", coarse)
    labels, _ = ndimage.label(coarse < 0)
    rawnamed = labels[rr // 3, cc // 3]
    mask = labels == rawnamed
    coarse_seed = int(np.argmin(np.where(mask, coarse, np.inf)))
    # Restrict the tree and its outlet ceiling to the named connected basin.
    named = np.where(mask, coarse, np.float32(1.0))
    np.save(folder / "named.npy", named)
    np.save(folder / "areas.npy", row_areas(coarse.shape[0], g3))
    prefix = [str(folder / "named.npy"), str(folder / "areas.npy"), *map(str, coarse.shape)]
    subprocess.run(
        [compile_cpp("merge"), *prefix, str(folder / "tree.csv"), str(folder / "root.txt")],
        check=True,
    )
    subprocess.run(
        [
            exe,
            *prefix,
            str(coarse_seed),
            str(OUT / f"transfer_{name}_3arc.csv"),
            str(folder / "cjoin"),
        ],
        env={**os.environ, "QATTARA_DRAINAGE": str(folder / "drain")},
        check=True,
    )
    meta = dict(
        gt=gt,
        g3=g3,
        shape=list(raw.shape),
        native_min=float(raw.flat[seed]),
        seed_xy=lonlat(seed, raw.shape, gt),
        region_min=float(raw.min()),
        region_min_xy=lonlat(raw.argmin(), raw.shape, gt),
        coarse_min=float(coarse.flat[coarse_seed]),
        coarse_seed=coarse_seed,
        touches_edge=bool(mask[0].any() or mask[-1].any() or mask[:, 0].any() or mask[:, -1].any()),
    )
    (folder / "meta.json").write_text(json.dumps(meta))
    return meta


def site_tree(folder, terrain, gt):
    nodes = {}
    with (folder / "tree.csv").open() as f:
        for row in csv.DictReader(f):
            n = {k: float(v) if k in ("A", "V", "z") else int(v) for k, v in row.items()}
            n.update(
                bottom_lonlat=lonlat(n["seed"], terrain.shape, gt),
                bottom_m=float(terrain.flat[n["seed"]]),
                spill_lonlat=lonlat(n["spill"], terrain.shape, gt) if n["spill"] >= 0 else None,
                children=[],
            )
            nodes[n["id"]] = n
    for n in nodes.values():
        if n["parent"] >= 0:
            nodes[n["parent"]]["children"].append(n["id"])
    return nodes


def layouts(nodes, t, down, seed):
    """Disjoint sublevel branches, with an explicit track through the intermediate basin."""
    result = []

    def ancestor(i, j):
        while j >= 0:
            if i == j:
                return True
            j = nodes[j]["parent"]
        return False

    for m in nodes.values():
        if m["parent"] < 0:
            continue
        other = next(j for j in nodes[m["parent"]]["children"] if j != m["id"])
        term = nodes[other]
        r, c = divmod(seed, t.shape[1])
        if not (term["r0"] <= r <= term["r1"] and term["c0"] <= c <= term["c1"]):
            continue
        mask, rr, cc = footprint(term, t)
        if not mask[r - rr, c - cc]:
            continue
        wet, r0, c0 = footprint(m, t)
        for inlet in nodes.values():
            if inlet["spill"] < 0 or inlet["z"] <= m["z"]:
                continue
            if any(ancestor(inlet["id"], i) or ancestor(i, inlet["id"]) for i in (m["id"], other)):
                continue
            i = inlet["spill"]
            last_exit = None
            inside = False
            while i >= 0:
                y, x = divmod(i, t.shape[1])
                new = (
                    r0 <= y < r0 + wet.shape[0]
                    and c0 <= x < c0 + wet.shape[1]
                    and wet[y - r0, x - c0]
                )
                if inside and not new:
                    last_exit = float(t.flat[i])
                inside = new
                i = down.flat[i]
            routed = last_exit is not None and abs(last_exit - m["z"]) < 0.001
            result.append(dict(ids=[inlet["id"], m["id"], other], routed=routed))
    return result


def ranges(cfg, nodes):
    a, b, c = (nodes[i] for i in cfg["ids"])
    # Gross startup bound, then steady saturation tests for both fixed pools.
    from .extensions import upstream

    low = startup_flow(a["A"], b["A"])

    def state(q):
        return upstream(q, a["A"], b["A"])

    def margin(q):
        ss = state(q)
        return max(ss["s1"], ss["s2"]) - SAT

    q = low * (1 + 1e-8)
    if margin(q) > 0:
        upper = q * 2
        while margin(upper) > 0:
            upper *= 2
        q = brentq(margin, q, upper)

    def excess(q):
        ss = state(q)
        return (ss["q23"] + ss["q13"]) * 1000 / evaporation(SAT) - c["A"]

    if excess(q) >= 0:
        return dict(q_start=low, q_min=None, q_max=None)
    upper = q * 2
    while excess(upper) < 0:
        upper *= 2
    return dict(q_start=low, q_min=q, q_max=brentq(excess, q, upper))


def crosscheck(name, folder, nodes, meta):
    """Independent public Skadi HGT mosaic, averaged to 3 arcsec on a padded basin box."""
    n = next(n for n in nodes.values() if n["parent"] < 0)
    gt = meta["g3"]
    step = gt[1]
    r0 = n["r0"] - 120
    r1 = n["r1"] + 121
    c0 = n["c0"] - 120
    c1 = n["c1"] + 121
    x = gt[0] + c0 * step
    X = gt[0] + c1 * step
    Y = gt[3] - r0 * step
    y = gt[3] - r1 * step
    paths = []
    for lat in range(math.floor(y), math.ceil(Y)):
        for lon in range(math.floor(x), math.ceil(X)):
            lab = f"N{lat:02d}{'E' if lon >= 0 else 'W'}{abs(lon):03d}"
            p = BASE / (lab + ".hgt.gz")
            if not p.exists():
                subprocess.run(
                    [
                        "curl",
                        "-fsSL",
                        "--retry",
                        "2",
                        "--max-time",
                        "120",
                        f"https://s3.amazonaws.com/elevation-tiles-prod/skadi/{lab[:3]}/{p.name}",
                        "-o",
                        str(p),
                    ],
                    check=True,
                )
            paths.append("/vsigzip/" + str(p))
    # Translate small HGT subwindows via GDAL for a consistent point-posting alignment.
    vrt = gdal.BuildVRT(str(folder / "skadi.vrt"), paths)
    ds = gdal.Warp(
        "",
        vrt,
        format="MEM",
        outputBounds=(x, y, X, Y),
        width=c1 - c0,
        height=r1 - r0,
        resampleAlg="average",
        dstNodata=-9999,
        outputType=gdal.GDT_Float32,
    )
    hg = ds.GetGeoTransform()
    h = ds.ReadAsArray()
    if (h == -9999).any():
        bad = h == -9999
        dist, indices = ndimage.distance_transform_edt(bad, return_indices=True)
        if dist[bad].max() > 5:
            raise ValueError("Large missing region in comparison DEM")
        h[bad] = h[tuple(indices[:, bad])]
    lab, _ = ndimage.label(h < 0)
    r, c = pixel(SITES[name]["target"], hg)
    mask = lab == lab[r, c]
    assert lab[r, c] and not any(e.any() for e in [mask[0], mask[-1], mask[:, 0], mask[:, -1]])
    seed = int(np.argmin(np.where(mask, h, np.inf)))
    np.save(folder / "skadi.npy", h)
    np.save(folder / "skadi_areas.npy", row_areas(h.shape[0], hg))
    subprocess.run(
        [
            compile_cpp("flood"),
            str(folder / "skadi.npy"),
            str(folder / "skadi_areas.npy"),
            *map(str, h.shape),
            str(seed),
            str(OUT / f"transfer_{name}_skadi.csv"),
            str(folder / "skadi_join"),
        ],
        check=True,
    )
    return dict(
        minimum_m=float(h.flat[seed]),
        seed_xy=lonlat(seed, h.shape, hg),
        source="https://registry.opendata.aws/terrain-tiles/",
    )


def salinity_window(cfg, nodes):
    from .extensions import upstream

    if cfg["q_min"] is None:
        return None
    a, b = (nodes[i]["A"] for i in cfg["ids"][:2])
    low, high = cfg["q_min"], cfg["q_max"]
    for key, smin, smax in [("s1", 40, 50), ("s2", 60, 120)]:

        def sal(q):
            return upstream(q, a, b)[key]

        if sal(low) < smin or sal(high) > smax:
            return None
        if sal(low) > smax:
            low = brentq(lambda q: sal(q) - smax, low, high)
        if sal(high) < smin:
            high = brentq(lambda q: sal(q) - smin, low, high)
    return [low, high]


def models(name):
    folder = BASE / name
    meta = json.loads((folder / "meta.json").read_text())
    gt = meta["g3"]
    t = np.load(folder / "coarse.npy", mmap_mode="r")
    nodes = site_tree(folder, t, gt)
    down = np.memmap(folder / "drain_next.bin", dtype="int32", mode="r", shape=t.shape)
    access = np.memmap(folder / "drain_level.bin", dtype="float32", mode="r", shape=t.shape)
    opts = layouts(nodes, t, down, meta["coarse_seed"])
    for opt in opts:
        opt.update(ranges(opt, nodes))
        opt["initial_fits"] = nodes[opt["ids"][2]]["V"] >= 3.56
        opt["zoned_flow_window_m3s"] = salinity_window(opt, nodes)
    viable = [o for o in opts if o["routed"] and o["initial_fits"] and o["q_min"] is not None]
    chosen = []
    if viable:
        for c in [max(viable, key=lambda o: o["q_max"]), min(viable, key=lambda o: o["q_min"])]:
            if c not in chosen:
                chosen.append(c)
        zoned = [
            o
            for o in viable
            if o["zoned_flow_window_m3s"]
            and o["zoned_flow_window_m3s"][0] <= 25 <= o["zoned_flow_window_m3s"][1]
        ]
        if zoned:
            c = max(
                zoned, key=lambda o: o["zoned_flow_window_m3s"][1] - o["zoned_flow_window_m3s"][0]
            )
            if c not in chosen:
                chosen.append(c)
    sims = []
    from .extensions import upstream

    for c in chosen:
        n1, n2, n3 = (nodes[i] for i in c["ids"])
        geom = Storage(n3, t, access, gt=gt)
        for q in (10, 25, 50):
            sim = simulate(q, n1["A"], n1["V"], n2["A"], n2["V"], geom)
            row = dict(
                ids=c["ids"],
                Q_m3s=q,
                status=sim["status"],
                initial_V3_km3=3.56,
                end_year=sim["final"]["year"],
                year100=sim["year100"],
                year300_or_stop=sim["final"],
                water_residual=sim["max_relative_water_residual"],
                salt_residual=sim["max_relative_salt_residual"],
            )
            if sim["status"] == "horizon" and c["q_min"] < q < c["q_max"]:
                ss = upstream(q, n1["A"], n2["A"])
                A = (ss["q23"] + ss["q13"]) * 1000 / evaporation(SAT)
                volume = float(np.interp(A, geom.areas, geom.volumes))
                row.update(
                    s_g_L=[ss["s1"], ss["s2"], SAT],
                    A_km2=[n1["A"], n2["A"], A],
                    equilibrium_z_m=[n1["z"], n2["z"], geom.height(volume)],
                    equilibrium_V3_km3=volume,
                    equilibrium_verified_at_300=sim["equilibrium_verified"],
                )
            sims.append(row)
    native = np.load(folder / "native.npy", mmap_mode="r")
    r, c = pixel(meta["seed_xy"], meta["gt"])
    meta["native_local_median_11x11_m"] = float(np.median(native[r - 5 : r + 6, c - 5 : c + 6]))
    sources = crosscheck(name, folder, nodes, meta)
    root = next(n for n in nodes.values() if n["parent"] < 0)
    data = dict(
        name=name,
        terrain=meta,
        skadi=sources,
        root_id=root["id"],
        basins=list(nodes.values()),
        layout_inventory=opts,
        chosen=chosen,
        simulations=sims,
        no_layout_flows=[dict(Q_m3s=q, status="aucune_cascade_admissible") for q in (10, 25, 50)]
        if not chosen
        else [],
    )
    (folder / "analysis.json").write_text(json.dumps(data, allow_nan=False))
    return data


def spatial(name, data):
    from matplotlib import pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    from pyproj import Transformer
    from shapely import make_valid
    from shapely.geometry import LineString, Point, shape
    from shapely.ops import transform as project
    from shapely.ops import unary_union
    from shapely.plotting import plot_polygon

    from .dem import ATTR
    from .overlays import GEO, csv_write, polygon

    folder = BASE / name
    meta = data["terrain"]
    gt = meta["g3"]
    t = np.load(folder / "coarse.npy", mmap_mode="r")
    raw = np.load(folder / "native.npy", mmap_mode="r")
    access = np.memmap(folder / "drain_level.bin", mode="r", dtype="float32", shape=t.shape)
    nodes = {n["id"]: n for n in data["basins"]}
    root = nodes[data["root_id"]]
    utm = Transformer.from_crs(4326, 32628 if name == "Tah" else 32632, always_xy=True).transform

    def ground(n):
        mask, r, c = footprint(n, t)
        return polygon(mask, r, c, gt)

    basin = ground(root)
    sitecfg = SITES[name]
    localtowns = [
        (p["name"], Point(p["xy"]))
        for p in json.loads((ROOT / "inputs/transfer_places.json").read_text())
        if sitecfg["bounds"][0] <= p["xy"][0] <= sitecfg["bounds"][2]
        and sitecfg["bounds"][1] <= p["xy"][1] <= sitecfg["bounds"][3]
    ]
    ids = [209] if name == "Tah" else [1296, 1054]
    protected = {
        f"Ramsar {i}": shape(
            json.loads((ROOT / f"inputs/rsis_{i}.geojson").read_text())["features"][0]["geometry"]
        )
        for i in ids
    }
    # Query the official UNEP-WCMC service when its regional cache is absent.
    wdfile = BASE / ("tah_areas.geojson" if name == "Tah" else "mel_areas.geojson")
    if not wdfile.exists():
        url = "https://data-gis.unep-wcmc.org/server/rest/services/ProtectedSites/The_World_Database_of_Protected_Areas/FeatureServer/1/query"
        params = dict(
            geometry=",".join(map(str, sitecfg["bounds"])),
            inSR="4326",
            outSR="4326",
            geometryType="esriGeometryEnvelope",
            where="1=1",
            outFields="NAME,DESIG_ENG",
            maxAllowableOffset=".001",
            f="geojson",
        )
        subprocess.run(
            [
                "curl",
                "-fsSL",
                "--retry",
                "2",
                "--max-time",
                "90",
                "-G",
                url,
                *[i for k, v in params.items() for i in ("--data-urlencode", f"{k}={v}")],
                "-o",
                str(wdfile),
            ],
            check=True,
        )
    for f in json.loads(wdfile.read_text())["features"]:
        protected["WDPCA · " + f["properties"]["name"]] = make_valid(shape(f["geometry"]))
    pproj = {k: project(utm, v) for k, v in protected.items()}
    towns = [(k, project(utm, v)) for k, v in localtowns]

    def distances(geom):
        q = project(utm, geom)
        ds = sorted((q.distance(p) / 1000, k) for k, p in towns)
        return dict(
            nearest_places=[dict(name=k, km=d) for d, k in ds[:5]],
            protected_km={k: float(q.distance(p) / 1000) for k, p in pproj.items()},
        )

    data["basin_distances"] = distances(basin)
    layers = {}
    for sel in data["chosen"]:
        a, b, c = (nodes[i] for i in sel["ids"])
        fixed = [ground(a), ground(b)]
        g = Storage(c, t, access, gt=gt)
        for row in data["simulations"]:
            if row["ids"] != sel["ids"] or "equilibrium_V3_km3" not in row:
                continue
            mask = g.state(row["equilibrium_V3_km3"])[2]
            geoms = [*fixed, polygon(mask, g.r, g.c, gt)]
            row["distances"] = distances(unary_union(geoms))
            layers[tuple(row["ids"]), row["Q_m3s"]] = geoms
    if name == "Tah":
        # Shore-to-basin reference if no independent triplet exists.
        candidates = [("repere_sans_cascade", SITES[name]["target"])]
        waypoints = []
        ocean_ref = (-13.14, 27.76)
    else:
        candidates = [
            ("–".join(map(str, sel["ids"])), nodes[sel["ids"][0]]["bottom_lonlat"])
            for sel in data["chosen"]
        ]
        waypoints = [(9.5, 33.9), (8.43, 33.72), (7.84, 34.12)]
        ocean_ref = (10.20, 33.96)
    labels, _ = ndimage.label(np.abs(t) < 1e-6)
    key = labels[pixel(ocean_ref, gt)]
    assert key
    sea = labels == key
    boundary = sea & ~ndimage.binary_erosion(sea)
    boundary[[0, -1], :] = False
    boundary[:, [0, -1]] = False
    rr, cc = np.where(boundary)
    xs = gt[0] + (cc + 0.5) * gt[1]
    ys = gt[3] + (rr + 0.5) * gt[5]
    lines = []
    routes = []
    samples = []
    for label, endpoint in candidates:
        anchor = waypoints[0] if waypoints else endpoint
        ds = GEO.inv(xs, ys, np.full_like(xs, anchor[0]), np.full_like(ys, anchor[1]))[2]
        j = ds.argmin()
        coast = (xs[j], ys[j])
        if name == "Tah":
            near = basin.exterior if basin.geom_type == "Polygon" else basin.boundary
            from shapely.ops import nearest_points

            endpoint = nearest_points(Point(coast), near)[1].coords[0]
        pivots = [coast, *waypoints, endpoint]
        pts = [coast]
        for start, end in zip(pivots, pivots[1:]):
            dist = GEO.inv(*start, *end)[2]
            pts.extend([*GEO.npts(*start, *end, max(1, int(dist / 100))), end])
        x, y = np.array(pts).T
        chain = np.r_[0, GEO.inv(x[:-1], y[:-1], x[1:], y[1:])[2].cumsum()] / 1000
        heights = [float(raw[pixel(p, meta["gt"])]) for p in pts]
        routes.append(
            dict(
                layout=label,
                km=chain[-1],
                peak_m=max(heights),
                peak_km=chain[np.argmax(heights)],
                coast_xy=coast,
                end_xy=endpoint,
                waypoints=waypoints,
            )
        )
        lines.append(LineString(pts))
        samples.extend(
            dict(layout=label, km=d, lon=p[0], lat=p[1], z_m=h)
            for d, p, h in zip(chain, pts, heights)
        )
    csv_write(OUT / f"transfer_{name}_profiles.csv", samples)
    # Export model geometries in the same coordinates as the tree and route profiles.
    from osgeo import osr
    from shapely import to_wkb

    gpkg = OUT / f"transfer_{name}.gpkg"
    driver = ogr.GetDriverByName("GPKG")
    if gpkg.exists():
        driver.DeleteDataSource(str(gpkg))
    db = driver.CreateDataSource(str(gpkg))
    ref = osr.SpatialReference()
    ref.ImportFromEPSG(4326)

    def save_geometry(layer_name, fields, records):
        ly = db.CreateLayer(layer_name, ref, ogr.wkbUnknown)
        for field, ftype in fields:
            ly.CreateField(ogr.FieldDefn(field, ftype))
        ly.StartTransaction()
        for geom, values in records:
            f = ogr.Feature(ly.GetLayerDefn())
            for (field, _), value in zip(fields, values):
                f.SetField(field, value)
            f.SetGeometry(ogr.CreateGeometryFromWkb(to_wkb(geom)))
            if ly.CreateFeature(f) != 0:
                raise OSError(layer_name)
        ly.CommitTransaction()

    save_geometry(
        "cuvettes",
        [("node", ogr.OFTInteger), ("parent", ogr.OFTInteger), ("seuil_m", ogr.OFTReal)],
        ((ground(n), (n["id"], n["parent"], n["z"])) for n in nodes.values()),
    )
    save_geometry(
        "equilibres",
        [("cascade", ogr.OFTString), ("Q_m3s", ogr.OFTReal), ("cellule", ogr.OFTInteger)],
        (
            (geom, ("-".join(map(str, ids)), q, idx))
            for (ids, q), geoms in layers.items()
            for idx, geom in enumerate(geoms, 1)
        ),
    )
    save_geometry(
        "adductions",
        [("trace", ogr.OFTString), ("km", ogr.OFTReal), ("point_haut", ogr.OFTReal)],
        ((ln, (rt["layout"], rt["km"], rt["peak_m"])) for ln, rt in zip(lines, routes)),
    )
    db = None
    data["routes"] = routes
    marks = [("cote", coast), *zip(["Fejej", "Djerid", "Gharsa"], waypoints)]
    # Shift the datum only inside the flood executable to test passes above sea level.
    offset = 150
    np.save(folder / "corridor.npy", t - offset)
    flat = [np.ravel_multi_index(pixel(pt, gt), t.shape) for _, pt in marks]
    subprocess.run(
        [
            compile_cpp("flood"),
            str(folder / "corridor.npy"),
            str(folder / "areas.npy"),
            *map(str, t.shape),
            str(meta["coarse_seed"]),
            str(folder / "shifted.csv"),
            str(folder / "passes.txt"),
            *map(str, flat),
        ],
        check=True,
    )
    levels = np.atleast_1d(np.loadtxt(folder / "passes.txt"))
    data["connections"] = [
        dict(
            name=key,
            xy=pt,
            bed_m=float(t.flat[i]),
            minimum_pass_m=float(h + offset) if np.isfinite(h) else None,
        )
        for (key, pt), i, h in zip(marks, flat, levels)
    ]
    data["validation"] = {}
    for model in ("hypsometry", "raw", "3arc", "skadi"):
        curve = np.genfromtxt(OUT / f"transfer_{name}_{model}.csv", delimiter=",", names=True)
        data["validation"][model] = [
            dict(z_m=float(r[0]), A_km2=float(r[1]), V_km3=float(r[2]))
            for r in curve
            if r[0] in [-40, -20, -10, 0]
        ]
    fig, (ax, detail) = plt.subplots(
        1, 2, figsize=(13, 5.7), gridspec_kw={"width_ratios": [1.2, 1]}
    )
    x0, y0, x1, y1 = sitecfg["bounds"]
    if name == "Tah":
        extent_detail = basin.bounds
    else:
        extent_detail = (5.8, 33.65, 7.25, 34.58)
    selected = layers.get(((57, 40, 29), 25), [])
    for axx, limits in [(ax, (x0, y0, x1, y1)), (detail, extent_detail)]:
        axx.imshow(
            t[::4, ::4], extent=(x0, x1, y0, y1), vmin=-60, vmax=250, cmap="terrain", alpha=0.50
        )
        plot_polygon(
            basin.simplify(0.001),
            ax=axx,
            add_points=False,
            facecolor="#94b9bf",
            edgecolor="#436972",
            linewidth=0.6,
        )
        for i in ids:
            plot_polygon(
                protected[f"Ramsar {i}"],
                ax=axx,
                add_points=False,
                facecolor="none",
                edgecolor="#a23459",
                linewidth=1.1,
            )
        if name == "Melrhir" and axx is detail:
            axx.annotate("Ramsar 1296", (6.34, 34.43), fontsize=8, color="#8b1d42")
        if not selected:
            for n in nodes.values():
                if not n["children"]:
                    plot_polygon(
                        ground(n),
                        ax=axx,
                        add_points=False,
                        facecolor="none",
                        edgecolor="#ad7025",
                        linewidth=0.8,
                    )
        for poly, col in zip(selected, ["#ed8c25", "#784a94", "#176f85"]):
            plot_polygon(poly, ax=axx, add_points=False, facecolor=col, edgecolor="none")
        for line in (lines[-1],):
            xx, yy = line.xy
            axx.plot(xx, yy, color="#282c30", lw=1, ls="--")
        for label, pt in marks:
            if label != "cote":
                axx.annotate(label, pt, fontsize=8)
        axx.plot(*meta["seed_xy"], "k+", ms=6)
        pad = 0.055 if axx is detail else 0
        axx.set(
            xlim=(limits[0] - pad, limits[2] + pad),
            ylim=(limits[1] - pad, limits[3] + pad),
            xlabel="Longitude (°)",
        )
        axx.set_aspect(1 / np.cos(np.deg2rad((y1 + y0) / 2)))
    ax.set(ylabel="Latitude (°N)", title="Corridor d’adduction")
    detail.set_title("Bassin récepteur")
    fig.suptitle(
        name
        + (" · trois cellules, module à 25 m³/s" if selected else " · cuvettes au seuil naturel")
    )
    handles = [
        Patch(color="#94b9bf", label="Composante à 0 m"),
        Line2D([], [], color="#a23459", label="Limite Ramsar"),
        Line2D([], [], ls="--", color="black", label="Adduction étudiée"),
    ]
    if selected:
        handles.extend(
            Patch(color=k, label=v)
            for k, v in zip(["#ed8c25", "#784a94", "#176f85"], ["C1", "C2", "C3"])
        )
    else:
        handles.append(Line2D([], [], color="#ad7025", label="Cuvettes élémentaires"))
    fig.legend(
        handles=handles,
        loc="lower center",
        bbox_to_anchor=(0.5, 0.07),
        ncol=len(handles),
        fontsize=8,
    )
    fig.text(0.02, 0.02, ATTR + " | Limites Ramsar : RSIS.", fontsize=6)
    fig.tight_layout(rect=(0, 0.15, 1, 0.93))
    fig.savefig(OUT / f"figs/transfer_{name}.png", dpi=155)
    plt.close(fig)
    return data


def screen_flows(data):
    """Steady-state checks for every traced triplet that can receive the initial stock."""
    from .extensions import upstream

    nodes = {n["id"]: n for n in data["basins"]}
    rows = []
    for option in data["layout_inventory"]:
        if not (option["routed"] and option["initial_fits"] and option["q_min"] is not None):
            continue
        a, b = (nodes[i]["A"] for i in option["ids"][:2])
        for q in (10, 25, 50):
            row = dict(
                cascade="-".join(map(str, option["ids"])),
                Q_m3s=q,
                q_min=option["q_min"],
                q_max=option["q_max"],
                status="equilibre_analytique",
            )
            if q <= option["q_min"]:
                row["status"] = "sous_seuil"
            elif q >= option["q_max"]:
                row["status"] = "seuil_terminal_depasse"
            else:
                state = upstream(q, a, b)
                row.update(
                    C1_A_km2=a,
                    C2_A_km2=b,
                    C3_A_km2=(state["q13"] + state["q23"]) * 1000 / evaporation(SAT),
                    C1_s_g_L=state["s1"],
                    C2_s_g_L=state["s2"],
                    C3_s_g_L=SAT,
                    zonage=40 <= state["s1"] <= 50 and 60 <= state["s2"] <= 120,
                )
            rows.append(row)
    return rows


def run_transfer(rebuild=True):
    downloads()
    result = {}
    for name in SITES:
        if rebuild or not (BASE / name / "analysis.json").exists():
            prepare_site(name)
            data = models(name)
        else:
            data = json.loads((BASE / name / "analysis.json").read_text())
        data["flow_screen"] = screen_flows(data)
        data["native_audit"] = native_audit(name, data)
        result[name] = spatial(name, data)
    (OUT / "transfer_sites.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False, allow_nan=False)
    )
    rows = []
    for name, d in result.items():
        for c in d["chosen"]:
            for r in d["simulations"]:
                if c["ids"] != r["ids"]:
                    continue
                row = dict(
                    site=name,
                    ids="-".join(map(str, c["ids"])),
                    Q_m3s=r["Q_m3s"],
                    status=r["status"],
                    q_min=c["q_min"],
                    q_max=c["q_max"],
                )
                for k, vs in [
                    ("A_km2", r.get("A_km2")),
                    ("s_g_L", r.get("s_g_L")),
                    ("z_m", r.get("equilibrium_z_m")),
                ]:
                    for i in range(3):
                        row[f"C{i + 1}_{k}"] = vs[i] if vs else None
                rows.append(row)
        for r in d["no_layout_flows"]:
            rows.append(dict(site=name, ids=None, **r))
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with (OUT / "transfer_sites_summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    all_rows = [dict(site=name, **row) for name, d in result.items() for row in d["flow_screen"]]
    if all_rows:
        with (OUT / "transfer_cascades_summary.csv").open("w", newline="") as f:
            w = csv.DictWriter(
                f, fieldnames=list(dict.fromkeys(k for row in all_rows for k in row))
            )
            w.writeheader()
            w.writerows(all_rows)
    return result


def native_audit(name, d):
    """Check the exceptionally flat Tah topology and remeasure selected Melrhir sills at 1 arcsec."""
    folder = BASE / name
    meta = d["terrain"]
    gt = meta["gt"]
    native = np.load(folder / "native.npy", mmap_mode="r")
    nodes = {n["id"]: n for n in d["basins"]}
    root = nodes[d["root_id"]]
    r0 = root["r0"] * 3 - 20
    c0 = root["c0"] * 3 - 20
    crop = np.array(native[r0 : 3 * root["r1"] + 24, c0 : 3 * root["c1"] + 24], copy=True)
    smallgt = list(gt)
    smallgt[0] += c0 * gt[1]
    smallgt[3] += r0 * gt[5]
    gy, gx = pixel(meta["seed_xy"], smallgt)
    seed = gy * crop.shape[1] + gx
    label, _ = ndimage.label(crop < 0)
    component = label == label[gy, gx]
    if any(edge.any() for edge in (component[0], component[-1], component[:, 0], component[:, -1])):
        raise ValueError("Truncated native audit")
    crop[~component] = 1.0
    audit = folder / "native_audit"
    audit.mkdir(exist_ok=True)
    np.save(audit / "dem.npy", crop)
    np.save(audit / "areas.npy", row_areas(crop.shape[0], smallgt))
    prefix = [str(audit / "dem.npy"), str(audit / "areas.npy"), *map(str, crop.shape)]
    if name == "Tah":
        subprocess.run(
            [compile_cpp("merge"), *prefix, str(audit / "tree.csv"), str(audit / "root.txt")],
            check=True,
        )
        subprocess.run(
            [
                compile_cpp("flood"),
                *prefix,
                str(seed),
                str(audit / "curve.csv"),
                str(audit / "joins"),
            ],
            env={**os.environ, "QATTARA_DRAINAGE": str(audit / "drain")},
            check=True,
        )
        down = np.memmap(audit / "drain_next.bin", mode="r", dtype="int32", shape=crop.shape)
        fine = site_tree(audit, crop, smallgt)
        opts = layouts(fine, crop, down, seed)
        for o in opts:
            o.update(ranges(o, fine), initial_fits=fine[o["ids"][2]]["V"] >= 3.56)
        return dict(nodes=list(fine.values()), options=opts)
    ids = sorted({i for s in d["chosen"] for i in s["ids"][:2]})
    marks = [
        np.ravel_multi_index(pixel(nodes[i]["bottom_lonlat"], smallgt), crop.shape) for i in ids
    ]
    subprocess.run(
        [
            compile_cpp("flood"),
            *prefix,
            str(seed),
            str(audit / "curve.csv"),
            str(audit / "joins"),
            *map(str, marks),
        ],
        check=True,
    )
    joins = dict(zip(ids, np.atleast_1d(np.loadtxt(audit / "joins"))))
    checks = []
    weight = row_areas(crop.shape[0], smallgt)
    for s in d["chosen"]:
        vals = []
        for j, i in enumerate(s["ids"]):
            n = nodes[i]
            z = float(np.float32(joins[s["ids"][1] if j == 2 else i]))
            lab, _ = ndimage.label(crop < z)
            key = lab[pixel(n["bottom_lonlat"], smallgt)]
            mask = lab == key
            if not key:
                raise ValueError("Dry native seed")
            a = float(np.dot(weight, mask.sum(axis=1)))
            v = (z * a - np.dot(weight, np.sum(crop, axis=1, where=mask, dtype="float64"))) / 1000
            vals.append(
                dict(
                    node=i,
                    rim_1arc=z,
                    rim_3arc=n["z"],
                    A_1arc=a,
                    A_3arc=n["A"],
                    V_1arc=v,
                    V_3arc=n["V"],
                )
            )
        native_nodes = {v["node"]: dict(A=v["A_1arc"]) for v in vals}
        bounds = dict(ids=s["ids"], **ranges(s, native_nodes))
        checks.append(
            dict(cells=vals, **bounds, zoned_flow_window_m3s=salinity_window(bounds, native_nodes))
        )
    return dict(checks=checks)


if __name__ == "__main__":
    run_transfer()
