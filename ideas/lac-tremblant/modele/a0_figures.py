"""Figures du modèle A0 Tremblant (lit a0_figures_data.json)."""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
S1, S2, S3 = "#257de0", "#f47230", "#00b894"

plt.rcParams.update({
    "font.size": 11, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.titlecolor": INK,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
})

d = json.load(open("a0_figures_data.json", encoding="utf-8"))
years = np.array(d["years"])

# Figure 1 : touladi sans ensemencement
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=160)
ax.fill_between(years, d["traj"]["5"], d["traj"]["95"], color=S1, alpha=0.18, linewidth=0)
ax.plot(years, d["traj"]["50"], color=S1, lw=2, label="Arrêt de l'ensemencement (médiane)")
ax.plot(years, np.ones_like(years), color=S2, lw=2, ls="--", label="Ensemencement maintenu (stable par hypothèse)")
for yr in (10, 25, 40):
    v = d["traj"]["50"][yr]
    ax.plot([yr], [v], "o", ms=8, color=S1, mec="white", mew=2, zorder=3)
    ax.annotate(f"{v:.0%}", (yr, v), textcoords="offset points", xytext=(0, 10), ha="center", color=INK, fontsize=10)
ax.set_xlim(0, 40); ax.set_ylim(0, 1.1)
ax.set_xlabel("Années après l'arrêt de l'ensemencement")
ax.set_ylabel("Touladi, abondance relative (aujourd'hui = 1)")
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
ax.set_title("Touladi du lac Tremblant sans ensemencement, mortalité actuelle", loc="left", fontsize=12)
ax.legend(frameon=False, loc="upper right", fontsize=9, labelcolor=INK2)
fig.text(0.01, 0.005, "Modèle A0, hypothèses T1–T4. Bande : 5e–95e centiles des paramètres tirés ; "
         "l'incertitude structurelle n'y est pas incluse.", fontsize=8, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("fig1_touladi_sans_ensemencement.png")

# Figure 2 : compromis mortalité adulte / survie des jeunes
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=160)
A = np.array(d["A_grid"])
for key, col, lab in (("0.32", S3, "Mortalité observée 32 % (2002)"),
                      ("0.42", S1, "Mortalité observée 42 % (2019)"),
                      ("0.46", S2, "Mortalité observée 46 % (2009)")):
    y = np.array(d["compromis"][key], dtype=float)
    ax.plot(A * 100, y, color=col, lw=2, label=lab)
ax.axhline(1.0, color=AXIS, lw=1)
ax.annotate("Au-dessus de 1 : il faut aussi améliorer la survie des jeunes",
            (11, 1.03), color=INK2, fontsize=9)
ax.set_xlim(10, 47); ax.set_ylim(0, 2.0)
ax.set_xlabel("Mortalité annuelle des touladis de 4 ans et plus, visée (%)")
ax.set_ylabel("Survie des jeunes requise (× actuelle)")
ax.set_title("Ce qu'il faut pour que le touladi se remplace sans ensemencement", loc="left", fontsize=12)
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0, 0.93), fontsize=9, labelcolor=INK2)
fig.text(0.01, 0.005, "Cas central : 42,5 % de poissons ensemencés dans les captures, maturité à 9 ans. "
         "Courbe = remplacement exact.", fontsize=8, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("fig2_compromis_mortalite_survie.png")
print("ok")
