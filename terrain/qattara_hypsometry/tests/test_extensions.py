import json

import pytest
from shapely.geometry import box

from src.cells_model import Prism, simulate
from src.dem import OUT
from src.extensions import FLOW, extended_run, fresh_design, power, wall


def test_central_reference_identical():
    first = {"A": 200.0, "V": 2.4}
    second = {"A": 250.0, "V": 3.75}
    assert extended_run(50, first, second, Prism(), years=100) == simulate(
        50, 200.0, 2.4, 250.0, 3.75, Prism(), years=100
    )


@pytest.mark.parametrize("area", [10.0, 20.0, 50.0])
def test_c0_closed_from_dilute_start(area):
    d = fresh_design(area)
    first = {"A": 45.76, "V": 0.05}
    second = {"A": 345.89, "V": 1.01}
    r = extended_run(50, first, second, Prism(), marsh=(area, 0.001 * area, d["Qf_m3s"]), years=20)
    assert r["status"] == "horizon"
    assert r["max_relative_water_residual"] < 1e-9 and r["max_relative_salt_residual"] < 1e-9
    assert r["end"]["s0_g_L"] == pytest.approx(1, abs=1e-8)
    assert all(0.5 <= s["s0_g_L"] <= 1 + 1e-12 for s in r["annual"])
    assert d["Qf_m3s"] * FLOW == pytest.approx(2 * 1.75 * area / 1000)


def test_wall_and_stage_power():
    w = wall(dict(id=1, A=100.0, V=0.2, z=-30.0), box(27, 29, 27.01, 29.01))
    assert len(w["levels"]) == 21 and w["min_raise_for_4m"] == 2
    assert w["levels"][-1]["added_V_km3"] == 1 and w["levels"][-1]["added_A_km2"] == 0
    v = power(50, -40, -50, -90, {"q12": 40 * FLOW, "q23": 30 * FLOW, "q13": 5 * FLOW})
    assert sum(v["ceiling_by_stage_MW"]) == pytest.approx(v["Pmax_MW"])
    assert v["available_total_MW"] < v["Pmax_MW"]
    assert v["available_by_path_MW"][-1] > 0


def test_harvest_and_site_diagnostics():
    data = json.loads((OUT / "extensions_results.json").read_text())
    for r in data["T4_harvest"]:
        for k in ("sustainable_run", "minimum_run"):
            run = r[k]
            assert run["status"] == "horizon" and run["end"]["year"] == 300
            end = run["end"]
            assert end["deposit_Mt"] >= 0
            assert end["gross_precip_Mt"] == pytest.approx(end["exported_Mt"] + end["deposit_Mt"])
            assert (
                run["max_relative_water_residual"] < 1e-9
                and run["max_relative_salt_residual"] < 1e-9
            )
        lo = r["lower_failed_Mt_y"]
        if lo is not None:
            assert 0 < r["minimum_300_Mt_y"] - lo <= 0.02
            assert r["lower_failed"]["status"] in {"assechement_C3", "debordement_C3"}
        assert r["sustainable_capacity_Mt_y"] == pytest.approx(r["Q_m3s"] * FLOW * 38.0)
    assert len(data["T3_power"]) == 24
    assert data["T2_sites"]["Moghra_20"]["status"] == "saut_de_connectivite"
    assert data["T2_sites"]["Moghra_20_deux_biefs"]["A_raster_km2"] == pytest.approx(20, abs=0.016)
