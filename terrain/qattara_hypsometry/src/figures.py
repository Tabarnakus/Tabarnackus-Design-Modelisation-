"""Research figures for the connected terrain and the three routed scenarios."""

import csv
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from .basins import LAYOUTS, footprint
from .dem import ATTR, LANDMARKS, OUT, transform
from .hypsometry import table

COLORS = ["#327a9d", "#d0801e", "#763c85"]


def finish(fig, name, osm=False):
    note = ATTR + (" | © OpenStreetMap contributors, ODbL." if osm else "")
    fig.text(0.015, 0.012, "\n".join(textwrap.wrap(note, 135)), fontsize=7, color="#434a50")
    fig.tight_layout(rect=(0, 0.055, 1, 0.97))
    fig.savefig(OUT / "figs" / (name + ".png"), dpi=155)
    plt.close(fig)


def figures(nodes, terrain, geoms, results):
    (OUT / "figs").mkdir(exist_ok=True)
    plt.rcParams.update(
        {
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.titlelocation": "left",
            "font.size": 10,
        }
    )
    curve = table(OUT / "hypsometry_qattara.csv")
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
    for ax, key, ylabel, rg in zip(
        axes, ["A_km2", "V_km3"], ["Surface (km²)", "Volume (km³)"], [(11600, 12000), (197, 200)]
    ):
        ax.plot(curve["z"], curve[key], color=COLORS[0], lw=2)
        ax.plot([-60, -60], rg, color=COLORS[1], lw=6, label="Intervalle du brief")
        ax.scatter(
            -60, curve[key][curve["z"] == -60], s=23, color="#172735", zorder=4, label="MNT à −60 m"
        )
        ax.set(xlabel="Cote EGM2008 (m)", ylabel=ylabel)
        ax.grid(alpha=0.2)
        ax.legend(fontsize=8)
    fig.suptitle("Qattara • eau connectée au point le plus bas", fontsize=15)
    finish(fig, "hypsometrie")
    fig, axes = plt.subplots(3, 4, figsize=(13, 8), sharex=True, sharey=True)
    for r in results:
        if r["trap"] != "central":
            continue
        ax = axes[list(LAYOUTS).index(r["layout"]), [10, 25, 50, 100].index(r["Q_m3s"])]
        m = r["fixed_bed"]
        series = m["annual"]
        ax.set_title(f"{r['layout']} · {r['Q_m3s']} m³/s", fontsize=10)
        if len(series) == 1:
            ax.text(0.5, 0.45, "Débit insuffisant", ha="center", transform=ax.transAxes)
        else:
            for j, color in enumerate(COLORS, 1):
                ax.plot([x["year"] for x in series], [x[f"s{j}_g_L"] for x in series], color=color)
            if m["status"] != "horizon":
                ax.text(0.12, 0.55, "Débordement", transform=ax.transAxes)
        ax.grid(alpha=0.18)
        ax.set_ylim(0, 340)
    for ax in axes[:, 0]:
        ax.set_ylabel("Salinité (g/L)")
    for ax in axes[-1]:
        ax.set_xlabel("Temps (ans)")
    fig.suptitle("Salinités au cours des 300 ans • piège central, fond fixe")
    fig.legend(
        [Line2D([], [], color=c) for c in COLORS],
        ["C1", "C2", "C3"],
        loc="upper right",
        ncol=3,
        frameon=False,
    )
    finish(fig, "salinites")
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.6), sharey=True)
    for ax, name in zip(axes, LAYOUTS):
        for q, color in zip([10, 25, 50, 100], ["#587b46", "#d08424", "#31749a", "#8a486e"]):
            r = next(
                r for r in results if (r["layout"], r["trap"], r["Q_m3s"]) == (name, "central", q)
            )
            for key, ls in [("fixed_bed", "-"), ("sediment_displacement", "--")]:
                m = r[key]
                ts = m["annual"]
                if len(ts) > 1:
                    ax.plot(
                        [x["year"] for x in ts],
                        [x["A3_km2"] for x in ts],
                        ls,
                        color=color,
                        lw=1.7,
                        label=f"{q} m³/s" if ls == "-" else None,
                    )
        ax.set(title=name, xlabel="Temps (ans)")
        ax.grid(alpha=0.2)
        ax.legend(fontsize=8)
    axes[0].set_ylabel("Surface terminale (km²)")
    fig.suptitle("Cellule 3 • fond fixe (trait plein) et déplacement par l’halite (tirets)")
    finish(fig, "croissance_A3")
    with (OUT / "route_profiles.csv").open() as f:
        profiles = list(csv.DictReader(f))
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.3), sharey=True)
    for ax, name, color in zip(axes, LAYOUTS, COLORS):
        pts = [p for p in profiles if p["layout"] == name]
        x = np.array([float(p["km"]) for p in pts])
        y = np.array([float(p["z_m"]) for p in pts])
        ax.fill_between(x, 0, y, color=color, alpha=0.19)
        ax.plot(x, y, color=color)
        hi = y.argmax()
        ax.plot(x[hi], y[hi], "o", color=color)
        ax.set_title(f"{name} · point haut {y[hi]:.0f} m")
        ax.axhline(0, color="0.4", lw=0.7)
        ax.set_xlabel("Distance depuis la côte (km)")
    axes[0].set_ylabel("Altitude du terrain (m EGM2008)")
    fig.suptitle("Trois profils géodésiques de la Méditerranée au fond de la cellule d’entrée")
    finish(fig, "profils", True)
    fig, axes = plt.subplots(3, 1, figsize=(9.5, 13))
    gt = transform(3)

    def extent(r, c, sh, scale=1):
        return [
            gt[0] + gt[1] * c,
            gt[0] + gt[1] * (c + sh[1] * scale),
            gt[3] + gt[5] * (r + sh[0] * scale),
            gt[3] + gt[5] * r,
        ]

    for ax, (name, ids) in zip(axes, LAYOUTS.items()):
        backdrop = terrain[::5, ::5]
        im = ax.imshow(
            backdrop,
            extent=extent(0, 0, backdrop.shape, 5),
            cmap=LinearSegmentedColormap.from_list(
                "desert", ["#eadbae", "#d4c497", "#b99e77", "#927d69", "#645d57"]
            ),
            vmin=-160,
            vmax=340,
            alpha=0.85,
        )
        r = next(
            row
            for row in results
            if (row["layout"], row["trap"], row["Q_m3s"]) == (name, "central", 50)
        )
        g = geoms[name]
        state = r["fixed_bed"]["equilibrium_analytic"]
        masks = [footprint(nodes[i], terrain) for i in ids[:2]] + [
            (g.state(state["occupied_km3"])[2], g.r, g.c)
        ]
        for (mask, rr, cc), color in zip(masks, COLORS):
            ax.imshow(
                np.ma.masked_where(~mask, mask),
                extent=extent(rr, cc, mask.shape),
                cmap=ListedColormap([color]),
                interpolation="nearest",
                zorder=3,
            )
        pts = [p for p in profiles if p["layout"] == name]
        ax.plot(
            [float(p["lon"]) for p in pts],
            [float(p["lat"]) for p in pts],
            ls=":",
            color="#322e26",
            lw=1.5,
        )
        for j, idx in enumerate(ids[:2], 1):
            ax.annotate(
                f"C{j}",
                nodes[idx]["bottom_lonlat"],
                xytext=(2, -10),
                textcoords="offset points",
                fontsize=8,
                weight="bold",
                color="#192627",
            )
        for title, (x, y) in LANDMARKS.items():
            ax.plot(x, y, ".", color="#222222")
            ax.annotate(title, (x, y), xytext=(4, 5), textcoords="offset points", fontsize=8)
        ax.set(
            xlim=(25.35, 29.4),
            ylim=(28.98, 30.99),
            ylabel="Latitude (°N)",
            title=f"{name} · seuils {nodes[ids[0]]['z']:.1f} et {nodes[ids[1]]['z']:.1f} m",
        )
        ax.set_aspect(1 / np.cos(np.deg2rad(30)))
        cb = fig.colorbar(im, ax=ax, fraction=0.022, pad=0.015)
        cb.set_label("Relief (m)", fontsize=8)
    axes[-1].set_xlabel("Longitude (°E)")
    fig.suptitle("Trois implantations à 50 m³/s • contours d’équilibre sur fond fixe")
    axes[0].legend(
        handles=[Patch(color=c, label=f"C{i}") for i, c in enumerate(COLORS, 1)],
        loc="lower right",
        ncol=3,
    )
    finish(fig, "relief_cellules", True)
