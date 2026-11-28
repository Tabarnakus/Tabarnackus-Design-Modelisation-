"""French tables and spatial figure for the four addendum experiments."""

import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator
from shapely.ops import unary_union
from shapely.plotting import plot_polygon

from .dem import ATTR, OUT, ROOT
from .overlays import WATER_WELLS
from .report import fr, md


def figure(walls, sites):
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    overview, *panels = axes.flat
    fig.subplots_adjust(left=0.07, right=0.97, top=0.9, bottom=0.19, hspace=0.46, wspace=0.18)

    def extent(shapes, margin=0.10):
        x0, y0, x1, y1 = unary_union(list(shapes)).bounds
        dx, dy = (x1 - x0) * margin, (y1 - y0) * margin
        return x0 - dx, x1 + dx, y0 - dy, y1 + dy

    def draw(ax, limits, zoom):
        ax.set_facecolor("#f8f4e8")
        for i, geom in walls.items():
            plot_polygon(
                geom,
                ax=ax,
                add_points=False,
                facecolor="#e8b77f",
                edgecolor="#844921",
                linewidth=0.8,
            )
        for key, style in [
            ("Moghra_12", "#349985"),
            ("Moghra_8", "#349985"),
            ("Moghra_10", "#07546d"),
            ("Ouest_10", "#07546d"),
        ]:
            plot_polygon(
                sites[key],
                ax=ax,
                add_points=False,
                facecolor=style,
                edgecolor="white",
                linewidth=0.4,
            )
        ax.scatter(*zip(*WATER_WELLS), c="#331c53", s=25 if zoom else 15, marker="x", zorder=5)
        ax.set(xlim=limits[:2], ylim=limits[2:], xlabel="Longitude (°E)")
        ax.set_aspect(1 / 0.87)
        ax.ticklabel_format(useOffset=False)
        ax.xaxis.set_major_locator(MaxNLocator(5))
        ax.yaxis.set_major_locator(MaxNLocator(4))
        ax.grid(alpha=0.15)

    draw(overview, extent(walls.values()), False)
    overview.set_title("Repérage des quatre cuvettes étudiées")
    for i, geom in walls.items():
        pos = geom.representative_point()
        offset = {261: (-32, 7), 96: (6, 4), 335: (6, -8), 324: (0, 8)}[i]
        overview.annotate(
            str(i), (pos.x, pos.y), xytext=offset, textcoords="offset points", fontsize=8
        )
    for ax, limits, title in zip(
        panels,
        [
            extent([walls[96]]),
            extent([walls[261], sites["Ouest_10"]]),
            extent([walls[324], walls[335]]),
        ],
        ["Ouest · C2 (96)", "Ouest · C1 (261) et marais voisin", "Moghra (324) et Est · C1 (335)"],
    ):
        draw(ax, limits, True)
        ax.set_title(title, fontsize=10)
    panels[0].set_ylabel("Latitude (°N)")
    fig.suptitle("Digues verticales et emprises possibles de C0", fontsize=16)
    fig.legend(
        handles=[
            Patch(color="#e8b77f", label="Contour commun à toutes les rehausses"),
            Patch(color="#07546d", label="Marais de 10 km²"),
            Patch(color="#349985", label="Variante 12 + 8 km²¹"),
            Line2D([], [], color="#331c53", marker="x", ls="", label="Puits de la nappe"),
        ],
        loc="lower center",
        bbox_to_anchor=(0.5, 0.09),
        ncol=4,
        fontsize=9,
    )
    fig.text(
        0.5,
        0.071,
        "¹ Le marais de 10 km² à Moghra est inclus dans le bief de 12 km².",
        ha="center",
        fontsize=9,
    )
    import textwrap

    fig.text(0.04, 0.018, "\n".join(textwrap.wrap(ATTR, 150)), fontsize=7, color="#434a50")
    fig.savefig(OUT / "figs" / "extensions_remparts_C0.png", dpi=155)
    plt.close(fig)


def write_csv(data):
    rows = []
    for w in data["T1_walls"]:
        for s in w["levels"]:
            rows.append(
                dict(
                    task="T1",
                    case="courbe",
                    node=w["node"],
                    **s,
                    perimeter_km=w["perimeter_km"],
                    required_raise_m=w["min_raise_for_4m"],
                )
            )
    for mode, r in data["T1_Ouest_50"].items():
        rows.append(
            dict(
                task="T1",
                case=mode,
                Q_m3s=50,
                A1_km2=r["A1"],
                A2_km2=r["A2"],
                V1_km3=r["V1"],
                V2_km3=r["V2"],
                Qmin_strict_m3s=r["Qmin_strict_m3s"],
                s1_g_L=r["steady"]["s1"],
                s2_g_L=r["steady"]["s2"],
                A3_100_km2=r["year100"]["A3_km2"],
                z3_100_m=r["year100"]["z3_m"],
            )
        )
    for r in data["T2_freshwater"]:
        rows.append(
            dict(
                task="T2",
                case=r["site"],
                **{
                    k: r[k]
                    for k in (
                        "A0_km2",
                        "Qf_m3s",
                        "q01_m3s",
                        "continuous_MW",
                        "PV_GWp",
                        "delta_s1",
                        "delta_s2",
                    )
                },
                s1_g_L=r["steady"]["s1"],
                s2_g_L=r["steady"]["s2"],
            )
        )
    for name, r in data["T2_sites"].items():
        rows.append(
            dict(
                task="T2",
                case=name,
                **{k: v for k, v in r.items() if isinstance(v, (int, str, float))},
                **{f"well_{w['well']}_km": w["distance_wet_area_km"] for w in r.get("wells", [])},
            )
        )
    for r in data["T3_power"]:
        d = {k: v for k, v in r.items() if not isinstance(v, list)}
        if "Pmax_MW" in r:
            for k, vals in [
                ("ceiling", r["ceiling_by_stage_MW"]),
                ("net_flow", r["available_by_path_MW"]),
            ]:
                d.update(
                    {
                        f"{k}_{stage}_MW": v
                        for stage, v in zip(["sea_C1", "C1_C2", "C2_C3", "C1_C3"], vals)
                    }
                )
        rows.append(dict(task="T3", case=r["variant"], **d))
    for r in data["T4_harvest"]:
        rows.append(
            dict(
                task="T4",
                case="recolte",
                **{k: v for k, v in r.items() if isinstance(v, (int, float))},
                end_water_min_km3=r["minimum_run"]["end"]["water_km3"],
                exported_min_Mt=r["minimum_run"]["end"]["exported_Mt"],
                exported_sustainable_Mt=r["sustainable_run"]["end"]["exported_Mt"],
            )
        )
    with (OUT / "extensions_summary.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        writer.writeheader()
        writer.writerows(rows)


def deliver(data, walls, sites):
    write_csv(data)
    figure(walls, sites)
    wrows = []
    for w in data["T1_walls"]:
        low, high = w["levels"][0], w["levels"][-1]
        wrows.append(
            [
                " / ".join(w["roles"]),
                w["node"],
                fr(low["A_km2"]),
                fr(low["V_km3"], 3),
                fr(high["added_V_km3"], 3),
                fr(low["mean_depth_m"], 2),
                fr(w["min_raise_for_4m"], 2),
                fr(w["outer_km"]),
                fr(w["interior_km"]),
                fr(w["perimeter_km"]),
            ]
        )
    walltable = md(
        [
            "Rôle",
            "Nœud",
            "A (km²)",
            "V initial (km³)",
            "ΔV à +10 m (km³)",
            "Profondeur initiale (m)",
            "Rehausse pour ≥4 m",
            "Extérieur (km)",
            "Rives internes (km)",
            "Total (km)",
        ],
        wrows,
    )
    fresh = data["T2_freshwater"]
    places = data["T2_sites"]
    frows = []
    for r in fresh:
        label = {
            "Moghra_10": "Moghra",
            "Moghra_20_deux_biefs": "Moghra, 12 + 8",
            "Moghra_50": "Moghra, sensibilité",
            "Ouest_10": "Près de l’entrée Ouest",
        }[r["site"]]
        p = places[r["site"]]
        frows.append(
            [
                label,
                fr(r["A0_km2"], 0),
                fr(r["Qf_m3s"], 3),
                fr(r["q01_m3s"], 3),
                fr(r["continuous_MW"], 2),
                fr(r["PV_GWp"], 3),
                fr(r["steady"]["s1"], 2),
                fr(r["steady"]["s2"], 2),
                f"{fr(r['delta_s1'], 2)} / {fr(r['delta_s2'], 2)}",
                fr(p["nearest_well_km"], 2),
            ]
        )
    freshtable = md(
        [
            "Site",
            "A₀ (km²)",
            "Qf min (m³/s)",
            "Vers C1 (m³/s)",
            "MW continus",
            "GWc PV",
            "s₁ (g/L)",
            "s₂ (g/L)",
            "Δs₁ / Δs₂ (g/L)",
            "Puits le plus proche (km)",
        ],
        frows,
    )
    prows = []
    for r in data["T3_power"]:
        mode = "Naturel" if r["variant"] == "naturel" else "Remparts"
        if "Pmax_MW" not in r:
            status = {"debit_C2_non_positif": "débit C2 ≤ 0", "debordement_C3": "débordement C3"}[
                r["status"]
            ]
            prows.append(
                [
                    r["layout"],
                    r["Q_m3s"],
                    mode,
                    "—",
                    "—",
                    "—",
                    "—",
                    "—",
                    status + " à " + fr(r["end_year"]) + " ans",
                ]
            )
        else:
            prows.append(
                [
                    r["layout"],
                    r["Q_m3s"],
                    mode,
                    fr(r["z3_m"], 2),
                    " / ".join(fr(x, 2) for x in r["ceiling_by_stage_MW"]),
                    fr(r["Pmax_MW"], 2),
                    " / ".join(fr(x, 2) for x in r["available_by_path_MW"]),
                    fr(r["available_total_MW"], 2),
                    "viable",
                ]
            )
    ptable = md(
        [
            "Site",
            "Q (m³/s)",
            "Configuration",
            "z₃ (m)",
            "Plafond des 3 marches (MW)",
            "Pmax (MW)",
            "Avec débits de branche, 3 marches + dérivation (MW)",
            "Somme (MW)",
            "État",
        ],
        prows,
    )
    hrows = []
    for r in data["T4_harvest"]:
        hrows.append(
            [
                r["Q_m3s"],
                fr(r["incoming_Mt_y"], 3),
                fr(r["lower_failed_Mt_y"], 4),
                fr(r["minimum_300_Mt_y"], 4),
                fr(100 * r["minimum_fraction"], 2),
                fr(r["minimum_run"]["end"]["water_km3"], 4),
                fr(r["sustainable_capacity_Mt_y"], 3),
                fr(r["sustainable_run"]["end"]["exported_Mt"], 1),
            ]
        )
    htable = md(
        [
            "Q (m³/s)",
            "Sel entrant (Mt/an)",
            "Dernier échec (Mt/an)",
            "Capacité viable à 300 ans (Mt/an)",
            "% entrant",
            "Eau à 300 ans au seuil viable (km³)",
            "Capacité durable (Mt/an)",
            "Récolte durable cumulée à 300 ans (Mt)",
        ],
        hrows,
    )
    ref = data["T1_Ouest_50"]["naturel"]
    raised = data["T1_Ouest_50"]["remparts_T1"]
    records = (
        [r["simulation"] for r in fresh]
        + [r[k] for r in data["T4_harvest"] for k in ("zero_run", "minimum_run", "sustainable_run")]
        + [ref, raised]
    )
    wr = max(
        [r["max_relative_water_residual"] for r in records]
        + [x["water_residual"] for r in data["T4_harvest"] for x in r["bisection"]]
    )
    sr = max(
        [r["max_relative_salt_residual"] for r in records]
        + [x["salt_residual"] for r in data["T4_harvest"] for x in r["bisection"]]
    )
    gap = places["Moghra_20"]
    text = f"""# Qattara — extensions au modèle sur relief réel

## Verdict en trois lignes

À 50 m³/s sur Ouest, deux rehausses de 2,90 et 1,08 m donnent 4 m de profondeur moyenne. La salinité stationnaire reste à 40,03 et 67,31 g/L.  
Un marais de 20 km² requiert 2,220 m³/s d’eau douce et 23,97 MW continus. Deux biefs de 12 et 8 km² tiennent sur le relief de Moghra.  
Ouest à 50 m³/s tient 300 ans sans récolte. Pour équilibrer durablement l’apport de sel, la capacité de récolte atteint 59,92 Mt/an, environ trois fois le repère du bassin 5 de la mer Morte.

## T1. Profondeur et linéaire des remparts

{walltable}

Pour une paroi verticale au contour du seuil, A(z) = A_seuil et ΔV = A_seuil × rehausse / 1 000. L’aire ajoutée est nulle aux 21 niveaux testés par cuvette, de +0 à +10 m par pas de 0,5 m. La profondeur augmente de la rehausse. Les cuvettes 335 et 324 dépassent déjà 4 m. Le linéaire suit les bords de pixels non simplifiés à 3″ sur l’ellipsoïde WGS84. Il inclut les rives internes si les îlots doivent rester secs. Ce périmètre dépend de la résolution et surestime les alignements rectifiés.

Dans la relance Ouest à 50 m³/s, V₁ passe de {fr(ref["V1"], 3)} à {fr(raised["V1"], 3)} km³ et V₂ de {fr(ref["V2"], 3)} à {fr(raised["V2"], 3)} km³. A₁ et A₂ restent à {fr(ref["A1"])} et {fr(ref["A2"])} km². À 100 ans, A₃ vaut {fr(ref["year100"]["A3_km2"])} km² sur fond naturel et {fr(raised["year100"]["A3_km2"])} km² avec remparts. Les deux solutions atteignent {fr(ref["steady"]["s1"], 2)} et {fr(ref["steady"]["s2"], 2)} g/L à l’équilibre. Le stockage modifie les temps de renouvellement. Les deux configurations exigent Q **strictement supérieur à {fr(ref["Qmin_strict_m3s"], 3)} m³/s** au démarrage à 38 g/L pour que q₂₃ soit positif. Ce seuil suit Q > e₁ + e₂/(1 − f_w). Les autres limites, dont le seuil terminal, restent à vérifier pour chaque débit.

## T2. Marais et zonage

{freshtable}

Les débits et puissances correspondent à 50 m³/s d’eau de mer **auxquels s’ajoute** le perméat à 0,5 g/L. Pour s₀ = 1 g/L à l’équilibre, Qf = 2 E A₀ et la moitié du perméat déborde vers C1. Le calcul utilise 3 kWh/m³ et un facteur de capacité PV de 0,25. Le bilan compte le sel du perméat et celui de l’eau marine. Le concentrat de dessalement reste extérieur au périmètre du modèle. La puissance PV est une puissance crête dimensionnée sur l’énergie annuelle. La fourniture continue dépend aussi du stockage ou du réseau.

À Moghra, une seule nappe d’eau connectée au point bas passe de **{fr(gap["lower_area_km2"], 2)} à {fr(gap["upper_area_km2"], 2)} km²** au col de {fr(gap["join_m"], 2)} m. Une seule cellule de 20 km² est infaisable à ce col. La variante spatiale de 12 + 8 km² occupe deux branches disjointes à {fr(places["Moghra_12"]["z_m"], 2)} et {fr(places["Moghra_8"]["z_m"], 2)} m. Elle demande deux prises et deux exutoires réglés, chaque débit étant proportionnel à l’aire. Les simulations de dimensionnement démarrent à la salinité cible de C0, ce qui rend leur agrégation exacte à l’équilibre. La surface de 50 km² sert de sensibilité énergétique hors de la plage d’implantation de 10–20 km². Au nœud 303, à environ 6,5 km du fond de C1 Ouest, la cuvette de {fr(places["Ouest_20"]["rim_area_km2"], 2)} km² accepte 10 km². Les cas de 20 et 50 km² y excèdent la capacité naturelle.

Les distances du tableau sont les minima planimétriques entre l’emprise humide et les quatre puits publiés. Pour le marais de 10 km², les distances individuelles P1 / P2 / P3 / P4 valent **{" / ".join(fr(w["distance_wet_area_km"], 2) for w in places["Moghra_10"]["wells"])} km** à Moghra et **{" / ".join(fr(w["distance_wet_area_km"], 2) for w in places["Ouest_10"]["wells"])} km** près de l’entrée Ouest. Le site doux de Moghra est donc plus proche des puits que les cellules salées d’Ouest, dont la distance minimale est d’environ 20,55 km. Les différences de cote vers C1 autorisent une chute brute positive. La connexion des marais partiellement remplis exige une prise sous leur seuil naturel. L’effet sur la recharge dépend de la perméabilité et du gradient piézométrique. [Coordonnées des quatre puits, Moustafa et al.](https://jes.journals.ekb.eg/article_406818_f92ce643885dae07ed125152a8294808.pdf)

## T3. Récupération de chute

{ptable}

Les trois marches se lisent mer → C1, C1 → C2 et C2 → C3. Le quatrième terme du calcul par branche est la dérivation C1 → C3. Le plafond utilise Q marin à chaque marche et somme à ρ g Q (0 − z₃) η. La répartition par branche utilise les débits Q, q₁₂, q₂₃ et q₁₃ après évaporation. Les deux calculs emploient 1 025 kg/m³, 9,81 m/s² et η = 0,85, sans pertes de charge des tracés. Les niveaux sont les équilibres sur fond fixe, avec piège central et sans C0. Les remparts T1 s’appliquent aux cuvettes indiquées, dont le nœud 261 partagé par deux implantations. Moghra C2 (63) conserve son seuil d’origine. C3 conserve sa courbe et sa limite de stockage de référence. Les rehausses redistribuent la chute totale entre marches.

## T4. Récolte du dépôt

{htable}

R est une capacité constante, en Mt/an, exercée à mesure que du solide devient disponible. À chaque pas, la masse exportée est le minimum entre R × Δt et le dépôt après précipitation. L’eau et le volume solide résiduel déterminent la cote de C3. Les calculs commencent sans dépôt. Le sel récolté figure du côté des sorties du bilan.

La recherche encadre la capacité minimale qui évite les deux arrêts pendant 300 ans à 0,02 Mt/an près. La borne haute a été simulée avec succès. À 25 m³/s, elle laisse très peu d’eau libre au terme des 300 ans. À 50 m³/s, la capacité minimale pour cet horizon est zéro, tandis que la masse du dépôt continue de croître. Pour un régime durable avec stocks dissous et solide bornés, la récolte moyenne doit égaler l’apport Q × 38, soit 100 % du sel entrant. Le temps de mise en saturation explique que le cumul récolté sur 300 ans soit inférieur à 300 fois la capacité durable. La référence de 20 Mt/an sur environ 80 km² du bassin 5 est le repère industriel fourni par l’addendum. Elle situe l’échelle de manutention, sans valider le stockage final ou la valorisation du sel de Qattara.

## Domaine de validité et reproduction

Les résidus relatifs maximaux vérifiés à chaque pas des relances Ouest 50, des calculs C0 et de la recherche de récolte valent {wr:.2e} pour l’eau et {sr:.2e} pour le sel. Le calcul sans extension reproduit les états annuels de la référence Ouest 50. Les valeurs spatiales restent à la précision de la grille de 3″. La paroi verticale est une hypothèse géométrique. Sa stabilité, les fuites, la revanche, l’emprise des talus et la tenue de la stratification à 4 m demandent des mesures distinctes.

Dans l’environnement décrit par le [README](README.md), lancer `python -m src.extensions` puis `pytest -q`. Les courbes complètes et les bilans se trouvent dans [les résultats JSON](out/extensions_results.json) et [le tableau CSV](out/extensions_summary.csv). [Carte des contours et de C0](out/figs/extensions_remparts_C0.png) · [Brouillon scientifique, §7.1](https://drive.google.com/open?id=1YFdHmBODQFRL6GxNWmn6oisI0avOC6-a)

L’addendum utilise les propositions eau–sel du modèle A0 et les emprises Copernicus du premier calcul. Aucun concept propre à T36 n’a été nécessaire.
"""
    (ROOT / "LOG_extensions_FR.md").write_text(text)
