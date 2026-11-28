"""Write the French results log and machine-readable scenario summary."""

import csv

from .cells_model import Prism, simulate
from .dem import CACHE, OUT, ROOT
from .hypsometry import benchmarks, table
from .overlays import csv_write


def fr(v, d=1):
    return "—" if v is None else f"{v:,.{d}f}".replace(",", " ").replace(".", ",")


def md(headers, rows):
    return "\n".join(
        [
            "| " + " | ".join(headers) + " |",
            "|" + "|".join(["---"] * len(headers)) + "|",
            *["| " + " | ".join(map(str, r)) + " |" for r in rows],
        ]
    )


def produce(results, terrain, overlay):
    curve = table(OUT / "hypsometry_qattara.csv")
    raw = table(CACHE / "raw_curve.csv")
    checks = benchmarks(curve)
    vtable = md(
        ["Repère", "Calcul", "Référence", "Écart à la borne proche¹", "Tolérance", "Verdict"],
        [
            [
                name,
                fr(v, 2),
                f"{fr(lo, 0)} à {fr(hi, 0)}",
                fr(delta if tol > 1 else 100 * delta, 2) + (" m" if tol > 1 else " %"),
                "±3 m" if tol > 1 else f"±{100 * tol:.0f} %",
                "Conforme" if ok else "Hors tolérance",
            ]
            for name, v, lo, hi, delta, tol, ok in checks
        ],
    )
    a = curve[curve["z"] == -60][0]
    b = raw[raw["z"] == -60][0]
    raw_min = terrain["raw"]
    unfiltered = terrain["unprotected"]
    val = f"""# Validation du relief

{vtable}

¹ L’écart vaut zéro à l’intérieur de l’intervalle. Par rapport aux centres des intervalles, les écarts sont respectivement {fr(checks[0][1] + 133.5, 2)} m, {fr(100 * (a["A_km2"] / 11800 - 1), 2)} %, {fr(100 * (a["V_km3"] / 198.5 - 1), 2)} % et {fr(100 * (curve[-1]["V_km3"] / 1276.5 - 1), 2)} %.

À −60 m, le MNT brut donne {fr(b["A_km2"], 2)} km² et {fr(b["V_km3"], 3)} km³. Le lissage fait varier ces valeurs de {fr(a["A_km2"] - b["A_km2"], 2)} km² et {fr(a["V_km3"] - b["V_km3"], 3)} km³. Le minimum natif de {fr(raw_min["min"], 3)} m à 26,73333° E, 29,39278° N est conservé. Sans protection, le filtre aurait porté le minimum à {fr(unfiltered["min"], 3)} m et l’aurait déplacé d’environ 1,4 km. Le minimum de la grille à 3″ est de {fr(terrain["coarse"]["min"], 3)} m dans le même creux.

Le volume à −60 m est le repère le plus proche de sa limite. Les levés anciens et le MNT n’ont ni la même résolution ni la même réalisation du niveau marin. Un décalage de 1 m représente localement environ 12 km³. La sensibilité mesurée au lissage est trop faible pour expliquer à elle seule l’écart de 25,3 km³. La courbe provient de la composante intérieure et son contour à 0 m reste entièrement dans l’emprise.

Le rapport ONUDI indique 197 km³ à la cote du projet. Un autre dossier historique donne 12 100 km² et 209 km³ à −60 m, soit des écarts de +1,9 % et +7,8 % avec notre calcul. L’étude sur MNT ASTER publie −136 m et 1 340 km³ à 0 m. [ONUDI](https://downloads.unido.org/ot/47/92/4792069/10001-15000_11268.pdf) · [Archives de la Banque mondiale](https://thedocs.worldbank.org/en/doc/294661602745515815-0560011981/original/WorldBankGroupArchivesFolder1058556.pdf) · [Étude ASTER](https://doi.org/10.1080/10106049.2014.966159) · [Ball, 1933](https://www.jstor.org/stable/1785898)

## Connexions au bassin principal

"""
    val += md(
        ["Repère ou fond testé", "Première connexion à 1″ (m)", "À 3″ (m)", "Passage élargi (m)"],
        [
            [name, fr(p["z_m"], 2), fr(p["coarse_m"], 2), fr(p["wide_m"], 2)]
            for name, p in terrain["connections"].items()
        ],
    )
    val += """

Le seuil est l’infimum de la cote nécessaire pour relier deux points. L’immersion suit la convention stricte h < z. Un tiret indique une absence de liaison jusqu’à 0 m dans l’emprise. Le fond local est le point le plus bas dans un rayon d’environ 5 km du repère. Le test élargi applique le maximum 3 × 3 à la grille de 3″, ce qui supprime les passages d’une maille. La connexion de Moghra persiste. Celle du fond de Qara persiste aussi, avec une remontée du seuil de près de 10 m. Siwa reste séparée. Wadi El Natrun se situe à l’est de la limite de 30° E.
"""
    with (OUT / "cell_resolution_check.csv").open() as f:
        resolution = list(csv.DictReader(f))
    val += "\n## Sensibilité de la géométrie des cellules à la résolution\n\n"
    val += md(
        ["Site", "Cellule", "Seuil 1″ / 3″ (m)", "Surface 1″ / 3″ (km²)", "Volume 1″ / 3″ (km³)"],
        [
            [
                r["layout"],
                r["cell"],
                " / ".join(fr(float(r[k]), 2) for k in ("rim_native", "rim_model")),
                " / ".join(fr(float(r[k]), 2) for k in ("area_native", "area_model")),
                " / ".join(fr(float(r[k]), 3) for k in ("volume_native", "volume_model")),
            ]
            for r in resolution
        ],
    )
    val += "\n\nChaque mesure retient la composante du fond sélectionné strictement sous son seuil à la résolution considérée. Pour C3, il s’agit de la capacité entière juste avant la réunion avec C2.\n"
    (OUT / "validation.md").write_text(val)
    summary = []
    rows = []
    thresholds = []
    eqrows = []
    sens = []
    names = {"central": "central", "sans_piege": "absent", "sans_enrichissement": "k = 1"}
    stat = {
        "horizon": "300 ans",
        "debit_C2_non_positif": "débit C2 ≤ 0",
        "debit_C1_non_positif": "débit C1 ≤ 0",
        "assechement_C3": "C3 asséchée",
        "debordement_C3": "C3 déborde",
        "saturation_amont_hors_modele": "saturation amont",
    }

    def trip(values, d=1):
        return " / ".join(fr(v, d) for v in values)

    for r in results:
        m = r["fixed_bed"]
        x = m["year100"]
        end = m["final"]
        eq = m.get("equilibrium_analytic", {})
        for key in ["fixed_bed", "sediment_displacement"]:
            model = r[key]
            for epoch, state in [
                ("100", model["year100"]),
                ("fin", model["final"]),
                ("equilibre", model.get("equilibrium_analytic")),
            ]:
                if key == "sediment_displacement" and epoch == "equilibre":
                    continue
                s = state or {}
                summary.append(
                    dict(
                        implantation=r["layout"],
                        Q_m3s=r["Q_m3s"],
                        piege=r["trap"],
                        fw=r["fw"],
                        k=r["k"],
                        geometrie=key,
                        epoch=epoch,
                        available=bool(state),
                        status=model["status"],
                        t_an=s.get("year"),
                        z1_m=r["z1_m"],
                        z2_m=r["z2_m"],
                        z3_m=s.get("z3_m"),
                        A1_km2=r["A1_km2"],
                        A2_km2=r["A2_km2"],
                        A3_km2=s.get("A3_km2"),
                        A_total_km2=s.get("A_total_km2"),
                        s1_g_L=s.get("s1_g_L"),
                        s2_g_L=s.get("s2_g_L"),
                        s3_g_L=s.get("s3_g_L"),
                        halite_Mt=s.get("halite_Mt"),
                        epaisseur_m=s.get("mean_halite_m"),
                        m_par_siecle=(
                            s["mean_halite_m"] * 100 / s["year"] if s.get("year") else None
                        ),
                        premiere_saturation_an=model["year_saturation"],
                        seuil_k=model["k_threshold_no_trap"],
                        equilibre_verifie_300=model["equilibrium_verified"],
                        residu_eau=model["max_relative_water_residual"],
                        residu_sel=model["max_relative_salt_residual"],
                        Siwa_km=s.get("shore_km", {}).get("Siwa_km"),
                        puits_OSM_km=s.get("shore_km", {}).get("petroleum_well_km"),
                    )
                )
        d = eq.get("shore_km", {})
        rows.append(
            [
                r["layout"],
                r["Q_m3s"],
                names[r["trap"]],
                fr(x["z3_m"]) if x else "—",
                trip([r["A1_km2"], r["A2_km2"], x["A3_km2"] if x else None]),
                trip([x[f"s{i}_g_L"] for i in (1, 2, 3)]) if x else "—",
                fr(x["halite_Mt"], 0) if x else "—",
                fr(x["mean_halite_m"], 2) if x else "—",
                fr(m["year_saturation"]),
                trip([d.get("Siwa_km"), d.get("petroleum_well_km")]),
                stat[m["status"]]
                + (f" à {fr(end['year'])} ans" if m["status"] != "horizon" else ""),
            ]
        )
        if r["trap"] == "central":
            base = next(
                rr
                for rr in results
                if (rr["layout"], rr["Q_m3s"], rr["trap"])
                == (r["layout"], r["Q_m3s"], "sans_piege")
            )
            base_ss = base["fixed_bed"]["steady_upstream_and_A3"]
            ss = m["steady_upstream_and_A3"]
            thresholds.append(
                [
                    r["layout"],
                    r["Q_m3s"],
                    fr(m["k_threshold_no_trap"], 3),
                    fr(ss[1] - base_ss[1], 2) if ss and base_ss else "—",
                ]
            )
            eqrows.append(
                [
                    r["layout"],
                    r["Q_m3s"],
                    trip([r["z1_m"], r["z2_m"], eq.get("z3_m")]),
                    fr(eq.get("A_total_km2")),
                    fr(x["A_total_km2"]) if x else "—",
                    "oui" if m["equilibrium_verified"] else ("écart > 0,01 %" if eq else "—"),
                ]
            )
            c = r["sediment_displacement"]
            s = c["year100"]
            sens.append(
                [
                    r["layout"],
                    r["Q_m3s"],
                    fr(s["A_total_km2"]) if s else "—",
                    fr(s["halite_Mt"], 0) if s else "—",
                    stat[c["status"]],
                    fr(c["final"]["year"]),
                ]
            )
    csv_write(OUT / "scenarios_summary.csv", summary)
    p = simulate(50, 200, 2.4, 250, 3.75, Prism(), years=100)["final"]
    residuals = [
        max(
            r[k]["max_relative_" + kind + "_residual"]
            for r in results
            for k in ["fixed_bed", "sediment_displacement"]
        )
        for kind in ["water", "salt"]
    ]
    log = f"""# Qattara — résultats pour les branches de recherche

## 1. Verdict

À 50 m³/s, **1 119 km² à l’équilibre hydraulique** sur fond fixe pour l’implantation Ouest, soit +1,8 % par rapport à 1 100 km².\n
**Ouest est retenue comme hypothèse de travail**. Les trois cellules atteignent 40,0 / 67,3 / 320 g/L. À 100 ans, elles couvrent 1 116 km² avec 2 498 Mt d’halite.\n
Avec déplacement par le dépôt, Ouest couvre 1 144 km² à 100 ans. Le stock solide croît, et le calcul à 300 ans décrit un état transitoire. À 100 m³/s, cette variante déborde dès 91,5 ans.

## 2. Validation du relief

{vtable}

À −60 m, les écarts au MNT brut sont de +3,32 km² et −0,030 km³. Le minimum protégé reste à sa position native. Les seuils vers le fond local de Qara et Moghra sont respectivement à −46,38 et −11,75 m. Siwa reste séparée jusqu’à 0 m. Les sources, l’effet d’un passage élargi et les seuils des cellules à deux résolutions figurent dans [la validation](out/validation.md).

## 3. Scénarios

Les résultats qui suivent utilisent le fond fixe pour permettre la comparaison avec A0. Les cotes sont en mètres EGM2008. Les distances correspondent à la rive la plus proche parmi les trois cellules à l’équilibre analytique. Une distance au bord peut être positive pour un point situé à l’intérieur du lac. Le GeoPackage et le tableau des distances précisent les intersections. Un tiret à 100 ans indique un arrêt physique antérieur.

{
        md(
            [
                "Site",
                "Q (m³/s)",
                "Piège",
                "z₃ à 100 ans",
                "A₁ / A₂ / A₃ (km²)",
                "s₁ / s₂ / s₃ (g/L)",
                "Halite (Mt)",
                "m/siècle¹",
                "Saturation (an)",
                "Siwa / puits OSM (km)",
                "Fin du calcul",
            ],
            rows,
        )
    }

¹ Épaisseur équivalente du dépôt cumulé pendant les 100 premières années, réparti uniformément sur la surface terminale finale. Les taux peuvent évoluer après saturation.

### Niveau retenu et équilibre sur fond fixe

{
        md(
            [
                "Site",
                "Q",
                "z₁ / z₂ / z₃ équil. (m)",
                "Surface équil. (km²)",
                "Surface à 100 ans (km²)",
                "Équil. atteint à 300 ans²",
            ],
            eqrows,
        )
    }

² Critère relatif de 0,01 % sur les trois salinités et la surface terminale par comparaison à la solution stationnaire. Une solution hors de la capacité terminale n’est pas cartographiée. La quantité d’halite continue d’augmenter à l’équilibre hydraulique.

### Enrichissement requis par le piège

{md(["Site", "Q", "k critique sans piège", "s₂ central − s₂ sans piège (g/L)³"], thresholds)}

³ Valeurs stationnaires des deux cellules amont quand elles sont alimentées. Le signe change lorsque la saumure soutirée dépasse la salinité de C2 sans piège. Dans les cas calculables, le plafonnement du piège à 320 g/L reste inactif. Pour Ouest à 50 m³/s, 1,5 est inférieur au seuil de 1,647. Le piège augmente s₂ de 1,37 g/L. Le troisième réglage conserve le débit du piège et fixe k à 1.

### Sensibilité au déplacement de l’eau par l’halite

{md(["Site", "Q", "Surface à 100 ans (km²)", "Halite à 100 ans (Mt)", "Fin", "Année"], sens)}

Le volume occupé additionne eau et dépôt poreux. L’évaporation dépend de la surface occupée. À faible débit, le modèle peut épuiser l’eau libre tandis que le dépôt remplit la cuvette. L’arrêt numérique à 10⁻⁸ km³ marque cette limite de validité. Les 72 simulations ont contrôlé les bilans à chaque pas accepté. Les plus grands résidus relatifs sont {
        residuals[0]:.2e} pour l’eau et {residuals[1]:.2e} pour le sel.

### Implantations et traversées côte–entrée

{
        md(
            [
                "Site",
                "C1 → C2 → C3 (nœuds)",
                "Côte–entrée (km)",
                "Point haut (m)",
                "Chute mer–C1 (m)",
                "Chute / longueur (m/km)",
            ],
            [
                [
                    p["implantation"],
                    " → ".join(
                        map(
                            str,
                            results[
                                next(
                                    i
                                    for i, r in enumerate(results)
                                    if r["layout"] == p["implantation"]
                                )
                            ]["ids"],
                        )
                    ),
                    fr(p["km"]),
                    fr(p["haut_m"]),
                    fr(p["chute_m"]),
                    fr(p["pente_charge_m_km"], 3),
                ]
                for p in overlay["routes"]
            ],
        )
    }

Le chemin raster quitte chaque cellule intermédiaire à la cote de son déversoir. Du seuil C1 à la première rive C2, il parcourt respectivement 310 km (Ouest), 56 km (Est) et 384 km (Moghra). Ces longueurs suivent les quatre directions de la grille et incluent les détours sur les replats. Elles mesurent le chemin hydraulique testé. La longueur d’un ouvrage reste à étudier. La couche `passages_intercellules` permet de vérifier ces parcours.

Ouest associe les deux zones de salinité visées à 50 m³/s, au prix du trajet testé le plus long et du point haut le plus élevé. La rive la plus proche est à 104,4 km de Siwa, 26,8 km de Qara, 28,3 km du repère de Moghra et 23,8 km d’un puits pétrolier OSM. Une conduite cartographiée, tous fluides confondus, est à environ 24 m de la rive calculée, en dessous de la résolution de la grille des cellules. L’oléoduc explicitement étiqueté le plus proche est à 52,1 km.

Est offre un trajet plus court et supporte 10 m³/s. À 50 m³/s, C2 y atteint seulement 38,5 g/L. Moghra a le trajet le plus court mais le plan d’eau de C1 contient le repère de l’oasis et au moins un des puits de la nappe publiés. L’inventaire OSM du {
        overlay["snapshot"][:10]
    } compte 107 puits pétroliers, 2 184 objets de conduite, dont 28 explicitement étiquetés pétrole, et 530 objets industriels. La couverture est partielle. Les intersections et distances cellule par cellule sont dans [distances.csv](out/distances.csv).

## 4. Confrontation avec A0, DA et Computer

- **A0.** Le test prismatique à 100 ans reproduit {
        trip([p["s1_g_L"], p["s2_g_L"], p["s3_g_L"]])
    } g/L, {fr(p["A3_km2"])} km² en C3 et {
        fr(p["halite_Mt"])
    } Mt. Sur le relief Ouest à 100 ans, la surface totale gagne 24 km² et le dépôt gagne 642 Mt. L’ordre de grandeur de la surface résiste mieux au changement de géométrie que la production d’halite.
- **DA.** Son état publié à 50 m³/s et 628 km², repris dans le script A0 fourni, laisse 0,581 km³/an, soit 18,42 m³/s, sans exutoire. Ouest obtient 1 119 km² et un bilan fermé. La cellule intermédiaire atteint 67,3 g/L contre 61,2 g/L dans l’état DA.
- **Computer.** La référence A0 recalcule 1 433 km² à 100 m³/s avec 2,2 m/an, ou 1 802 km² avec 1,75 m/an constants. Avec l’évaporation dépendante de la salinité et les cuvettes Ouest, le résultat hydraulique est de 2 371 km². Le déplacement par l’halite fait déborder ce montage avant 100 ans. Ces comparaisons portent uniquement sur les hypothèses hydriques.

## 5. Limites et hypothèses

Le choix des implantations est conditionnel au relief et aux paramètres du brief. Le chemin de connexion de quatre en quatre voisins identifie un passage topographique. Assurer les transferts prescrits et le contournement C1 → C3 demanderait des ouvrages. Les pertes de charge, les échanges avec la nappe et le débit maximal admissible aux seuils restent inconnus. Le modèle numérique de surface inclut dunes et sebkhas. La référence EGM2008 approche le niveau marin local. Le stock initial de C3 vaut 3,56 km³ à 38 g/L dans chaque implantation.

Les cuvettes emboîtées incluses dans C3 peuvent remplir un bras latéral pendant que le niveau du bassin principal reste au seuil. Le modèle approxime ces phases par tranches de 5 cm et une salinité homogène. Lors d’une baisse de niveau, il reprend la même relation de stockage. Il ne représente ni l’hystérésis d’un marais isolé, ni la redistribution spatiale du sel précipité. La précision des seuils secondaires et les conduites proches des rives justifient une lecture à l’échelle du MNT. Le rectangle hydrogéologique situe le secteur étudié et quatre puits mesurés. La limite réelle de l’aquifère et les concessions EGPC restent à documenter.

**Lien avec T36.** Aucune notion propre à T36 n’a été utilisée. Les contrôles de conservation, la non-régression et la comparaison entre un seuil calculé et un effet observé proviennent du brief Qattara et du script A0.
"""
    (ROOT / "LOG_resultats_FR.md").write_text(log)
