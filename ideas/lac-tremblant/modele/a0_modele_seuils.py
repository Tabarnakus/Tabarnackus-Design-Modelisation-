"""
Lac Tremblant — modèle A0 d'analyse de seuils (éperlan arc-en-ciel et touladi).

But : dire ce qui doit être vrai pour que le touladi se remplace sans
ensemencement, et pour que l'éperlan se remplace, à partir des seules valeurs
sourcées (données A1 dans ../donnees_A1, et MFFP 2021). Aucune valeur locale
manquante n'est inventée : les paramètres non contraints sont balayés sur une
plage large et marqués comme tels.

Hypothèses structurelles (à lire avant les résultats) :
  T1  Équilibre 2009–2019 : la population de touladi est à peu près stable,
      soutenue par l'ensemencement (MFFP 2021 : remontée après 2009, variation
      faible).
  T2  La part des poissons ensemencés dans les captures (41–44 %) reflète leur
      part dans les recrues ; ensemencés et sauvages ont la même survie et la
      même fécondité une fois recrutés aux filets.
  T3  La mortalité totale annuelle observée (32–46 %) s'applique à partir de
      4 ans (recrutement aux filets) ; tout ce qui précède est inclus dans la
      survie œuf–recrue.
  T4  Pas de compensation dépendante de la densité (hypothèse prudente à faible
      abondance ; elle rend les déclins plus rapides que dans un modèle
      compensatoire).
  E1  Éperlan : recrutement à 1 an, mortalité adulte constante par âge, âge
      maximal 7 ans.
"""
import json
import math
import warnings
import numpy as np
from scipy.optimize import brentq, curve_fit

RNG = np.random.default_rng(20261203)
N = 20000

# ---------------------------------------------------------------- touladi
# Croissance : Tremblant, 45 cm à 5,5 ans, 55 cm à 8,5 ans, 65 cm à 12,5 ans (MFFP 2021, §5.1).
AGES_PTS = np.array([5.5, 8.5, 12.5])
LEN_PTS = np.array([45.0, 55.0, 65.0])


def vb(t, linf, k, t0):
    return linf * (1 - np.exp(-k * (t - t0)))


# Trois points, trois paramètres : ajustement exact, covariance non définie (avertissement attendu).
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    VB_PAR, _ = curve_fit(vb, AGES_PTS, LEN_PTS, p0=[100, 0.08, -3], maxfev=20000)
# Masse : loi cubique calée sur la moyenne de Tremblant (44,3 cm, 0,86 kg ; MFFP 2021).
A_W = 0.86 / 44.3 ** 3
AGE_RECRUE = 4
AGE_MAX_T = 35  # borne basse des scénarios Hoenig (35–62 ans) ; poids négligeable au-delà avec Z observé


def weight(age):
    return A_W * vb(age, *VB_PAR) ** 3


def epr(Z, amat, ages=np.arange(AGE_RECRUE, AGE_MAX_T + 1)):
    """Œufs par recrue de 4 ans, à une constante près (fécondité/kg et sexe-ratio s'annulent dans les rapports)."""
    l = np.exp(-Z * (ages - AGE_RECRUE))
    return float(np.sum(l * (ages >= amat) * weight(ages)))


def lam_sans_ensemencement(R0, Z, amat):
    """Taux de croissance annuel asymptotique quand la population sauvage ne remplace que R0 de ses recrues."""
    ages = np.arange(AGE_RECRUE, AGE_MAX_T + 1)
    lf = np.exp(-Z * (ages - AGE_RECRUE)) * (ages >= amat) * weight(ages)
    lf = lf / lf.sum() * R0  # contributions par âge, somme = R0

    def f(lmb):
        return float(np.sum(lf * lmb ** (-ages))) - 1.0

    return brentq(f, 0.5, 1.5)


def touladi_tirage(p, A_obs, amat, M):
    Z0 = -math.log(1 - A_obs)
    R0 = 1 - p  # T1 + T2 : remplacement par génération de la composante sauvage
    lmb = lam_sans_ensemencement(R0, Z0, amat)
    k_rec = 1 / R0  # multiplicateur de survie des jeunes requis à mortalité adulte inchangée
    cible = epr(Z0, amat) / R0
    if epr(M, amat) < cible:
        Zs = float("nan")  # même sans aucune mortalité additionnelle, pas de remplacement
    else:
        Zs = brentq(lambda z: epr(z, amat) - cible, M, Z0)
    A_star = 1 - math.exp(-Zs) if not math.isnan(Zs) else float("nan")
    extra = Z0 - M
    captures = (1 - math.exp(-extra)) / 0.0903  # captures/an requises si la remise à l'eau (9,03 %) expliquait seule l'écart
    return dict(p=p, A_obs=A_obs, amat=amat, M=M, Z0=Z0, R0=R0, lam=lmb,
                N10=lmb ** 10, N25=lmb ** 25, N40=lmb ** 40, k_rec=k_rec,
                A_star=A_star, Z_extra=extra, captures_equiv=captures)


def touladi_monte_carlo():
    p = RNG.uniform(0.41, 0.44, N)               # MFFP 2021
    A_obs = RNG.uniform(0.32, 0.46, N)           # MFFP 2021 : 32 % (2002), 46 % (2009), ~42 % (2019)
    amat = RNG.choice([8, 9, 10], N)             # MFFP 2021 : femelles matures vers 9 ans (± 1, balayage)
    M = RNG.uniform(0.067, 0.119, N)             # A1 L1, source R (Michigan, analogue)
    return [touladi_tirage(*x) for x in zip(p, A_obs, amat, M)]


# ---------------------------------------------------------------- éperlan
AGE_MAX_S = 7


def eperlan_oeufs_par_recrue(F, S, m2):
    ages = np.arange(1, AGE_MAX_S + 1)
    l = S ** (ages - 1)
    m = np.where(ages >= 3, 1.0, np.where(ages == 2, m2, 0.0))
    return float(np.sum(l * m) * 0.5 * F)


def eperlan_monte_carlo():
    F = np.exp(RNG.uniform(math.log(4323), math.log(50418), N))  # A1 L1, source F (analogue)
    S = RNG.uniform(0.21, 0.60, N)   # 0,21 = 1 - 79 % (Jones River, analogue) ; 0,60 : borne haute non contrainte
    m2 = RNG.uniform(0.0, 1.0, N)    # maturité à 2–3 ans (source E) : fraction mature à 2 ans non contrainte
    se_nat = np.exp(RNG.uniform(math.log(0.005), math.log(0.072), N))  # < 1 % à 7,2 % (sources E et I)
    se_inc = RNG.uniform(0.66, 0.98, N)  # incubateur, Beaumont 1992–2003 (source I)
    out = []
    for f, s, m, a, b in zip(F, S, m2, se_nat, se_inc):
        epr_s = eperlan_oeufs_par_recrue(f, s, m)
        s_req = 1 / epr_s
        out.append(dict(F=f, S=s, m2=m, se_nat=a, se_inc=b, s_req=s_req,
                        sl_req_nat=s_req / a, sl_req_inc=s_req / b, gain_inc=b / a))
    return out


def q(vals, probs=(5, 50, 95)):
    v = np.array([x for x in vals if not (isinstance(x, float) and math.isnan(x))])
    return {f"p{p}": float(np.percentile(v, p)) for p in probs} | {"n": int(v.size)}


def main():
    T = touladi_monte_carlo()
    E = eperlan_monte_carlo()

    # Disparition des adultes d'éperlan sans recrutement (E1) : avec un âge max de 7 ans,
    # il ne reste aucun adulte né avant l'échec après 7 ans.
    S_vals = [0.21, 0.40, 0.60]
    survivants = {str(s): [float(s ** t) for t in range(0, 8)] for s in S_vals}

    res = {
        "parametres_croissance_touladi": {"Linf_cm": VB_PAR[0], "k": VB_PAR[1], "t0": VB_PAR[2], "a_masse": A_W},
        "touladi": {
            "lambda_sans_ensemencement": q([t["lam"] for t in T]),
            "abondance_relative_10ans": q([t["N10"] for t in T]),
            "abondance_relative_25ans": q([t["N25"] for t in T]),
            "abondance_relative_40ans": q([t["N40"] for t in T]),
            "multiplicateur_survie_jeunes_requis": q([t["k_rec"] for t in T]),
            "mortalite_annuelle_adulte_cible": q([t["A_star"] for t in T]),
            "part_tirages_sans_solution_par_mortalite": float(np.mean([math.isnan(t["A_star"]) for t in T])),
            "mortalite_additionnelle_Z": q([t["Z_extra"] for t in T]),
            "captures_par_an_si_remise_eau_seule": q([t["captures_equiv"] for t in T]),
            "ration_proies_kg_par_kg_touladi_par_an": 0.006 * 365,
        },
        "eperlan": {
            "survie_oeuf_recrue_requise": q([e["s_req"] for e in E]),
            "survie_larve_recrue_requise_eclosion_naturelle": q([e["sl_req_nat"] for e in E]),
            "survie_larve_recrue_requise_incubateur": q([e["sl_req_inc"] for e in E]),
            "part_tirages_impossibles_naturel": float(np.mean([e["sl_req_nat"] > 1 for e in E])),
            "gain_incubateur_vs_naturel": q([e["gain_inc"] for e in E]),
            "survie_larvaire_45j_Champlain": (1 - 0.034) ** 45,
            "fraction_adultes_restants_sans_recrutement": survivants,
        },
        "tirages": N,
        "graine": 20261203,
    }
    with open("a0_resultats.json", "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=2)

    # Trajectoires et compromis pour les figures
    years = np.arange(0, 41)
    lams = np.array([t["lam"] for t in T])
    traj = {p: (np.percentile(lams, p) ** years).tolist() for p in (5, 50, 95)}
    # Compromis : pour chaque mortalité adulte cible, multiplicateur de survie des jeunes requis (cas central)
    A_grid = np.linspace(0.10, 0.46, 37)
    comp = {}
    for A_obs in (0.32, 0.42, 0.46):
        Z0 = -math.log(1 - A_obs)
        row = []
        for Ac in A_grid:
            if Ac > A_obs + 1e-9:
                row.append(float("nan"))
                continue
            Zc = -math.log(1 - Ac)
            row.append(epr(Z0, 9) / (0.575 * epr(Zc, 9)))
        comp[str(A_obs)] = row
    with open("a0_figures_data.json", "w", encoding="utf-8") as fh:
        json.dump({"years": years.tolist(), "traj": traj, "A_grid": A_grid.tolist(), "compromis": comp},
                  fh, ensure_ascii=False)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
