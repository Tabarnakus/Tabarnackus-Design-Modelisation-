import json
import subprocess

import numpy as np
import pytest
from osgeo import ogr
from shapely import from_wkb

from src.dem import OUT, ROOT
from src.hypsometry import benchmarks, table


def test_disconnected_minima_and_strict_saddle(tmp_path):
    # A neighbouring hole joins the deeper seed only above -2.
    # The even deeper diagonal-only hole is isolated from the supplied seed.
    terrain = np.array([[-10, -2, -8, 3], [2, 3, 3, -11], [3, 3, -11, 3]], dtype="float32")
    np.save(tmp_path / "dem.npy", terrain)
    np.save(tmp_path / "areas.npy", np.ones(3))
    exe = tmp_path / "flood"
    subprocess.run(
        ["c++", "-O2", "-std=c++17", str(ROOT / "src/flood.cpp"), "-o", str(exe)], check=True
    )
    subprocess.run(
        [
            str(exe),
            str(tmp_path / "dem.npy"),
            str(tmp_path / "areas.npy"),
            "3",
            "4",
            "0",
            str(tmp_path / "curve.csv"),
            str(tmp_path / "joins.txt"),
            "2",
            "10",
        ],
        check=True,
    )
    curve = table(tmp_path / "curve.csv")
    before = curve[curve["z"] == -2][0]
    after = curve[curve["z"] == -1][0]
    assert before["A_km2"] == 1 and after["A_km2"] == 3
    assert after["V_km3"] == pytest.approx(0.017)
    assert np.allclose(np.loadtxt(tmp_path / "joins.txt"), [-2, np.nan], equal_nan=True)


def test_literature_benchmarks_and_domain():
    curve = table(OUT / "hypsometry_qattara.csv")
    assert all(row[-1] for row in benchmarks(curve))
    assert np.all(np.diff(curve["A_km2"]) >= 0)
    assert np.all(np.diff(curve["V_km3"]) >= 0)
    assert np.array_equal(curve["z"][1:], np.arange(np.ceil(curve["z"][0]), 1))
    a = json.loads((OUT / "terrain_audit.json").read_text())
    assert a["raw"] == a["smooth"]
    assert a["connections"]["Siwa"]["z_m"] is None
    assert a["connections"]["Moghra"]["wide_m"] < 0


def test_tree_and_layouts():
    data = json.loads((OUT / "basin_tree.json").read_text())
    nodes = {n["id"]: n for n in data["nodes"]}
    assert nodes[data["root"]]["parent"] == -1
    for n in nodes.values():
        if n["parent"] >= 0:
            parent = nodes[n["parent"]]
            assert n["id"] in parent["children"] and parent["z"] >= n["z"]
            assert n["A"] > 5 or n["V"] > 0.05
    db = ogr.Open(str(OUT / "basins.gpkg"))
    assert db.GetLayerByName("cuvettes").GetFeatureCount() == len(nodes)
    assert db.GetLayerByName("deversoirs").GetFeatureCount() == len(nodes) - 1
    contours = db.GetLayerByName("contours")
    contours.SetAttributeFilter("Q_m3s=50 AND trap='central' AND epoch='equilibre'")
    groups = {}
    for f in contours:
        groups.setdefault(f["layout"], []).append(from_wkb(bytes(f.GetGeometryRef().ExportToWkb())))
        assert abs(f["A_model"] - f["A_raster"]) < max(1, 0.005 * f["A_model"])
    assert len(groups) == 3
    for polygons in groups.values():
        assert len(polygons) == 3
        for i, p in enumerate(polygons):
            for q in polygons[:i]:
                assert p.intersection(q).area < 1e-8


def test_scenario_matrix_and_conservation():
    rows = json.loads((OUT / "scenarios_results.json").read_text())
    assert len({(r["layout"], r["Q_m3s"], r["trap"]) for r in rows}) == 36
    for r in rows:
        for key in ("fixed_bed", "sediment_displacement"):
            m = r[key]
            assert m["max_relative_water_residual"] < 1e-9
            assert m["max_relative_salt_residual"] < 1e-9
            assert (m["year100"] is None) == (m["final"]["year"] < 100)
            if m["equilibrium_verified"]:
                assert m["status"] == "horizon"
        if r["fixed_bed"].get("equilibrium_analytic"):
            assert r["fixed_bed"]["equilibrium_analytic"]["z3_m"] <= r["terminal_sill_m"]
