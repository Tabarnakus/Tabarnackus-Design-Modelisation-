"""Tests de non-régression du modèle A0 (python -m pytest)."""
import json
import math
import pathlib
import sys

import numpy as np
import pytest

MODELE = pathlib.Path(__file__).resolve().parents[1] / "modele"
sys.path.insert(0, str(MODELE))
import a0_modele_seuils as m  # noqa: E402


def test_croissance_reproduit_les_reperes_de_tremblant():
    for age, longueur in zip(m.AGES_PTS, m.LEN_PTS):
        assert m.vb(age, *m.VB_PAR) == pytest.approx(longueur, abs=0.05)
    assert m.weight(np.array([9.0]))[0] == pytest.approx(1.78, abs=0.05)


def test_remplacement_complet_donne_lambda_un():
    assert m.lam_sans_ensemencement(1.0, 0.545, 9) == pytest.approx(1.0, abs=1e-9)


def test_cas_central_touladi():
    r = m.touladi_tirage(0.425, 0.42, 9, 0.093)
    assert r["R0"] == pytest.approx(0.575)
    assert r["lam"] == pytest.approx(0.951, abs=0.001)
    assert r["A_star"] == pytest.approx(0.372, abs=0.002)
    # Au seuil, les œufs par recrue compensent exactement le déficit de remplacement
    Zs = -math.log(1 - r["A_star"])
    assert m.epr(Zs, 9) * r["R0"] == pytest.approx(m.epr(r["Z0"], 9), rel=1e-6)


def test_eperlan_remplacement_exact():
    epr_s = m.eperlan_oeufs_par_recrue(20000, 0.4, 0.5)
    ages = np.arange(1, m.AGE_MAX_S + 1)
    attendu = 0.5 * 20000 * sum(0.4 ** (a - 1) * (1 if a >= 3 else 0.5 if a == 2 else 0) for a in ages)
    assert epr_s == pytest.approx(attendu)


def test_resultats_publies_reproductibles(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    m.RNG = np.random.default_rng(20261203)
    m.main()
    neuf = json.loads((tmp_path / "a0_resultats.json").read_text(encoding="utf-8"))
    publie = json.loads((MODELE / "a0_resultats.json").read_text(encoding="utf-8"))
    for bloc in ("touladi", "eperlan"):
        for cle, val in publie[bloc].items():
            if isinstance(val, dict) and "p50" in val:
                assert neuf[bloc][cle]["p50"] == pytest.approx(val["p50"], rel=1e-9), cle
