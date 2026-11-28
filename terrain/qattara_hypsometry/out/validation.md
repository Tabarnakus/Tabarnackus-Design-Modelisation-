# Validation du relief

| Repère | Calcul | Référence | Écart à la borne proche¹ | Tolérance | Verdict |
|---|---|---|---|---|---|
| Minimum (m) | -135,78 | -134 à -133 | -1,78 m | ±3 m | Conforme |
| A(−60 m), km² | 12 332,79 | 11 600 à 12 000 | 2,77 % | ±10 % | Conforme |
| V(−60 m), km³ | 225,34 | 197 à 200 | 12,67 % | ±15 % | Conforme |
| V(0 m), km³ | 1 213,17 | 1 213 à 1 340 | 0,00 % | ±15 % | Conforme |

¹ L’écart vaut zéro à l’intérieur de l’intervalle. Par rapport aux centres des intervalles, les écarts sont respectivement -2,28 m, 4,52 %, 13,52 % et -4,96 %.

À −60 m, le MNT brut donne 12 329,47 km² et 225,374 km³. Le lissage fait varier ces valeurs de 3,32 km² et -0,030 km³. Le minimum natif de -135,783 m à 26,73333° E, 29,39278° N est conservé. Sans protection, le filtre aurait porté le minimum à -135,300 m et l’aurait déplacé d’environ 1,4 km. Le minimum de la grille à 3″ est de -135,059 m dans le même creux.

Le volume à −60 m est le repère le plus proche de sa limite. Les levés anciens et le MNT n’ont ni la même résolution ni la même réalisation du niveau marin. Un décalage de 1 m représente localement environ 12 km³. La sensibilité mesurée au lissage est trop faible pour expliquer à elle seule l’écart de 25,3 km³. La courbe provient de la composante intérieure et son contour à 0 m reste entièrement dans l’emprise.

Le rapport ONUDI indique 197 km³ à la cote du projet. Un autre dossier historique donne 12 100 km² et 209 km³ à −60 m, soit des écarts de +1,9 % et +7,8 % avec notre calcul. L’étude sur MNT ASTER publie −136 m et 1 340 km³ à 0 m. [ONUDI](https://downloads.unido.org/ot/47/92/4792069/10001-15000_11268.pdf) · [Archives de la Banque mondiale](https://thedocs.worldbank.org/en/doc/294661602745515815-0560011981/original/WorldBankGroupArchivesFolder1058556.pdf) · [Étude ASTER](https://doi.org/10.1080/10106049.2014.966159) · [Ball, 1933](https://www.jstor.org/stable/1785898)

## Connexions au bassin principal

| Repère ou fond testé | Première connexion à 1″ (m) | À 3″ (m) | Passage élargi (m) |
|---|---|---|---|
| Siwa | — | — | — |
| Siwa (fond local à 5 km) | — | — | — |
| Qara | -42,88 | -43,12 | -36,62 |
| Qara (fond local à 5 km) | -46,38 | -46,20 | -36,62 |
| Moghra | -11,75 | -11,67 | -11,23 |
| Moghra (fond local à 5 km) | -11,75 | -11,67 | -11,23 |
| El Alamein | — | — | — |
| El Alamein (fond local à 5 km) | — | — | — |
| Cuvette 63 | -85,31 | -85,30 | -84,18 |
| Cuvette 96 | -82,45 | -82,45 | -81,81 |
| Cuvette 261 | -43,62 | -43,58 | -43,37 |
| Cuvette 324 | -11,75 | -11,67 | -11,23 |
| Cuvette 335 | -10,34 | -10,21 | -9,86 |

Le seuil est l’infimum de la cote nécessaire pour relier deux points. L’immersion suit la convention stricte h < z. Un tiret indique une absence de liaison jusqu’à 0 m dans l’emprise. Le fond local est le point le plus bas dans un rayon d’environ 5 km du repère. Le test élargi applique le maximum 3 × 3 à la grille de 3″, ce qui supprime les passages d’une maille. La connexion de Moghra persiste. Celle du fond de Qara persiste aussi, avec une remontée du seuil de près de 10 m. Siwa reste séparée. Wadi El Natrun se situe à l’est de la limite de 30° E.

## Sensibilité de la géométrie des cellules à la résolution

| Site | Cellule | Seuil 1″ / 3″ (m) | Surface 1″ / 3″ (km²) | Volume 1″ / 3″ (km³) |
|---|---|---|---|---|
| Ouest | 1 | -43,62 / -43,58 | 44,98 / 45,76 | 0,049 / 0,050 |
| Ouest | 2 | -82,45 / -82,45 | 345,20 / 345,89 | 1,010 / 1,009 |
| Ouest | 3 | -82,45 / -82,45 | 2 018,79 / 2 020,70 | 26,481 / 26,457 |
| Est | 1 | -10,34 / -10,21 | 20,16 / 20,57 | 0,098 / 0,101 |
| Est | 2 | -43,62 / -43,58 | 44,98 / 45,76 | 0,049 / 0,050 |
| Est | 3 | -43,62 / -43,58 | 14 748,49 / 14 754,04 | 451,096 / 451,622 |
| Moghra | 1 | -11,75 / -11,67 | 138,14 / 138,70 | 1,855 / 1,865 |
| Moghra | 2 | -85,31 / -85,30 | 177,25 / 177,09 | 0,293 / 0,292 |
| Moghra | 3 | -85,31 / -85,30 | 1 089,52 / 1 091,88 | 17,456 / 17,438 |

Chaque mesure retient la composante du fond sélectionné strictement sous son seuil à la résolution considérée. Pour C3, il s’agit de la capacité entière juste avant la réunion avec C2.
