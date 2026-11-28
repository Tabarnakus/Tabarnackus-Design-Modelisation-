# Qattara — extensions au modèle sur relief réel

## Verdict en trois lignes

À 50 m³/s sur Ouest, deux rehausses de 2,90 et 1,08 m donnent 4 m de profondeur moyenne. La salinité stationnaire reste à 40,03 et 67,31 g/L.  
Un marais de 20 km² requiert 2,220 m³/s d’eau douce et 23,97 MW continus. Deux biefs de 12 et 8 km² tiennent sur le relief de Moghra.  
Ouest à 50 m³/s tient 300 ans sans récolte. Pour équilibrer durablement l’apport de sel, la capacité de récolte atteint 59,92 Mt/an, environ trois fois le repère du bassin 5 de la mer Morte.

## T1. Profondeur et linéaire des remparts

| Rôle | Nœud | A (km²) | V initial (km³) | ΔV à +10 m (km³) | Profondeur initiale (m) | Rehausse pour ≥4 m | Extérieur (km) | Rives internes (km) | Total (km) |
|---|---|---|---|---|---|---|---|---|---|
| Ouest C1 / Est C2 | 261 | 45,8 | 0,050 | 0,458 | 1,10 | 2,90 | 69,0 | 25,1 | 94,1 |
| Ouest C2 | 96 | 345,9 | 1,009 | 3,459 | 2,92 | 1,08 | 262,5 | 182,5 | 445,0 |
| Est C1 | 335 | 20,6 | 0,101 | 0,206 | 4,89 | 0,00 | 37,0 | 14,1 | 51,2 |
| Moghra C1 | 324 | 138,7 | 1,865 | 1,387 | 13,45 | 0,00 | 147,9 | 10,2 | 158,1 |

Pour une paroi verticale au contour du seuil, A(z) = A_seuil et ΔV = A_seuil × rehausse / 1 000. L’aire ajoutée est nulle aux 21 niveaux testés par cuvette, de +0 à +10 m par pas de 0,5 m. La profondeur augmente de la rehausse. Les cuvettes 335 et 324 dépassent déjà 4 m. Le linéaire suit les bords de pixels non simplifiés à 3″ sur l’ellipsoïde WGS84. Il inclut les rives internes si les îlots doivent rester secs. Ce périmètre dépend de la résolution et surestime les alignements rectifiés.

Dans la relance Ouest à 50 m³/s, V₁ passe de 0,050 à 0,183 km³ et V₂ de 1,009 à 1,384 km³. A₁ et A₂ restent à 45,8 et 345,9 km². À 100 ans, A₃ vaut 724,6 km² sur fond naturel et 724,6 km² avec remparts. Les deux solutions atteignent 40,03 et 67,31 g/L à l’équilibre. Le stockage modifie les temps de renouvellement. Les deux configurations exigent Q **strictement supérieur à 24,351 m³/s** au démarrage à 38 g/L pour que q₂₃ soit positif. Ce seuil suit Q > e₁ + e₂/(1 − f_w). Les autres limites, dont le seuil terminal, restent à vérifier pour chaque débit.

## T2. Marais et zonage

| Site | A₀ (km²) | Qf min (m³/s) | Vers C1 (m³/s) | MW continus | GWc PV | s₁ (g/L) | s₂ (g/L) | Δs₁ / Δs₂ (g/L) | Puits le plus proche (km) |
|---|---|---|---|---|---|---|---|---|---|
| Moghra | 10 | 1,110 | 0,555 | 11,99 | 0,048 | 39,58 | 66,01 | -0,45 / -1,30 | 5,35 |
| Moghra, 12 + 8 | 20 | 2,220 | 1,110 | 23,97 | 0,096 | 39,14 | 64,76 | -0,89 / -2,55 | 2,27 |
| Moghra, sensibilité | 50 | 5,549 | 2,775 | 59,93 | 0,240 | 37,88 | 61,27 | -2,15 / -6,04 | 2,03 |
| Près de l’entrée Ouest | 10 | 1,110 | 0,555 | 11,99 | 0,048 | 39,58 | 66,01 | -0,45 / -1,30 | 31,92 |

Les débits et puissances correspondent à 50 m³/s d’eau de mer **auxquels s’ajoute** le perméat à 0,5 g/L. Pour s₀ = 1 g/L à l’équilibre, Qf = 2 E A₀ et la moitié du perméat déborde vers C1. Le calcul utilise 3 kWh/m³ et un facteur de capacité PV de 0,25. Le bilan compte le sel du perméat et celui de l’eau marine. Le concentrat de dessalement reste extérieur au périmètre du modèle. La puissance PV est une puissance crête dimensionnée sur l’énergie annuelle. La fourniture continue dépend aussi du stockage ou du réseau.

À Moghra, une seule nappe d’eau connectée au point bas passe de **12,05 à 31,55 km²** au col de -33,96 m. Une seule cellule de 20 km² est infaisable à ce col. La variante spatiale de 12 + 8 km² occupe deux branches disjointes à -33,98 et -35,60 m. Elle demande deux prises et deux exutoires réglés, chaque débit étant proportionnel à l’aire. Les simulations de dimensionnement démarrent à la salinité cible de C0, ce qui rend leur agrégation exacte à l’équilibre. La surface de 50 km² sert de sensibilité énergétique hors de la plage d’implantation de 10–20 km². Au nœud 303, à environ 6,5 km du fond de C1 Ouest, la cuvette de 15,91 km² accepte 10 km². Les cas de 20 et 50 km² y excèdent la capacité naturelle.

Les distances du tableau sont les minima planimétriques entre l’emprise humide et les quatre puits publiés. Pour le marais de 10 km², les distances individuelles P1 / P2 / P3 / P4 valent **8,25 / 6,80 / 5,35 / 7,57 km** à Moghra et **32,13 / 32,87 / 33,66 / 31,92 km** près de l’entrée Ouest. Le site doux de Moghra est donc plus proche des puits que les cellules salées d’Ouest, dont la distance minimale est d’environ 20,55 km. Les différences de cote vers C1 autorisent une chute brute positive. La connexion des marais partiellement remplis exige une prise sous leur seuil naturel. L’effet sur la recharge dépend de la perméabilité et du gradient piézométrique. [Coordonnées des quatre puits, Moustafa et al.](https://jes.journals.ekb.eg/article_406818_f92ce643885dae07ed125152a8294808.pdf)

## T3. Récupération de chute

| Site | Q (m³/s) | Configuration | z₃ (m) | Plafond des 3 marches (MW) | Pmax (MW) | Avec débits de branche, 3 marches + dérivation (MW) | Somme (MW) | État |
|---|---|---|---|---|---|---|---|---|
| Ouest | 10 | Naturel | — | — | — | — | — | débit C2 ≤ 0 à 0,0 ans |
| Ouest | 10 | Remparts | — | — | — | — | — | débit C2 ≤ 0 à 0,0 ans |
| Ouest | 25 | Naturel | -118,15 | 9,31 / 8,30 / 7,63 | 25,25 | 9,31 / 6,57 / 1,16 / 1,72 | 18,76 | viable |
| Ouest | 25 | Remparts | -118,15 | 8,69 / 8,69 / 7,86 | 25,25 | 8,69 / 6,88 / 1,20 / 1,79 | 18,55 | viable |
| Ouest | 50 | Naturel | -91,45 | 18,62 / 16,61 / 3,85 | 39,08 | 18,62 / 13,88 / 1,78 / 2,33 | 36,61 | viable |
| Ouest | 50 | Remparts | -91,45 | 17,39 / 17,39 / 4,31 | 39,08 | 17,39 / 14,52 / 2,00 / 2,47 | 36,38 | viable |
| Ouest | 100 | Naturel | -82,85 | 37,25 / 33,22 / 0,34 | 70,81 | 37,25 / 28,49 / 0,23 / 3,93 | 69,89 | viable |
| Ouest | 100 | Remparts | -82,85 | 34,77 / 34,77 / 1,27 | 70,81 | 34,77 / 29,82 / 0,85 / 4,22 | 69,66 | viable |
| Est | 10 | Naturel | -118,70 | 0,87 / 2,85 / 6,42 | 10,15 | 0,87 / 2,22 / 3,41 / 0,99 | 7,50 | viable |
| Est | 10 | Remparts | -118,70 | 0,87 / 2,60 / 6,67 | 10,15 | 0,87 / 2,03 / 3,54 / 0,99 | 7,43 | viable |
| Est | 25 | Naturel | -95,45 | 2,18 / 7,13 / 11,08 | 20,40 | 2,18 / 5,99 / 8,19 / 2,09 | 18,44 | viable |
| Est | 25 | Remparts | -95,45 | 2,18 / 6,51 / 11,70 | 20,40 | 2,18 / 5,47 / 8,65 / 2,09 | 18,38 | viable |
| Est | 50 | Naturel | -85,30 | 4,36 / 14,26 / 17,83 | 36,45 | 4,36 / 12,26 / 14,43 / 3,76 | 34,82 | viable |
| Est | 50 | Remparts | -85,30 | 4,36 / 13,02 / 19,07 | 36,45 | 4,36 / 11,20 / 15,43 / 3,76 | 34,75 | viable |
| Est | 100 | Naturel | -81,95 | 8,73 / 28,52 / 32,79 | 70,04 | 8,73 / 24,81 / 27,70 / 7,27 | 68,51 | viable |
| Est | 100 | Remparts | -81,95 | 8,73 / 26,04 / 35,27 | 70,04 | 8,73 / 22,66 / 29,79 / 7,27 | 68,45 | viable |
| Moghra | 10 | Naturel | — | — | — | — | — | débit C2 ≤ 0 à 0,0 ans |
| Moghra | 10 | Remparts | — | — | — | — | — | débit C2 ≤ 0 à 0,0 ans |
| Moghra | 25 | Naturel | -112,80 | 2,49 / 15,73 / 5,88 | 24,10 | 2,49 / 9,65 / 1,49 / 1,81 | 15,45 | viable |
| Moghra | 25 | Remparts | -112,80 | 2,49 / 15,73 / 5,88 | 24,10 | 2,49 / 9,65 / 1,49 / 1,81 | 15,45 | viable |
| Moghra | 50 | Naturel | -89,60 | 4,99 / 31,47 / 1,84 | 38,29 | 4,99 / 23,46 / 1,01 / 3,39 | 32,85 | viable |
| Moghra | 50 | Remparts | -89,60 | 4,99 / 31,47 / 1,84 | 38,29 | 4,99 / 23,46 / 1,01 / 3,39 | 32,85 | viable |
| Moghra | 100 | Naturel | — | — | — | — | — | débordement C3 à 10,5 ans |
| Moghra | 100 | Remparts | — | — | — | — | — | débordement C3 à 10,5 ans |

Les trois marches se lisent mer → C1, C1 → C2 et C2 → C3. Le quatrième terme du calcul par branche est la dérivation C1 → C3. Le plafond utilise Q marin à chaque marche et somme à ρ g Q (0 − z₃) η. La répartition par branche utilise les débits Q, q₁₂, q₂₃ et q₁₃ après évaporation. Les deux calculs emploient 1 025 kg/m³, 9,81 m/s² et η = 0,85, sans pertes de charge des tracés. Les niveaux sont les équilibres sur fond fixe, avec piège central et sans C0. Les remparts T1 s’appliquent aux cuvettes indiquées, dont le nœud 261 partagé par deux implantations. Moghra C2 (63) conserve son seuil d’origine. C3 conserve sa courbe et sa limite de stockage de référence. Les rehausses redistribuent la chute totale entre marches.

## T4. Récolte du dépôt

| Q (m³/s) | Sel entrant (Mt/an) | Dernier échec (Mt/an) | Capacité viable à 300 ans (Mt/an) | % entrant | Eau à 300 ans au seuil viable (km³) | Capacité durable (Mt/an) | Récolte durable cumulée à 300 ans (Mt) |
|---|---|---|---|---|---|---|---|
| 25 | 29,959 | 24,3857 | 24,4004 | 81,45 | 0,0030 | 29,959 | 8 523,8 |
| 50 | 59,918 | — | 0,0000 | 0,00 | 1,2558 | 59,918 | 14 452,8 |
| 100 | 119,837 | 51,9166 | 51,9312 | 43,33 | 14,6531 | 119,837 | 27 869,5 |

R est une capacité constante, en Mt/an, exercée à mesure que du solide devient disponible. À chaque pas, la masse exportée est le minimum entre R × Δt et le dépôt après précipitation. L’eau et le volume solide résiduel déterminent la cote de C3. Les calculs commencent sans dépôt. Le sel récolté figure du côté des sorties du bilan.

La recherche encadre la capacité minimale qui évite les deux arrêts pendant 300 ans à 0,02 Mt/an près. La borne haute a été simulée avec succès. À 25 m³/s, elle laisse très peu d’eau libre au terme des 300 ans. À 50 m³/s, la capacité minimale pour cet horizon est zéro, tandis que la masse du dépôt continue de croître. Pour un régime durable avec stocks dissous et solide bornés, la récolte moyenne doit égaler l’apport Q × 38, soit 100 % du sel entrant. Le temps de mise en saturation explique que le cumul récolté sur 300 ans soit inférieur à 300 fois la capacité durable. La référence de 20 Mt/an sur environ 80 km² du bassin 5 est le repère industriel fourni par l’addendum. Elle situe l’échelle de manutention, sans valider le stockage final ou la valorisation du sel de Qattara.

## Domaine de validité et reproduction

Les résidus relatifs maximaux vérifiés à chaque pas des relances Ouest 50, des calculs C0 et de la recherche de récolte valent 6.53e-12 pour l’eau et 5.70e-12 pour le sel. Le calcul sans extension reproduit les états annuels de la référence Ouest 50. Les valeurs spatiales restent à la précision de la grille de 3″. La paroi verticale est une hypothèse géométrique. Sa stabilité, les fuites, la revanche, l’emprise des talus et la tenue de la stratification à 4 m demandent des mesures distinctes.

Dans l’environnement décrit par le [README](README.md), lancer `python -m src.extensions` puis `pytest -q`. Les courbes complètes et les bilans se trouvent dans [les résultats JSON](out/extensions_results.json) et [le tableau CSV](out/extensions_summary.csv). [Carte des contours et de C0](out/figs/extensions_remparts_C0.png) · [Brouillon scientifique, §7.1](https://drive.google.com/open?id=1YFdHmBODQFRL6GxNWmn6oisI0avOC6-a)

L’addendum utilise les propositions eau–sel du modèle A0 et les emprises Copernicus du premier calcul. Aucun concept propre à T36 n’a été nécessaire.
