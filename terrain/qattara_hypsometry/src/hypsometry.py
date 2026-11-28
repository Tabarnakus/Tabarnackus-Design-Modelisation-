"""Connected, native-resolution hypsometry and benchmark validation."""

import csv
import json
import subprocess

import numpy as np
from scipy import ndimage

from .dem import CACHE, LANDMARKS, OUT, ROOT, lonlat, pixel, row_areas, transform


def compile_cpp(name):
    executable = CACHE / name
    src = ROOT / "src" / (name + ".cpp")
    subprocess.run(["c++", "-O3", "-std=c++17", str(src), "-o", str(executable)], check=True)
    return str(executable)


def connected_curve(nodes=None):
    gt = transform()
    info = json.loads((CACHE / "grid.json").read_text())
    shape = (10800, 18000)
    weights = row_areas(shape[0], gt)
    np.save(CACHE / "areas.npy", weights)
    # Also test the lowest posting in a 5-km neighbourhood of each named oasis.
    terrain = np.load(CACHE / "smooth.npy", mmap_mode="r")
    marks = {}
    for name, xy in LANDMARKS.items():
        r, c = pixel(xy, gt)
        marks[name] = r * shape[1] + c
        dr, dc = 162, 185
        tile = terrain[r - dr : r + dr + 1, c - dc : c + dc + 1]
        y, x = np.ogrid[-dr : dr + 1, -dc : dc + 1]
        local = np.where((y / dr) ** 2 + (x / dc) ** 2 <= 1, tile, np.inf)
        i, j = np.unravel_index(local.argmin(), tile.shape)
        marks[name + " (fond local à 5 km)"] = (r - dr + i) * shape[1] + c - dc + j
    if nodes:
        from .basins import LAYOUTS

        for i in sorted({i for ids in LAYOUTS.values() for i in ids[:2]}):
            rr, cc = pixel(nodes[i]["bottom_lonlat"], gt)
            marks[f"Cuvette {i}"] = rr * shape[1] + cc
    exe = compile_cpp("flood")
    for name in ("raw", "smooth"):
        seed = info[name]["row"] * shape[1] + info[name]["col"]
        target = OUT / "hypsometry_qattara.csv" if name == "smooth" else CACHE / "raw_curve.csv"
        subprocess.run(
            [
                exe,
                str(CACHE / (name + ".npy")),
                str(CACHE / "areas.npy"),
                *map(str, shape),
                str(seed),
                str(target),
                str(CACHE / (name + "_joins.txt")),
                *map(str, marks.values()),
            ],
            check=True,
        )
    levels = np.atleast_1d(np.loadtxt(CACHE / "smooth_joins.txt"))
    info["connections"] = {
        name: {"lonlat": lonlat(idx, shape, gt), "z_m": float(v) if np.isfinite(v) else None}
        for (name, idx), v in zip(marks.items(), levels)
    }
    # Test whether the reported oasis links survive erosion of narrow necks.
    coarse = np.load(CACHE / "coarse.npy", mmap_mode="r")
    broad = ndimage.maximum_filter(coarse, 3)
    np.save(CACHE / "wide.npy", broad)
    g3 = transform(3)
    coords = [pixel(lonlat(idx, shape, gt), g3) for idx in marks.values()]
    indices = [r * coarse.shape[1] + c for r, c in coords]
    np.save(CACHE / "areas3.npy", row_areas(coarse.shape[0], g3))
    for name, source in [("coarse", "coarse"), ("wide", "wide")]:
        subprocess.run(
            [
                exe,
                str(CACHE / (source + ".npy")),
                str(CACHE / "areas3.npy"),
                *map(str, coarse.shape),
                str(coarse.argmin()),
                str(CACHE / (name + "_sensitivity.csv")),
                str(CACHE / (name + "_marks.txt")),
                *map(str, indices),
            ],
            check=True,
        )
        for key, v in zip(marks, np.atleast_1d(np.loadtxt(CACHE / (name + "_marks.txt")))):
            info["connections"][key][name + "_m"] = float(v) if np.isfinite(v) else None
    (OUT / "terrain_audit.json").write_text(json.dumps(info, indent=2, ensure_ascii=False))
    return info


def table(path):
    return np.genfromtxt(path, delimiter=",", names=True)


def benchmarks(curve):
    r = curve[curve["z"] == -60][0]
    values = [
        ("Minimum (m)", curve["z"][0], -134, -133, 3),
        ("A(−60 m), km²", r["A_km2"], 11600, 12000, 0.10),
        ("V(−60 m), km³", r["V_km3"], 197, 200, 0.15),
        ("V(0 m), km³", curve["V_km3"][-1], 1213, 1340, 0.15),
    ]
    rows = []
    for name, v, lo, hi, tol in values:
        target = np.clip(v, lo, hi)
        delta = v - target
        measure = delta if tol > 1 else delta / target
        rows.append((name, v, lo, hi, measure, tol, abs(measure) <= tol))
    return rows


def native_cell_checks(nodes, audit):
    """Re-measure selected basins at the native joining sill on both sides."""
    from .basins import LAYOUTS

    native = np.load(CACHE / "smooth.npy", mmap_mode="r")
    gt = transform()
    weight = row_areas(native.shape[0], gt)
    checks = []
    for name, ids in LAYOUTS.items():
        for cell, idx in enumerate(ids, 1):
            n = nodes[idx]
            spill_id = idx if cell < 3 else ids[1]
            z = float(np.float32(audit["connections"][f"Cuvette {spill_id}"]["z_m"]))
            seed = pixel(n["bottom_lonlat"], gt)
            padding = 24
            while True:
                r0 = max(0, n["r0"] * 3 - padding)
                r1 = min(native.shape[0], (n["r1"] + 1) * 3 + padding)
                c0 = max(0, n["c0"] * 3 - padding)
                c1 = min(native.shape[1], (n["c1"] + 1) * 3 + padding)
                tile = native[r0:r1, c0:c1]
                labels, _ = ndimage.label(tile < z)
                key = labels[seed[0] - r0, seed[1] - c0]
                if not key:
                    raise ValueError(f"Dry basin seed at native sill: {idx}")
                mask = labels == key
                if not (mask[0].any() or mask[-1].any() or mask[:, 0].any() or mask[:, -1].any()):
                    break
                padding *= 2
                if padding > native.shape[1]:
                    raise ValueError("Native basin reaches study boundary")
            area = np.dot(mask.sum(axis=1), weight[r0:r1])
            moment = np.sum(tile, axis=1, where=mask, dtype="float64")
            volume = (z * area - np.dot(moment, weight[r0:r1])) / 1000
            checks.append(
                dict(
                    layout=name,
                    cell=cell,
                    node=idx,
                    rim_native=z,
                    rim_model=n["z"],
                    area_native=float(area),
                    area_model=n["A"],
                    volume_native=float(volume),
                    volume_model=n["V"],
                )
            )
    with (OUT / "cell_resolution_check.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=checks[0])
        writer.writeheader()
        writer.writerows(checks)
    return checks
