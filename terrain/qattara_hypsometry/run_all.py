#!/usr/bin/env python3
"""Regenerate every analysis product from the public DEM and frozen OSM extract."""

import json
import os
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    cache = root / "cache"
    cache.mkdir(exist_ok=True)
    os.environ.setdefault("XDG_CACHE_HOME", str(cache))
    os.environ.setdefault("MPLCONFIGDIR", str(cache / "matplotlib"))
    import numpy as np

    from src.basins import build_tree
    from src.dem import CACHE, OUT, prepare
    from src.figures import figures
    from src.hypsometry import connected_curve, native_cell_checks
    from src.overlays import export
    from src.report import produce
    from src.scenarios import run

    OUT.mkdir(exist_ok=True)
    print("Preparing the 15 GLO-30 tiles", flush=True)
    prepare()
    print("Computing the merge tree and native connected hypsometry", flush=True)
    nodes = build_tree()
    audit = connected_curve(nodes)
    native_cell_checks(nodes, audit)
    terrain = np.load(CACHE / "coarse.npy", mmap_mode="r")
    print("Integrating the 36 scenarios on fixed and displacing beds", flush=True)
    results, geometries = run(nodes, terrain)
    print("Exporting polygons, routes and shore distances", flush=True)
    metadata = export(nodes, terrain, results, geometries)
    (OUT / "scenarios_results.json").write_text(
        json.dumps(results, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    )
    figures(nodes, terrain, geometries, results)
    produce(results, audit, metadata)
    print("Completed. See LOG_resultats_FR.md", flush=True)


if __name__ == "__main__":
    main()
