# Self-Sorting Compartmentalized Saline Lakes — Qattara Depression

Design and modelling of a modular, self-sorting compartmentalized lake for an endorheic desert depression below sea level, applied to the Qattara Depression (Egypt). Evaporation, gravity and density-driven exchange separate salt passively across a cascade of cells: a near-marine inlet cell, an intermediate cell and a terminal crystallizer.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24639361.svg)](https://doi.org/10.5281/zenodo.24639361)

**Status:** preprint v1.0 (28 November 2026). This is a design-and-modelling paper, not a project proposal: it bounds a design space.

**Paper:** [`paper/Qattara_self_sorting_lake_v1.0.pdf`](paper/Qattara_self_sorting_lake_v1.0.pdf) · source [`paper/PAPER_design_modelling_v12.md`](paper/PAPER_design_modelling_v12.md)

## Main results (Ouest layout, 50 m³/s, real terrain)

| Quantity | Value |
|---|---|
| Inlet / intermediate / terminal salinity | 40 / 67 / 320 g/L |
| Total area at equilibrium (fixed bed) | 1,119 km² |
| Minimum inflow to sustain both saline cells | 24.35 m³/s |
| Lifetime on terminal storage, no harvest | > 300 years |
| Hydropower ceiling | 39.1 MW |
| Salt return to sea (3 m pipe in tunnel, 463 km) | 13.8 MW |
| Brine bleed 5.94 m³/s from the terminal cell | net deposition 0, terminal cell 578 km², lifetime unlimited, ≈ 14 MW |
| Transferability | Sebkha Tah: no natural cascade · Chott Melrhir: 15.8–28.5 m³/s only, two Ramsar sites, no gravity supply |
| Water and salt closure residuals | < 10⁻¹¹ |

Open engineering question: the 160–190 km inter-cell transfer. A sealed channel or a closed conduit is required for aquifer protection (paper Section 6.7).

## Repository layout

```
paper/
  Qattara_self_sorting_lake_v1.0.pdf   preprint v1.0
  PAPER_design_modelling_v12.md        manuscript source (Markdown)
  build/                               PDF build (pandoc + XeLaTeX)
a0_model/
  a0_bilan_ferme.py               closed water–salt model, prismatic reference (non-regression anchor)
  a0_transit_losses.py            inter-cell transfer losses: evaporation and seepage
  a0_conduit_sensitivity.py       closed-conduit diameter: capacity, head loss, cost
  a0_brine_bleed.py               terminal-cell brine bleed on the real terrain (non-regression vs branch T)
terrain/qattara_hypsometry/         DEM pipeline (Copernicus GLO-30), hypsometry, merge tree,
                                  cell model on real terrain, extensions T1–T8, tests, outputs
```

## Reproduce

A0 models (Python 3, standard library only):

```bash
python3 a0_model/a0_bilan_ferme.py
python3 a0_model/a0_transit_losses.py
python3 a0_model/a0_conduit_sensitivity.py
python3 a0_model/a0_brine_bleed.py      # needs the terrain outputs in terrain/
```

PDF:

```bash
cd paper/build && python3 build.py ../PAPER_design_modelling_v12.md ../Qattara_self_sorting_lake_v1.0.pdf
```

Terrain pipeline: needs GDAL, a C++17 compiler, about 8 GiB of RAM, and HTTPS access to the AWS DEM tiles on the first run. See `terrain/qattara_hypsometry/README.md`.

```bash
cd terrain/qattara_hypsometry
python -m pip install -r requirements.txt
python run_all.py
python -m src.salt_pathways
python -m src.transfer_sites
python -m pytest -q
```

`tests/test_water_salt.py` runs without GDAL. The other tests need GDAL.

## Method

The work was run as independent computational analysis branches (A0, A1, A2, DA, RC, T and two further reviewers), compared in written review rounds. A0 wrote the closed models and the manuscript; T wrote the terrain pipeline and extension runs; the others reviewed and recomputed. All branches are generative AI systems; their identity is deliberately not reported, so the results can be judged on reproducibility alone. Author and coordination: Richard Bélisle (Tabarnakus). See the paper for details.

## Other ideas in this repository

| Folder | Topic | Status |
|---|---|---|
| [`ideas/lac-tremblant/`](ideas/lac-tremblant/README.md) | Lac Tremblant (Québec): rainbow smelt and lake trout. Evidence-graded dossier, threshold model of lake-trout replacement without stocking, literature and data compilation (in French) | Work in progress, v0.1.0 |

These folders are not part of the Qattara preprint and are not covered by its DOI.

## Data attribution

- Terrain: produced using Copernicus WorldDEM-30 © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA.
- Infrastructure and wells: © OpenStreetMap contributors, ODbL.
- Transferability runs: Terrain Tiles (Skadi, AWS Open Data); GeoNames (CC BY 4.0); protected areas from the WDPA (UNEP-WCMC and IUCN) and the Ramsar Sites Information Service.

## License

- Code (`a0_model/`, `terrain/` source, `paper/build/`): MIT, see `LICENSE`.
- Paper, text and figures: CC BY 4.0, see `LICENSE-CC-BY-4.0.md`.
- `ideas/`: code under MIT, texts, figures and compiled data under CC BY 4.0; data from public sources keep their producers' terms (see each folder's source catalogue).
- Data outputs derived from Copernicus DEM, OpenStreetMap and other sources keep the attributions above.
