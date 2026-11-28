import json

import numpy as np
import pytest

from src.dem import OUT
from src.transfer_sites import ranges, salinity_window


@pytest.fixture(scope="module")
def sites():
    return json.loads((OUT / "transfer_sites.json").read_text())


def test_tah_and_named_hypsometries(sites):
    tah = sites["Tah"]
    assert not tah["chosen"] and not tah["native_audit"]["options"]
    assert {r["Q_m3s"] for r in tah["no_layout_flows"]} == {10, 25, 50}
    for site in sites.values():
        assert not site["terrain"]["touches_edge"]
        assert site["connections"][0]["minimum_pass_m"] > 0
        native = site["validation"]["hypsometry"]
        for key in ["A_km2", "V_km3"]:
            assert np.all(np.diff([r[key] for r in native]) >= 0)
            assert native[-1][key] == pytest.approx(site["validation"]["skadi"][-1][key], rel=0.065)


def test_melrhir_triplets_and_sensitivity(sites):
    d = sites["Melrhir"]
    nodes = {n["id"]: n for n in d["basins"]}
    target = next(o for o in d["chosen"] if o["ids"] == [57, 40, 29])
    assert target["routed"] and target["initial_fits"]
    for k, v in ranges(target, nodes).items():
        assert target[k] == pytest.approx(v)
    assert salinity_window(target, nodes) == pytest.approx([15.75946, 28.49876], abs=0.0001)
    fine = next(s for s in d["native_audit"]["checks"] if s["ids"] == target["ids"])
    assert fine["zoned_flow_window_m3s"] == pytest.approx(
        target["zoned_flow_window_m3s"], rel=0.001
    )
    for flow, want in [(10, 0), (25, 2), (50, 0)]:
        count = sum(
            1
            for c in d["layout_inventory"]
            if c["routed"]
            and c["initial_fits"]
            and c["zoned_flow_window_m3s"]
            and c["zoned_flow_window_m3s"][0] <= flow <= c["zoned_flow_window_m3s"][1]
        )
        assert count == want
    for r in d["simulations"]:
        assert max(r["water_residual"], r["salt_residual"]) < 1e-9
        if r["status"] == "horizon":
            assert r["equilibrium_verified_at_300"]
            assert len(r["A_km2"]) == 3 and r["s_g_L"][2] == 320
        else:
            assert r["ids"] == target["ids"] and r["Q_m3s"] == 10
    eq = next(r for r in d["simulations"] if r["ids"] == target["ids"] and r["Q_m3s"] == 25)
    assert eq["distances"]["protected_km"]["Ramsar 1296"] == 0
    assert sum(eq["A_km2"]) == pytest.approx(559.1, abs=0.1)
