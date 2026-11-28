# Qattara · Filière sel et transfert de la cascade

## Verdict en trois lignes

À Qattara, le concentré du marais ajoute 33,15 km² à C3 à 100 ans. Le retour du sel à la mer demande 13,81 MW avec une conduite de 3 m et un tunnel côtier sur le tracé étudié.  
À 15 m de haut, les 25,50 km² de terrasses retenus accueillent 8,3 années de production en régime établi. Leur plafond photovoltaïque brut atteint 1,02 GWc.  
La cascade à trois salinités se transfère à Melrhir à 25 m³/s et intersecte deux sites Ramsar. À Tah, aucun triplet naturel admissible n’apparaît aux deux résolutions testées.

## T5 — Où envoyer le concentré du marais de 10 km² ?

Ouest reçoit 50 m³/s d’eau de mer. Le marais C0 occupe le nœud 303. L’osmose inverse prélève en plus 2,4663 m³/s d’eau à 38 g/L. À 45 % de récupération, elle produit 1,1098 m³/s de perméat à 0,5 g/L et 1,3565 m³/s de concentré à 68,6818 g/L. Le marais démarre à 1 g/L, comme le témoin Ouest de T2. Les colonnes donnent l’état à 100 ans sur fond fixe. Les parenthèses indiquent l’écart avec le témoin.

| Destination du concentré | s₁ (g/L) | s₂ (g/L) | A₃ (km²) | A₀ + A₁ + A₂ + A₃ (km²) | Halite cumulée (Mt) |
|---|---:|---:|---:|---:|---:|
| Extérieur, témoin | 39,579 | 66,014 | 737,25 | 1 138,90 | 2 399,30 |
| C2 | 39,579 (0) | 66,152 (+0,138) | 770,40 (+33,15) | 1 172,05 (+33,15) | 2 447,16 (+47,86) |
| C3 | 39,579 (0) | 66,014 (0) | 770,40 (+33,15) | 1 172,05 (+33,15) | 2 447,78 (+48,48) |

C3 atteint 320 g/L dans les trois cas. Envoyer le rejet en C2 y retient un peu plus de sel dissous. La différence de halite entre les deux destinations atteint 0,61 Mt au bout du siècle. Les résidus relatifs maximaux des trois bilans restent sous 6,60 × 10⁻¹³ pour l’eau et 1,24 × 10⁻¹² pour le sel. Le modèle reproduit aussi le cas Ouest initial à 50 m³/s sans marais, avec 724,58 km² en C3 à 100 ans et 727,64 km² à l’équilibre. [Résultats et écarts T5–T7](out/salt_pathways.json)

## T6 — Quel débit de saumure peut revenir à la mer ?

L’apport de 1 900 kg de sel par seconde correspond à **5,9375 m³/s** de saumure à 320 g/L. Depuis la rive d’équilibre de C3 à −91,45 m, le profil remonte le chemin C3–C2–C1 sur 381,79 km, rejoint l’axe côtier en 1,81 km et le suit sur 79,87 km. **Longueur totale géodésique de 463,47 km.** Le profil côtier culmine à +222,24 m. Le passage en tunnel donne une hauteur statique de 91,45 m jusqu’à la mer. Le passage par la crête porte la hauteur statique à 313,69 m.

| Diamètre (m) | Vitesse (m/s) | Pertes réparties (m) | Tunnel, hauteur de pompe (m) | Tunnel, puissance (MW et % de 39,1 MW) | Surface, hauteur de pompe (m) | Surface, puissance (MW et % de 39,1 MW) |
|---:|---:|---:|---:|---:|---:|---:|
| 2,0 | 1,89 | 506,26 | 597,71 | 52,22 · 134 % | 753,68 | 65,85 · 168 % |
| 2,5 | 1,21 | 165,89 | 257,34 | 22,48 · 58 % | 457,86 | 40,00 · 102 % |
| 3,0 | 0,84 | 66,67 | 158,12 | 13,81 · 35 % | 371,63 | 32,47 · 83 % |

Les calculs utilisent Darcy–Weisbach, f = 0,012, ρ = 1 200 kg/m³ et η = 0,80. La hauteur de pompe est le maximum, sur le tracé, de la dénivelée depuis C3 augmentée des pertes cumulées jusqu’au point considéré. Ce calcul suppose une conduite pleine en régime permanent avec pression relative au moins nulle. Pour une hypothèse majorante additionnant la hauteur de crête à toutes les pertes, les puissances de surface passent à 71,64, 41,90 et 33,23 MW. Les 39,1 MW sont le plafond hydraulique conventionnel de l’étude. La somme des puissances disponibles sur les débits effectivement turbinés en T3 est de 36,61 MW.

L’ordre de grandeur de 11 à 16 MW envisagé au §7.1 du manuscrit correspond ici au diamètre de 3 m avec tunnel. Le profil mesure près du double des 240 km supposés dans le texte. Côté mer, le recouvrement du tunnel atteint 255 m. Un profil monotone sur toute la longueur sortirait localement du terrain de 17,6 m. Les profils suivent le chemin de transfert discret existant. Le calcul ignore les pertes singulières, les transitoires, les corrections de longueur verticale, la géotechnique et l’énergie du mélange. [Profil géoréférencé](out/salt_return_profile.csv) · [Manuscrit de référence, §7.1](https://drive.google.com/open?id=1msg6IXItexGwnO9oZ-KOqj-_Z-Jn7fbd)

**Dilution avant diffuseur.** Avec de l’eau de mer à 38 g/L et des volumes additifs, le mélange à 50 g/L exige 133,59 m³/s d’eau de mer, soit 139,53 m³/s au rejet. À 70 g/L, il exige 46,39 m³/s, soit 52,32 m³/s au rejet. Ces débits résultent de la conservation du sel. L’évaluation énergétique porte sur le transport de saumure saturée. Un soutirage direct d’eau de C3 modifierait le bilan du lac, tandis qu’une redissolution de la halite récoltée exigerait un apport d’eau dédié. Le bilan hydraulique de T5 et les équilibres de T8 excluent cette boucle.

## T7 — Quelle surface de terrasses est disponible ?

Dans le cas Ouest de base, le flux à exporter en régime établi vaut 59,9184 Mt/an. Sur les cent premières années à compter de la mise en eau, le modèle à fond fixe précipite 2 497,85 Mt. Les deux horizons donnent des besoins très différents. La conversion suppose la récolte complète du sel précipité, une densité apparente de 1,3 t/m³ et un empilement de hauteur uniforme.

| Hauteur (m) | Emprise annuelle établie (km²) | Premier siècle depuis la mise en eau (km²) | 100 ans au régime établi (km²) | PV ajouté par année établie (GWc) | Années de production établie stockables dans 25,50 km² |
|---:|---:|---:|---:|---:|---:|
| 10 | 4,61 | 192,14 | 460,91 | 0,184 | 5,53 |
| 15 | 3,07 | 128,10 | 307,27 | 0,123 | 8,30 |
| 20 | 2,30 | 96,07 | 230,46 | 0,092 | 11,06 |

**Zones proposées.** La bande de 5 km autour de la rive d’équilibre de C3 couvre 1 418,00 km². Le filtre exclut les cellules et toute la composante de Qattara connectée à 0 m, qui englobe les cuvettes de l’arbre. Il impose une pente locale inférieure à 2 % sur la grille 3″ et une distance de plus de 10 km aux quatre puits documentés de la nappe et aux 170 puits recensés dans l’extrait régional OSM. Aucun tampon de puits ne recoupe cette bande. Après exclusion de la cuvette principale il reste 41,26 km², puis 29,81 km² après le filtre de pente. Un contrôle supplémentaire des creux perchés retire 4,31 km². Il conserve chaque pixel relié à C3 par un chemin à quatre voisins dont tous les points sont à une cote inférieure ou égale à celle du pixel. La recherche s’étend de 160 pixels au-delà du rectangle étudié. Le critère est conservateur si un secteur possède un autre exutoire. **Il reste 25,50 km² en 107 polygones.** Les deux plus grands se trouvent sur le flanc ouest, avec des points intérieurs à 29,2839° N, 26,5665° E (17,15 km²) et 29,3626° N, 26,5867° E (3,73 km²). Le troisième couvre 2,04 km² près de 29,3338° N, 26,5859° E. [Carte](out/figs/salt_terraces.png) · [Polygones et exclusions](out/salt_terraces.gpkg) · [© OpenStreetMap, ODbL](https://www.openstreetmap.org/copyright)

**Photovoltaïque.** À 40 MWc/km², les parcelles totalisent au plus **1,020 GWc** si toute leur surface est équipée. Le courant B à 15,6 m³/s requiert environ 0,7 GWc, soit 17,50 km² répartis sur au moins deux parcelles. À 15 m de hauteur cela représente 5,70 années de production de sel au régime établi. Les marais C0 de 10, 20 et 50 km² demandent respectivement 0,048, 0,096 et 0,240 GWc, soit 1,20, 2,40 et 5,99 km² équipés. La comparaison porte sur la puissance crête installée. Talus, accès, tassement, dissolution et ruissellement peuvent réduire l’emprise utilisable. Le microrelief sous la résolution du MNT, les ouvrages absents d’OSM et l’emprise souterraine de la nappe restent à vérifier sur le terrain.

## T8 — La méthode fonctionne-t-elle ailleurs, et à quel débit ?

Le tableau présente les trois implantations de Melrhir retenues pour la simulation à 300 ans et les trois essais à Tah. Pour chaque triplet, les valeurs se lisent dans l’ordre **C1 / C2 / C3**. Les débits encadrants sont les bornes hydrauliques ouvertes du modèle à fond fixe. Le zonage recherché impose 40–50 g/L en C1, 60–120 g/L en C2 et 320 g/L en C3.

| Site et nœuds C1/C2/C3 | Intervalle hydraulique (m³/s) | Débit testé (m³/s) | Aires d’équilibre (km²) | Salinités d’équilibre (g/L) | Zonage |
|---|---:|---:|---|---|---|
| Tah | Aucune cascade admissible | 10, 25, 50 | — | — | Impossible avec les seuils naturels retenus |
| Melrhir 57/40/29 | 11,896 à 136,471 | 10 | — | — | Échec au démarrage, débit sortant de C2 non positif |
| **Melrhir 57/40/29** | **11,896 à 136,471** | **25** | **48,2 / 146,3 / 364,7** | **42,52 / 66,16 / 320** | **Oui** |
| Melrhir 57/40/29 | 11,896 à 136,471 | 50 | 48,2 / 146,3 / 991,1 | 40,14 / 46,36 / 320 | C2 trop diluée |
| Melrhir 68/66/63 | 1,821 à 181,568 | 10 | 5,2 / 24,3 / 211,2 | 39,13 / 43,25 / 320 | Non |
| Melrhir 68/66/63 | 1,821 à 181,568 | 25 | 5,2 / 24,3 / 589,4 | 38,44 / 38,19 / 320 | Non |
| Melrhir 68/66/63 | 1,821 à 181,568 | 50 | 5,2 / 24,3 / 1 220,1 | 38,22 / 36,75 / 320 | Non |
| Melrhir 74/44/42 | 0,829 à 141,247 | 10 | 6,1 / 7,8 / 232,9 | 39,33 / 38,61 / 320 | Non |
| Melrhir 74/44/42 | 0,829 à 141,247 | 25 | 6,1 / 7,8 / 611,3 | 38,52 / 36,62 / 320 | Non |
| Melrhir 74/44/42 | 0,829 à 141,247 | 50 | 6,1 / 7,8 / 1 242,0 | 38,26 / 36,01 / 320 | Non |

**Tah.** La topographie présente une dépression proche de l’Atlantique. Le minimum attendu vers −55 m se compare à −63,39 m sur GLO-30 natif et −59,03 m après agrégation à 3″. La médiane des 11 × 11 pixels autour du minimum natif est −49,99 m. Le minimum du second MNT, Skadi, atteint −88,67 m ailleurs. La divergence des extrêmes empêche d’attribuer une profondeur maximale précise. Les courbes de remplissage concordent davantage. À −20 m, GLO-30 donne 335,92 km² et 10,70 km³, contre 337,71 km² et 11,19 km³ sur Skadi. À 0 m, ces valeurs passent à 364,30 km² et 17,72 km³, contre 369,39 km² et 18,28 km³. Il s’agit du stockage accessible depuis le fond par connexion à quatre voisins. [Courbe native](out/transfer_Tah_hypsometry.csv) · [Guide géologique du Maroc](https://cartesgeoscientifiques.mem.gov.ma/catalogue/pages/les_nouveaux_guides_geologiques/livres/vol6/files/basic-html/page42.html)

L’arbre de Tah comprend sept nœuds significatifs à 3″ et neuf à 1″. Aucune recherche ne trouve trois emprises disjointes offrant le transfert descendant de C1 par C2 puis l’accès à une terminale contenant le minimum. Les débits admissibles de cette cascade sont donc indéfinis. Le segment de référence Atlantique–bord de la dépression mesure 11,20 km et culmine à +29,19 m. Le passage topographique le plus bas depuis la mer dans l’emprise demeure à +24,42 m. Le lieu habité de Tah est à 2,70 km du contour à 0 m, le parc national de Khnifiss à 6,80 km et la limite Ramsar 209 à 20,53 km. [Carte de Tah](out/figs/transfer_Tah.png) · [Cuvettes et tracé](out/transfer_Tah.gpkg) · [Ramsar 209](https://rsis.ramsar.org/ris/209)

**Melrhir.** Le minimum attendu vers −40 m est proche du minimum agrégé de −41,30 m. L’extrême natif vaut −77,21 m sur un fond dont la médiane locale est −29,30 m. Skadi donne −53,11 m. À −40 m, GLO-30 ne connecte que 0,006 km². À −20 m on atteint 3 765,49 km² et 24,35 km³, contre 3 770,47 km² et 29,38 km³ sur Skadi. À 0 m, la composante englobe **Melrhir et Merouane**, soit 7 467,46 km² et 140,41 km³ sur GLO-30, contre 7 608,98 km² et 148,60 km³. La différence de volume à −20 m avoisine 21 %. La délimitation Ramsar et les surfaces saisonnières observées répondent à d’autres définitions. [Courbe native](out/transfer_Melrhir_hypsometry.csv) · [Fiche Melrhir](https://rsis.ramsar.org/ris/1296) · [Fiche Merouane](https://rsis.ramsar.org/ris/1054)

L’arbre à 3″ compte 75 nœuds. Sur 267 combinaisons géométriques, 65 ont un chemin de transfert passant effectivement par C2. Quinze acceptent le stock initial de 3,56 km³ en C3 et possèdent un intervalle hydraulique. Onze présentent une fenêtre de zonage. Leur union analytique se répartit entre **1,39–1,99**, **2,25–9,09** et **13,13–28,50 m³/s** selon l’implantation. Parmi les débits demandés, seul 25 satisfait le zonage, pour les triplets 57/40/29 et 59/40/29. Pour 57/40/29 seul, la fenêtre est **15,76–28,50 m³/s**. À 1″, les seuils C1 et C2 de ce triplet passent de −17,62 et −21,75 m à −17,66 et −21,74 m. En réévaluant leurs emprises aux seuils natifs, la fenêtre devient 15,761–28,504 m³/s. La sensibilité est plus forte pour le triplet 68/66/63, dont l’emprise de C2 passe de 24,3 à 18,2 km². [Toutes les implantations admissibles aux trois débits](out/transfer_cascades_summary.csv) · [Arbres, bilans, contrôles natifs et distances](out/transfer_sites.json)

Le corridor du golfe de Gabès vers 57/40/29 mesure **326,90 km**, via Fejej (+25,97 m), Djerid (+15,46 m) et Gharsa (−21,64 m) aux points échantillonnés. Son point haut atteint **+88,91 m** au km 190,84. Les deux autres tracés mesurent 342,41 km pour 68/66/63 et 302,07 km pour 74/44/42, avec la même crête sur le tronçon commun. Le passage le plus bas reliant la mer à la dépression sur l’ensemble du rectangle culmine à +45,79 m. Un apport gravitaire demanderait donc un ouvrage de traversée. À 25 m³/s, l’emprise du triplet 57/40/29 couvre 559,10 km², passe à 1,67 km du point habité d’Ourir et recoupe les périmètres **Ramsar 1296 et 1054**. À 50 m³/s, le point habité le plus proche est En Nessirha, à 1,52 km. [Carte de Melrhir](out/figs/transfer_Melrhir.png) · [Cuvettes, cellules et adductions](out/transfer_Melrhir.gpkg) · [Profil du corridor](out/transfer_Melrhir_profiles.csv)

## Portée et reproduction

Les deux sites utilisent les paramètres communs de Qattara, dont l’évaporation de 1,75 à 1,25 m/an selon la salinité, l’eau entrante à 38 g/L, le contournement de 12 % et son facteur d’enrichissement de 1,5. Les huit simulations de Melrhir qui atteignent 300 ans confirment leur équilibre analytique sur fond fixe. La pérennité physique dépend notamment du stockage ou de l’export du sel. Pluies, apports d’oued, échanges avec les nappes, variations climatiques, sédimentation locale et autorisations de traversée ou d’intervention en zone protégée sortent de la simulation. La distance à une agglomération est mesurée jusqu’au point de l’inventaire GeoNames. Elle peut surestimer la distance aux premières habitations.

Les MNT utilisent leur référence verticale de distribution. Un biais altimétrique local peut déplacer fortement les contours de ces sebkhas très plates. La comparaison Skadi, les versions GLO-30 brute et lissée, les courbes 3″ et les contrôles de seuils natifs sont fournis. L’arbre conserve une branche quand elle dépasse 5 km² ou 0,05 km³ au seuil. Des digues artificielles ou des cuvettes plus petites modifieraient les possibilités. Les profils côtiers relient les repères par géodésiques et échantillonnent le relief à environ 100 m. Les seuils minimax sont calculés indépendamment sur tous les chemins à quatre voisins de l’emprise. [Copernicus DEM](https://doi.org/10.5270/ESA-c5d3d65) · [Terrain Tiles / Skadi](https://registry.opendata.aws/terrain-tiles/) · [GeoNames, CC BY](https://www.geonames.org/export/) · [Inventaire des aires protégées UNEP-WCMC](https://data-gis.unep-wcmc.org/server/rest/services/ProtectedSites/The_World_Database_of_Protected_Areas/FeatureServer/1)

Depuis la racine du dossier, avec l’environnement décrit dans le README, les commandes suivantes régénèrent les nouveaux résultats. Les sorties des études précédentes sont incluses. Un premier calcul sans cache télécharge les tuiles de relief et les limites protégées. Les tests peuvent se lancer sur les résultats distribués.

```bash
python -m src.salt_pathways
python -m src.transfer_sites
python -m pytest -q
```

**Lien avec T36.** Cette étude reprend les bilans de conservation et le test de connectivité du dossier Qattara. Aucun concept propre à T36 n’a été utilisé.
