import json

import numpy as np
import pytest
from osgeo import ogr

from src.dem import OUT
from src.extensions import extended_run
from src.salt_pathways import pumping, reverse_osmosis


def test_ouest_reference_from_exported_storage():
    case = next(
        r
        for r in json.loads((OUT / "scenarios_results.json").read_text())
        if (r["layout"], r["Q_m3s"], r["trap"]) == ("Ouest", 50, "central")
    )
    curve = np.loadtxt(OUT / "storage_Ouest.csv.gz", delimiter=",", skiprows=1)

    class ExportedStorage:
        capacity = curve[-1, 0]

        def area(self, v):
            return np.interp(v, curve[:, 0], curve[:, 1])

        def height(self, v):
            return np.interp(v, curve[:, 0], curve[:, 2])

    a, b = [dict(A=case[f"A{i}_km2"], V=case[f"V{i}_km3"]) for i in (1, 2)]
    run = extended_run(50, a, b, ExportedStorage(), years=100)
    for key, value in dict(
        s1_g_L=40.02866417113, s2_g_L=67.31212148956, A3_km2=724.579844146, halite_Mt=2497.852963376
    ).items():
        assert run["final"][key] == pytest.approx(value, rel=1e-9)


def test_ro_routing_and_balances():
    result = json.loads((OUT / "salt_pathways.json").read_text())["T5"]
    ro = reverse_osmosis(result["ro"]["permeate_m3s"])
    f, p, b, s = (ro[k] for k in ("feed_m3s", "permeate_m3s", "concentrate_m3s", "concentrate_g_L"))
    assert f == pytest.approx(p + b)
    assert 38 * f == pytest.approx(0.5 * p + s * b)
    reference, c2, c3 = result["cases"]
    for case in (reference, c2, c3):
        assert max(case["max_salt_residual"], case["max_water_residual"]) < 1e-9
    assert c2["delta"]["s2_g_L"] > 0
    assert c3["delta"]["s2_g_L"] == pytest.approx(0, abs=1e-9)
    assert c2["delta"]["A3_km2"] == pytest.approx(c3["delta"]["A3_km2"])
    previous = json.loads((OUT / "extensions_results.json").read_text())
    old = next(
        x["simulation"]["year100"] for x in previous["T2_freshwater"] if x["site"] == "Ouest_10"
    )
    assert reference["year100"]["halite_Mt"] == old["gross_precip_Mt"]


def test_pipeline_crest_friction_and_dilution():
    d = json.loads((OUT / "salt_pathways.json").read_text())["T6"]
    for m in d["mixing"]:
        assert m["seawater_m3s"] * 38 + d["q_m3s"] * 320 == pytest.approx(
            m["total_m3s"] * m["target_g_L"]
        )
    a, b = [pumping(5.9375, D, 10, -80, [-80, 30, 0], [0, 3000, 10000]) for D in (2, 3)]
    assert a["friction_m"] / b["friction_m"] == pytest.approx((3 / 2) ** 5)
    assert a["head_pressurised_m"] == pytest.approx(110 + 0.3 * a["friction_m"])
    assert d["length_km"] == pytest.approx(
        sum(d[k] for k in ("intercell_km", "coast_km", "connector_km"))
    )


def test_terrace_area_and_pv():
    d = json.loads((OUT / "salt_pathways.json").read_text())["T7"]
    gpkg = ogr.Open(str(OUT / "salt_terraces.gpkg"))
    geom_area = sum(f.GetGeometryRef().GetArea() / 1e6 for f in gpkg.GetLayerByName("candidats"))
    assert geom_area == pytest.approx(d["area_eligible_km2"])
    assert geom_area + d["perched_excluded_km2"] == pytest.approx(d["area_before_perched_km2"])
    assert 0 < geom_area < d["area_search_km2"]
    assert d["max_PV_GWp"] == pytest.approx(geom_area * 0.04)
    for r in d["rows"]:
        assert r["year_km2"] * r["height_m"] * 1.3 == pytest.approx(d["salt_Mt_y"])
        assert r["year_km2"] * r["years_screen"] == pytest.approx(geom_area)
