# Qattara — résultats pour les branches de recherche

## 1. Verdict

À 50 m³/s, **1 119 km² à l’équilibre hydraulique** sur fond fixe pour l’implantation Ouest, soit +1,8 % par rapport à 1 100 km².

**Ouest est retenue comme hypothèse de travail**. Les trois cellules atteignent 40,0 / 67,3 / 320 g/L. À 100 ans, elles couvrent 1 116 km² avec 2 498 Mt d’halite.

Avec déplacement par le dépôt, Ouest couvre 1 144 km² à 100 ans. Le stock solide croît, et le calcul à 300 ans décrit un état transitoire. À 100 m³/s, cette variante déborde dès 91,5 ans.

## 2. Validation du relief

| Repère | Calcul | Référence | Écart à la borne proche¹ | Tolérance | Verdict |
|---|---|---|---|---|---|
| Minimum (m) | -135,78 | -134 à -133 | -1,78 m | ±3 m | Conforme |
| A(−60 m), km² | 12 332,79 | 11 600 à 12 000 | 2,77 % | ±10 % | Conforme |
| V(−60 m), km³ | 225,34 | 197 à 200 | 12,67 % | ±15 % | Conforme |
| V(0 m), km³ | 1 213,17 | 1 213 à 1 340 | 0,00 % | ±15 % | Conforme |

À −60 m, les écarts au MNT brut sont de +3,32 km² et −0,030 km³. Le minimum protégé reste à sa position native. Les seuils vers le fond local de Qara et Moghra sont respectivement à −46,38 et −11,75 m. Siwa reste séparée jusqu’à 0 m. Les sources, l’effet d’un passage élargi et les seuils des cellules à deux résolutions figurent dans [la validation](out/validation.md).

## 3. Scénarios

Les résultats qui suivent utilisent le fond fixe pour permettre la comparaison avec A0. Les cotes sont en mètres EGM2008. Les distances correspondent à la rive la plus proche parmi les trois cellules à l’équilibre analytique. Une distance au bord peut être positive pour un point situé à l’intérieur du lac. Le GeoPackage et le tableau des distances précisent les intersections. Un tiret à 100 ans indique un arrêt physique antérieur.

| Site | Q (m³/s) | Piège | z₃ à 100 ans | A₁ / A₂ / A₃ (km²) | s₁ / s₂ / s₃ (g/L) | Halite (Mt) | m/siècle¹ | Saturation (an) | Siwa / puits OSM (km) | Fin du calcul |
|---|---|---|---|---|---|---|---|---|---|---|
| Ouest | 10 | central | — | 45,8 / 345,9 / — | — | — | — | — | — / — | débit C2 ≤ 0 à 0,0 ans |
| Ouest | 10 | absent | — | 45,8 / 345,9 / — | — | — | — | — | — / — | débit C2 ≤ 0 à 0,0 ans |
| Ouest | 10 | k = 1 | — | 45,8 / 345,9 / — | — | — | — | — | — / — | débit C2 ≤ 0 à 0,0 ans |
| Ouest | 25 | central | -118,1 | 45,8 / 345,9 / 164,3 | 42,3 / 204,2 / 320,0 | 2 586 | 9,72 | 15,5 | 109,4 / 23,8 | 300 ans |
| Ouest | 25 | absent | -120,8 | 45,8 / 345,9 / 145,1 | 42,3 / 165,2 / 320,0 | 2 760 | 11,74 | 13,9 | 109,5 / 23,8 | 300 ans |
| Ouest | 25 | k = 1 | -117,7 | 45,8 / 345,9 / 167,8 | 42,3 / 211,4 / 320,0 | 2 555 | 9,40 | 16,0 | 109,4 / 23,8 | 300 ans |
| Ouest | 50 | central | -91,6 | 45,8 / 345,9 / 724,6 | 40,0 / 67,3 / 320,0 | 2 498 | 2,13 | 52,8 | 104,4 / 23,8 | 300 ans |
| Ouest | 50 | absent | -91,6 | 45,8 / 345,9 / 724,6 | 40,0 / 65,9 / 320,0 | 2 504 | 2,13 | 52,8 | 104,4 / 23,8 | 300 ans |
| Ouest | 50 | k = 1 | -91,5 | 45,8 / 345,9 / 725,9 | 40,0 / 72,0 / 320,0 | 2 477 | 2,11 | 53,1 | 104,4 / 23,8 | 300 ans |
| Ouest | 100 | central | -82,9 | 45,8 / 345,9 / 1 974,8 | 39,0 / 46,7 / 320,0 | 3 929 | 1,23 | 63,8 | 95,2 / 23,8 | 300 ans |
| Ouest | 100 | absent | -82,9 | 45,8 / 345,9 / 1 974,8 | 39,0 / 48,4 / 320,0 | 3 923 | 1,23 | 63,8 | 95,2 / 23,8 | 300 ans |
| Ouest | 100 | k = 1 | -82,9 | 45,8 / 345,9 / 1 974,8 | 39,0 / 50,1 / 320,0 | 3 918 | 1,22 | 63,9 | 95,2 / 23,8 | 300 ans |
| Est | 10 | central | -118,6 | 20,6 / 45,8 / 161,2 | 42,9 / 58,6 / 320,0 | 983 | 3,77 | 22,6 | 109,4 / 23,8 | 300 ans |
| Est | 10 | absent | -118,6 | 20,6 / 45,8 / 161,2 | 42,9 / 59,6 / 320,0 | 983 | 3,76 | 22,6 | 109,4 / 23,8 | 300 ans |
| Est | 10 | k = 1 | -118,6 | 20,6 / 45,8 / 161,4 | 42,9 / 62,8 / 320,0 | 981 | 3,75 | 22,7 | 109,4 / 23,8 | 300 ans |
| Est | 25 | central | -95,8 | 20,6 / 45,8 / 530,1 | 39,8 / 42,2 / 320,0 | 490 | 0,57 | 79,2 | 105,5 / 23,8 | 300 ans |
| Est | 25 | absent | -95,8 | 20,6 / 45,8 / 530,1 | 39,8 / 44,5 / 320,0 | 489 | 0,57 | 79,3 | 105,5 / 23,8 | 300 ans |
| Est | 25 | k = 1 | -95,8 | 20,6 / 45,8 / 530,1 | 39,8 / 45,2 / 320,0 | 489 | 0,57 | 79,3 | 105,5 / 23,8 | 300 ans |
| Est | 50 | central | -85,3 | 20,6 / 45,8 / 1 168,6 | 38,9 / 38,5 / 320,0 | 525 | 0,28 | 91,2 | 103,6 / 23,8 | 300 ans |
| Est | 50 | absent | -85,3 | 20,6 / 45,8 / 1 168,8 | 38,9 / 41,0 / 320,0 | 525 | 0,28 | 91,2 | 103,6 / 23,8 | 300 ans |
| Est | 50 | k = 1 | -85,3 | 20,6 / 45,8 / 1 168,8 | 38,9 / 41,3 / 320,0 | 525 | 0,28 | 91,2 | 103,6 / 23,8 | 300 ans |
| Est | 100 | central | -82,0 | 20,6 / 45,8 / 2 423,1 | 38,4 / 36,9 / 320,0 | 3 011 | 0,77 | 72,6 | 95,2 / 23,8 | 300 ans |
| Est | 100 | absent | -82,0 | 20,6 / 45,8 / 2 423,1 | 38,4 / 39,5 / 320,0 | 3 011 | 0,77 | 72,6 | 95,2 / 23,8 | 300 ans |
| Est | 100 | k = 1 | -82,0 | 20,6 / 45,8 / 2 423,1 | 38,4 / 39,6 / 320,0 | 3 011 | 0,77 | 72,6 | 95,2 / 23,8 | 300 ans |
| Moghra | 10 | central | — | 138,7 / 177,1 / — | — | — | — | — | — / — | débit C2 ≤ 0 à 0,0 ans |
| Moghra | 10 | absent | — | 138,7 / 177,1 / — | — | — | — | — | — / — | débit C2 ≤ 0 à 0,0 ans |
| Moghra | 10 | k = 1 | — | 138,7 / 177,1 / — | — | — | — | — | — / — | débit C2 ≤ 0 à 0,0 ans |
| Moghra | 25 | central | -112,8 | 138,7 / 177,1 / 213,1 | 54,5 / 122,6 / 320,0 | 2 358 | 6,83 | 19,9 | 107,8 / 13,2 | 300 ans |
| Moghra | 25 | absent | -113,0 | 138,7 / 177,1 / 210,8 | 54,5 / 113,7 / 320,0 | 2 377 | 6,96 | 19,7 | 107,8 / 13,2 | 300 ans |
| Moghra | 25 | k = 1 | -112,8 | 138,7 / 177,1 / 214,9 | 54,5 / 130,0 / 320,0 | 2 353 | 6,76 | 20,1 | 107,8 / 13,2 | 300 ans |
| Moghra | 50 | central | -89,6 | 138,7 / 177,1 / 825,1 | 44,9 / 56,4 / 320,0 | 1 974 | 1,48 | 63,4 | 104,3 / 13,2 | 300 ans |
| Moghra | 50 | absent | -89,6 | 138,7 / 177,1 / 825,6 | 44,9 / 58,1 / 320,0 | 1 973 | 1,48 | 63,5 | 104,3 / 13,2 | 300 ans |
| Moghra | 50 | k = 1 | -89,6 | 138,7 / 177,1 / 826,2 | 44,9 / 60,4 / 320,0 | 1 971 | 1,47 | 63,6 | 104,3 / 13,2 | 300 ans |
| Moghra | 100 | central | — | 138,7 / 177,1 / — | — | — | — | — | — / — | C3 déborde à 10,5 ans |
| Moghra | 100 | absent | — | 138,7 / 177,1 / — | — | — | — | — | — / — | C3 déborde à 10,5 ans |
| Moghra | 100 | k = 1 | — | 138,7 / 177,1 / — | — | — | — | — | — / — | C3 déborde à 10,5 ans |

¹ Épaisseur équivalente du dépôt cumulé pendant les 100 premières années, réparti uniformément sur la surface terminale finale. Les taux peuvent évoluer après saturation.

### Niveau retenu et équilibre sur fond fixe

| Site | Q | z₁ / z₂ / z₃ équil. (m) | Surface équil. (km²) | Surface à 100 ans (km²) | Équil. atteint à 300 ans² |
|---|---|---|---|---|---|
| Ouest | 10 | -43,6 / -82,4 / — | — | — | — |
| Ouest | 25 | -43,6 / -82,4 / -118,2 | 555,9 | 555,9 | écart > 0,01 % |
| Ouest | 50 | -43,6 / -82,4 / -91,4 | 1 119,3 | 1 116,2 | oui |
| Ouest | 100 | -43,6 / -82,4 / -82,8 | 2 370,5 | 2 366,5 | oui |
| Est | 10 | -10,2 / -43,6 / -118,7 | 227,2 | 227,5 | oui |
| Est | 25 | -10,2 / -43,6 / -95,4 | 604,5 | 596,4 | oui |
| Est | 50 | -10,2 / -43,6 / -85,3 | 1 235,0 | 1 235,0 | oui |
| Est | 100 | -10,2 / -43,6 / -81,9 | 2 496,4 | 2 489,4 | écart > 0,01 % |
| Moghra | 10 | -11,7 / -85,3 / — | — | — | — |
| Moghra | 25 | -11,7 / -85,3 / -112,8 | 528,9 | 528,9 | oui |
| Moghra | 50 | -11,7 / -85,3 / -89,6 | 1 141,1 | 1 140,9 | oui |
| Moghra | 100 | -11,7 / -85,3 / — | — | — | — |

² Critère relatif de 0,01 % sur les trois salinités et la surface terminale par comparaison à la solution stationnaire. Une solution hors de la capacité terminale n’est pas cartographiée. La quantité d’halite continue d’augmenter à l’équilibre hydraulique.

### Enrichissement requis par le piège

| Site | Q | k critique sans piège | s₂ central − s₂ sans piège (g/L)³ |
|---|---|---|---|
| Ouest | 10 | — | — |
| Ouest | 25 | 3,907 | 39,06 |
| Ouest | 50 | 1,647 | 1,37 |
| Ouest | 100 | 1,242 | -1,74 |
| Est | 10 | 1,389 | -0,92 |
| Est | 25 | 1,118 | -2,34 |
| Est | 50 | 1,055 | -2,50 |
| Est | 100 | 1,026 | -2,56 |
| Moghra | 10 | — | — |
| Moghra | 25 | 2,086 | 8,92 |
| Moghra | 50 | 1,294 | -1,66 |
| Moghra | 100 | 1,118 | -2,42 |

³ Valeurs stationnaires des deux cellules amont quand elles sont alimentées. Le signe change lorsque la saumure soutirée dépasse la salinité de C2 sans piège. Dans les cas calculables, le plafonnement du piège à 320 g/L reste inactif. Pour Ouest à 50 m³/s, 1,5 est inférieur au seuil de 1,647. Le piège augmente s₂ de 1,37 g/L. Le troisième réglage conserve le débit du piège et fixe k à 1.

### Sensibilité au déplacement de l’eau par l’halite

| Site | Q | Surface à 100 ans (km²) | Halite à 100 ans (Mt) | Fin | Année |
|---|---|---|---|---|---|
| Ouest | 10 | — | — | débit C2 ≤ 0 | 0,0 |
| Ouest | 25 | — | — | C3 asséchée | 90,2 |
| Ouest | 50 | 1 144,3 | 2 822 | 300 ans | 300,0 |
| Ouest | 100 | — | — | C3 déborde | 91,5 |
| Est | 10 | 234,6 | 1 157 | C3 asséchée | 159,4 |
| Est | 25 | 605,0 | 531 | 300 ans | 300,0 |
| Est | 50 | 1 271,6 | 628 | 300 ans | 300,0 |
| Est | 100 | 2 544,4 | 3 367 | 300 ans | 300,0 |
| Moghra | 10 | — | — | débit C2 ≤ 0 | 0,0 |
| Moghra | 25 | 545,3 | 2 721 | C3 asséchée | 150,7 |
| Moghra | 50 | 1 177,6 | 2 328 | 300 ans | 300,0 |
| Moghra | 100 | — | — | C3 déborde | 10,5 |

Le volume occupé additionne eau et dépôt poreux. L’évaporation dépend de la surface occupée. À faible débit, le modèle peut épuiser l’eau libre tandis que le dépôt remplit la cuvette. L’arrêt numérique à 10⁻⁸ km³ marque cette limite de validité. Les 72 simulations ont contrôlé les bilans à chaque pas accepté. Les plus grands résidus relatifs sont 5.85e-12 pour l’eau et 6.18e-12 pour le sel.

### Implantations et traversées côte–entrée

| Site | C1 → C2 → C3 (nœuds) | Côte–entrée (km) | Point haut (m) | Chute mer–C1 (m) | Chute / longueur (m/km) |
|---|---|---|---|---|---|
| Ouest | 261 → 96 → 92 | 79,9 | 222,2 | 43,6 | 0,546 |
| Est | 335 → 261 → 259 | 66,0 | 150,9 | 10,2 | 0,155 |
| Moghra | 324 → 63 → 65 | 65,5 | 155,1 | 11,7 | 0,178 |

Le chemin raster quitte chaque cellule intermédiaire à la cote de son déversoir. Du seuil C1 à la première rive C2, il parcourt respectivement 310 km (Ouest), 56 km (Est) et 384 km (Moghra). Ces longueurs suivent les quatre directions de la grille et incluent les détours sur les replats. Elles mesurent le chemin hydraulique testé. La longueur d’un ouvrage reste à étudier. La couche `passages_intercellules` permet de vérifier ces parcours.

Ouest associe les deux zones de salinité visées à 50 m³/s, au prix du trajet testé le plus long et du point haut le plus élevé. La rive la plus proche est à 104,4 km de Siwa, 26,8 km de Qara, 28,3 km du repère de Moghra et 23,8 km d’un puits pétrolier OSM. Une conduite cartographiée, tous fluides confondus, est à environ 24 m de la rive calculée, en dessous de la résolution de la grille des cellules. L’oléoduc explicitement étiqueté le plus proche est à 52,1 km.

Est offre un trajet plus court et supporte 10 m³/s. À 50 m³/s, C2 y atteint seulement 38,5 g/L. Moghra a le trajet le plus court mais le plan d’eau de C1 contient le repère de l’oasis et au moins un des puits de la nappe publiés. L’inventaire OSM du 2026-11-27 compte 107 puits pétroliers, 2 184 objets de conduite, dont 28 explicitement étiquetés pétrole, et 530 objets industriels. La couverture est partielle. Les intersections et distances cellule par cellule sont dans [distances.csv](out/distances.csv).

## 4. Confrontation avec A0, DA et Computer

- **A0.** Le test prismatique à 100 ans reproduit 48,7 / 74,3 / 320,0 g/L, 642,2 km² en C3 et 1 855,6 Mt. Sur le relief Ouest à 100 ans, la surface totale gagne 24 km² et le dépôt gagne 642 Mt. L’ordre de grandeur de la surface résiste mieux au changement de géométrie que la production d’halite.
- **DA.** Son état publié à 50 m³/s et 628 km², repris dans le script A0 fourni, laisse 0,581 km³/an, soit 18,42 m³/s, sans exutoire. Ouest obtient 1 119 km² et un bilan fermé. La cellule intermédiaire atteint 67,3 g/L contre 61,2 g/L dans l’état DA.
- **Computer.** La référence A0 recalcule 1 433 km² à 100 m³/s avec 2,2 m/an, ou 1 802 km² avec 1,75 m/an constants. Avec l’évaporation dépendante de la salinité et les cuvettes Ouest, le résultat hydraulique est de 2 371 km². Le déplacement par l’halite fait déborder ce montage avant 100 ans. Ces comparaisons portent uniquement sur les hypothèses hydriques.

## 5. Limites et hypothèses

Le choix des implantations est conditionnel au relief et aux paramètres du brief. Le chemin de connexion de quatre en quatre voisins identifie un passage topographique. Assurer les transferts prescrits et le contournement C1 → C3 demanderait des ouvrages. Les pertes de charge, les échanges avec la nappe et le débit maximal admissible aux seuils restent inconnus. Le modèle numérique de surface inclut dunes et sebkhas. La référence EGM2008 approche le niveau marin local. Le stock initial de C3 vaut 3,56 km³ à 38 g/L dans chaque implantation.

Les cuvettes emboîtées incluses dans C3 peuvent remplir un bras latéral pendant que le niveau du bassin principal reste au seuil. Le modèle approxime ces phases par tranches de 5 cm et une salinité homogène. Lors d’une baisse de niveau, il reprend la même relation de stockage. Il ne représente ni l’hystérésis d’un marais isolé, ni la redistribution spatiale du sel précipité. La précision des seuils secondaires et les conduites proches des rives justifient une lecture à l’échelle du MNT. Le rectangle hydrogéologique situe le secteur étudié et quatre puits mesurés. La limite réelle de l’aquifère et les concessions EGPC restent à documenter.

**Lien avec T36.** Aucune notion propre à T36 n’a été utilisée. Les contrôles de conservation, la non-régression et la comparaison entre un seuil calculé et un effet observé proviennent du brief Qattara et du script A0.
