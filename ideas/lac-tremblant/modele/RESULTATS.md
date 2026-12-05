# Modèle A0 : résultats de l'analyse de seuils (éperlan et touladi)

Date : 2026-12-03 · Branche A0 · Code : `a0_modele_seuils.py`, `a0_figures.py` · Résultats : `a0_resultats.json` (20 000 tirages, graine 20261203) · Figures : `figures/`.

## 0. Ce que ce modèle est, et n'est pas

Une analyse de seuils : il calcule **ce qui doit être vrai** pour que le touladi et l'éperlan se remplacent seuls. Ce n'est pas une prévision du nombre de poissons : la capacité du lac, la capturabilité aux filets et la plupart des paramètres locaux sont introuvables (voir `../donnees_A1/L7/lacunes.md`). Les bandes d'incertitude couvrent seulement les paramètres tirés au hasard, pas les hypothèses de structure ci-dessous.

## 1. Hypothèses de structure

| Code | Hypothèse | Effet si fausse |
|---|---|---|
| T1 | Touladi à peu près stable 2009–2019, soutenu par l'ensemencement (MFFP 2021) | Si la population baisse déjà, les déclins ci-dessous sont sous-estimés |
| T2 | La part d'ensemencés dans les captures (41–44 %) égale leur part dans les recrues ; même survie et fécondité une fois aux filets | Si les ensemencés survivent moins bien, la part sauvage réelle est plus grande et le déclin plus lent |
| T3 | La mortalité totale observée (32–46 %/an) s'applique dès 4 ans | Change le niveau, pas la logique |
| T4 | Pas de compensation à faible densité | Les déclins réels seraient plus lents à faible abondance |
| E1 | Éperlan : recrue à 1 an, survie adulte constante, âge max 7 ans | — |

Croissance : von Bertalanffy ajustée aux trois repères de Tremblant (45 cm à 5,5 ans ; 55 cm à 8,5 ; 65 cm à 12,5), masse par loi cubique calée sur la moyenne de Tremblant (44,3 cm, 0,86 kg). Résultat : environ 56 cm et 1,8 kg à 9 ans.

## 2. Résultats touladi

**R1 — Sans ensemencement, le touladi ne se remplace pas** (`figures/fig1_touladi_sans_ensemencement.png`). La composante sauvage ne remplace qu'environ 56–59 % de ses recrues par génération (= 1 − part d'ensemencés). Taux annuel : 0,945–0,957.

| Horizon après arrêt de l'ensemencement | Abondance relative (médiane, 5e–95e) |
|---|---|
| 10 ans | 61 % (57–65 %) |
| 25 ans | 29 % (24–34 %) |
| 40 ans | 14 % (10–18 %) |

L'idée de terrain « très peu de touladi dans 25 à 40 ans » est appuyée **dans le scénario où l'ensemencement cesse** et où rien d'autre ne change. Avec l'ensemencement maintenu, la population reste stable par construction (T1), mais sous les seuils de biomasse.

**R2 — Deux leviers, chiffrés (`figures/fig2_compromis_mortalite_survie.png`).** Pour que le touladi se remplace seul, il faut l'un ou l'autre, ou une combinaison :
- multiplier la survie des jeunes (œuf → 4 ans) par **1,70 à 1,78** ; c'est le levier « nourriture et nurserie » (éperlan, prédation au littoral) ;
- ou réduire la mortalité annuelle des 4 ans et plus de 42 % à environ **37 %** (cas central ; 28–41 % selon les tirages).

Une baisse de cinq points de mortalité adulte vaut à peu près une hausse de 74 % de la survie des jeunes, parce que les femelles ne fraient qu'à 9 ans.

**R3 — L'écart de mortalité inexpliqué.** La mortalité naturelle d'un touladi adulte est d'environ 7–12 %/an (analogue Michigan). L'observé à Tremblant est 32–46 %. L'excès (Z additionnel médian 0,40) est grand : si la remise à l'eau (9 % de mortalité par capture, étude télémétrique) l'expliquait seule, chaque touladi devrait être pris **3 à 4 fois par an**. C'est invraisemblable. Il reste trois explications à départager : la prédation sur les adultes (maskinongé), un prélèvement non déclaré, ou une estimation de mortalité biaisée (une courbe de captures est sensible aux variations d'ensemencement). **C'est la question la plus rentable du dossier** : identifier cet excès, c'est trouver le levier R2 côté adultes.

**R4 — Besoin alimentaire.** Avec la ration de simulation disponible (0,006 kg/kg/jour, tous aliments), chaque kg de touladi consomme environ 2,2 kg de proies par an. La conversion en nombre d'éperlans exige la masse des proies et la biomasse de touladi : introuvables.

## 3. Résultats éperlan

**R5 — L'éperlan est très résilient quand les œufs éclosent.** Pour se remplacer, il lui suffit d'une survie œuf → recrue d'environ 0,03 % (0,007–0,15 %). Avec une éclosion naturelle de 0,5–7,2 %, la survie larve → recrue requise n'est que d'environ 1,6 % (0,2–12 %). À titre de repère, 21 % des larves survivent aux 45 premiers jours au lac Champlain. Conséquence : un effondrement exige une **éclosion quasi nulle** ou une mortalité très forte des larves et juvéniles. C'est cohérent avec l'absence de fraie observée sur le terrain (observation non publiée).

**R6 — L'incubation contourne le goulot.** Incubateur (66–98 % d'éclosion) contre éclosion naturelle : gain de 13 à 145 fois (médiane 42). Avec incubation, la survie larve → recrue requise tombe à environ 0,04 %.

**R7 — Test critique, peu coûteux.** Avec un âge maximal de 7 ans, dix ans d'échec total de la fraie ne laisseraient **aucun** éperlan né avant l'échec. Si on trouve encore des éperlans dans les estomacs, il n'y a que trois origines possibles :
1. une fraie résiduelle ailleurs (hauts-fonds, autre ruisseau) → présence de **jeunes** éperlans (1–2 ans) ;
2. les poissons du transfert de 2021 → éperlans **âgés** seulement, 5 ans et plus en 2026 ;
3. un échec plus récent ou partiel.

Mesurer la taille (ou l'âge par otolithes) des éperlans trouvés dans les estomacs tranche entre ces cas.

## 4. Ce que ça change pour le design

1. Le transfert Ouimet + incubation (`../dossier/DOSSIER.md`, section 8) est justifié par R5–R6, mais **il ne suffit pas pour le touladi si l'excès de mortalité adulte (R3) persiste** : il agit sur la survie des jeunes, levier qui demande +74 %.
2. Le pilote le plus informatif est double : (a) diagnostic des ruisseaux et incubation sur un ruisseau ; (b) explication de l'excès de mortalité adulte (marquage-recapture ou télémétrie, examen des blessures, enquête sur le prélèvement).
3. Le test R7 (âge des éperlans dans les estomacs) se fait dès maintenant, avec les estomacs déjà prélevés par les pêcheurs.

## 5. Critères pass/fail mis à jour

| # | Critère | Valeur |
|---|---|---|
| P1 | Remplacement du touladi sans ensemencement | taux annuel ≥ 1 sur ≥ 80 % des tirages |
| P2 | Mortalité annuelle adulte | ≤ 37 % (cas central) si la survie des jeunes ne change pas |
| P3 | Survie des jeunes touladis | ≥ 1,74 × l'actuelle si la mortalité adulte ne change pas |
| P4 | Éperlan | éclosion mesurée qui donne une survie larve → recrue requise ≤ la valeur mesurée sur le terrain |
| P5 | BPUE ≥ 5,1 et reproductrices ≥ 1,6 kg/filet | non évaluable sans capturabilité ; à calibrer sur les inventaires |

## 6. Limites

- Les plages éperlan viennent d'analogues (estuaire du Saint-Laurent, lac Supérieur, Champlain, Massachusetts), pas de Tremblant.
- R1 et R2 reposent sur T1–T2 ; une donnée sur la survie des ensemencés changerait les chiffres.
- Pas de lien quantitatif entre abondance d'éperlan et survie des jeunes touladis : c'est la donnée qui permettrait de relier les deux modules.
- Les scénarios climatiques ne sont pas encore branchés : aucune donnée locale ne lie la température à la survie d'un des deux poissons.

## 7. Sources

MFFP (2021) ; données A1 (`../donnees_A1`, sources R, V, E, I, F, CH, PL) ; étude intégrée du lac Tremblant (2022). Détails dans `../donnees_A1/sources.csv`.
