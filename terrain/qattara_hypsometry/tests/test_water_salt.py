import pytest

from src.cells_model import Prism, simulate, steady_upstream


def test_reference_prism():
    run = simulate(50, 200, 2.4, 250, 3.75, Prism(), years=100)
    f = run["final"]
    assert f["year"] == 100
    assert [f["s1_g_L"], f["s2_g_L"], f["s3_g_L"]] == pytest.approx([48.7, 74.3, 320], abs=0.5)
    assert [f["A3_km2"], f["halite_Mt"]] == pytest.approx([642, 1856], rel=0.01)
    assert run["max_relative_water_residual"] < 1e-9
    assert run["max_relative_salt_residual"] < 1e-9


def test_infeasible_upstream_flux():
    assert simulate(10, 200, 2.4, 250, 3.75, Prism())["status"] == "debit_C1_non_positif"
    assert simulate(10, 20, 0.1, 250, 3.75, Prism())["status"] == "debit_C2_non_positif"


def test_trap_criterion():
    q = 50 * 0.031536
    s1, s2, _ = steady_upstream(q, 200, 250, 0.0, 1.0)
    for k in [1.0, 1.5, 2.5]:
        new = steady_upstream(q, 200, 250, 0.12, k)
        assert (new[1] < s2) == (k > s2 / s1)


def test_overflow_conserves_before_stop():
    class Limited(Prism):
        capacity = 4.0

    run = simulate(50, 200, 2.4, 250, 3.75, Limited(), years=100, coupled=True)
    assert run["status"] == "debordement_C3"
    assert run["final"]["occupied_km3"] == pytest.approx(4.0, abs=1e-12)
    assert run["year100"] is None
