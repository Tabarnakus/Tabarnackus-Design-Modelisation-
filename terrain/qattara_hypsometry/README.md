# Hypsométrie de Qattara et bilans eau–sel d’un lac compartimenté

À 50 m³/s, l’implantation Ouest atteint **1 119 km² à l’équilibre hydraulique sur fond fixe**. Les 45,8 km² de la cellule marine, 345,9 km² de la cellule intermédiaire et 727,6 km² de la cellule terminale correspondent à trois emprises distinctes. Le déplacement de l’eau par le dépôt porte la surface totale à 1 144 km² à 100 ans. [Résultats et limites](LOG_resultats_FR.md) · [Validation du relief](out/validation.md)

Les calculs de remparts, de marais, de turbinage et de récolte sont détaillés dans le premier addendum. Le second couvre le retour de saumure, les terrasses et les essais de transfert à Tah et Melrhir. Chaque rapport renvoie aux cartes et aux tables correspondantes. [Extensions T1 à T4](LOG_extensions_FR.md) · [Filière sel et transférabilité T5 à T8](LOG_addendum2_FR.md)

## Reproduction

Le pipeline a été exécuté sous Linux avec Python 3.13.5, GDAL 3.10.3, un compilateur C++17 et curl. Prévoir environ 3 Gio pour les sources et les intermédiaires, 8 Gio de RAM et l’accès HTTPS aux tuiles AWS pour la première exécution. Les moyennes et coordonnées restent en double précision dans les calculs de surface. Les valeurs d’altitude du raster sont en simple précision.

Sur Debian 13, les outils système requis sont disponibles avec `apt install python3-dev python3-venv g++ gdal-bin libgdal-dev curl`. Depuis le dossier du projet, installer les dépendances une fois dans un environnement virtuel. La version native affichée par `gdal-config --version` doit correspondre à celle de GDAL dans les dépendances.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

Une commande régénère le relief, les courbes, les 72 simulations, le GeoPackage, les figures et le log.

```bash
python run_all.py
```

Exécuter `pytest -q` dans le même environnement pour vérifier les bilans, la référence prismatique A0, les arrêts sur seuil, la connectivité, les repères historiques et la matrice de scénarios. Le dossier `cache/` contient les tuiles et rasters intermédiaires régénérables. Les 15 empreintes SHA-256 dans `inputs/dem_sha256.txt` identifient la livraison de GLO-30 utilisée ici.

## Relief et hypsométrie

- **Emprise et datum.** Quinze tuiles Copernicus DEM GLO-30 couvrent les latitudes N28 à N30 et les longitudes E025 à E029. Le VRT conserve les centres des échantillons à une seconde d’arc et couvre l’emprise nominale 25–30° E, 28–31° N à un demi-pixel près. Dans ce jeu, les 15 tuiles ont une largeur de 3 600 échantillons. Coordonnées horizontales WGS84, altitudes orthométriques EGM2008. Le zéro du géoïde approche le niveau moyen local de la Méditerranée. [Données AWS](https://registry.opendata.aws/copernicus-dem/) · [Copernicus Data Space](https://doi.org/10.5270/ESA-c5d3d65)
- **Prétraitement.** Le programme recherche les trous, les valeurs non finies et les codes de terrain manquant. Les petits trous éventuels sont comblés par le plus proche voisin valide dans un rayon de 15 pixels. Aucune valeur n’a dû être comblée. Sur les zones sous zéro dont le relief local 3 × 3 ne dépasse pas 2 m, le filtre remplace la valeur centrale par la moyenne 3 × 3. Cette définition géométrique peut inclure des surfaces autres que des sebkhas. La valeur brute au pixel du minimum absolu est conservée. Le déplacement sans cette protection est quantifié dans [la validation](out/validation.md).
- **Surfaces.** Chaque rangée reçoit son aire exacte entre parallèles sur l’ellipsoïde WGS84, par intégration de l’élément de surface et multiplication par la largeur en longitude. Les surfaces sont en km². Les moments stockent la somme des altitudes pondérées par l’aire. V(z) = [z A(z) − moment(z)] / 1 000, en km³.
- **Composante connectée.** Un parcours priority-flood depuis le point le plus bas mémorise, pour chaque pixel, la plus petite cote qui permet de l’atteindre. Le maximum sur le meilleur chemin gouverne l’accès. La file de priorité traite les seuils et une file FIFO traite les pixels situés sous le seuil courant. Quatre voisins partagent un côté. Un pixel contribue dès que sa cote d’accès est strictement inférieure à z. Le premier enregistrement est le fond exact à surface et volume nuls, suivi de toutes les cotes entières jusqu’à 0 m. Le volume intègre la profondeur réelle des pixels nouvellement connectés. Une intégration naïve de la courbe des surfaces entre deux cotes omettrait du stockage lors de la fusion de deux cuvettes.
- **Repères de validation.** Les tolérances reprennent le brief. Le rapport indique les écarts à l’intervalle et à son centre, et les valeurs indépendantes publiées. [ONUDI](https://downloads.unido.org/ot/47/92/4792069/10001-15000_11268.pdf) · [Ball](https://www.jstor.org/stable/1785898) · [Archives de la Banque mondiale](https://thedocs.worldbank.org/en/doc/294661602745515815-0560011981/original/WorldBankGroupArchivesFolder1058556.pdf) · [Calcul sur MNT ASTER](https://doi.org/10.1080/10106049.2014.966159)

## Sous-bassins et choix des cellules

La courbe principale utilise le GLO-30 à 1″. Pour le découpage des cellules, des moyennes de blocs 3 × 3 donnent une grille de 3″, soit environ 80 × 92 m. Une inondation en ordre d’altitude croissant réunit les composantes qui se touchent. La structure d’ensembles disjoints enregistre le col de fusion. Un nœud est ouvert quand chacune des deux branches dépasse 5 km² de surface **ou** 0,05 km³ de stockage. Les petites cuvettes rejoignent la branche qui les absorbe. Les égalités de cote sont départagées dans l’ordre ligne–colonne. Sur un plateau, la position ponctuelle du col est représentative. La grille entière est classée, puis seule l’ascendance de Qattara à 0 m est exportée.

Les 325 nœuds décrivent des emprises emboîtées. Additionner un parent et ses enfants compterait deux fois la même surface. La racine représente la coupe à 0 m, sans exutoire identifié à cette cote. Les polygones retiennent la composante strictement sous le col. Les agrégats du balayage peuvent inclure le pixel du col, d’épaisseur d’eau nulle à cette cote. Le GeoPackage contient les polygones, les cols et la table enfant–parent. Les polygones de l’inventaire sont simplifiés avec une tolérance de 0,00065°.

Le point d’entrée de chaque proposition se situe à l’est ou au nord-est du point bas. Un second priority-flood conserve un prédécesseur par pixel jusqu’au minimum global. Pour les trois propositions, le chemin depuis le déversoir C1 traverse l’emprise mouillée C2, les seuils sont descendants et les cellules sont disjointes. C3 est la branche du minimum global juste avant sa réunion avec C2. Elle peut inclure plusieurs petites cuvettes déjà réunies. La couche `passages_intercellules` enregistre le chemin complet depuis le col C1 et vérifie la sortie de C2 à son propre seuil. Les identifiants, coordonnées des fonds, coordonnées des seuils et capacités sont dans [l’arbre de fusion](out/basin_tree.json).

Le chemin calculé minimise la plus haute cote à franchir. La cascade suppose un transfert contrôlé le long de ce corridor sans stockage intermédiaire, infiltration ou évaporation hors des trois cellules. Une liaison de fond C1 → C3 est prescrite par le modèle. La pérennité de ces liaisons et la capacité des ouvrages demandent des données hydrauliques supplémentaires. La sensibilité horizontale des neuf cellules est mesurée en recalculant séparément les surfaces et volumes à leur seuil natif de 1″. L’écart maximal de cote entre les grilles est de 0,13 m pour les seuils choisis. [Comparaison 1″ et 3″](out/cell_resolution_check.csv)

## Modèle eau–sel

Les équations du brief sont intégrées en km³, km², Mt, g/L et années de 365 jours. L’eau entrante est à 38 g/L. E(S) décroît linéairement de 1,75 à 1,25 m/an entre 38 et 320 g/L et reste constante en dehors de cet intervalle. C1 et C2 démarrent pleines à leur cote de seuil, à 38 g/L. C3 démarre également à 38 g/L, avec les 3,56 km³ d’eau de la condition initiale A0. Cette hypothèse de mise en eau influence les années de saturation et les dépôts du premier siècle.

Pour C3, le niveau provient d’une inversion du volume. Les pixels d’une même tranche d’accès de 5 cm remplissent d’abord les parties accessibles de la branche principale. Quand un col ouvre une dépression latérale plus basse, le plan principal reste à ce col pendant que l’eau occupe les nouveaux pixels par profondeur croissante. Le stockage et la surface s’interpolent entre états voisins. Les deux niveaux `level_m` et `side_m` des contours enregistrent ce cas. Le tableau régional natif de 1 m et cette relation continue de remplissage répondent à des questions distinctes. La même courbe sert au retrait de l’eau, ce qui approxime les poches isolées résiduelles.

Le piège central associe f_w = 0,12 et k = 1,5. Les témoins sont le contournement absent (f_w = 0, k = 1) et le contournement sans enrichissement (f_w = 0,12, k = 1). La salinité de surface est calculée après soustraction du flux de sel du piège. La précipitation terminale écrête le sel dissous à 320 g/L. Masse volumique des grains 2 160 kg/m³, porosité 0,25, soit 1 620 Mt/km³ de dépôt.

Le cas principal conserve le fond pour comparer les équilibres hydrauliques avec A0. Chaque scénario est aussi exécuté avec déplacement par les solides, en inversant V_eau + P_cumulé / 1 620. Le débit est inchangé. Euler explicite utilise au plus 0,01 an et borne la fraction renouvelée par pas à 0,095 dans chaque cellule. La date d’un débordement est calculée à l’intérieur du pas qui franchirait le seuil. Un flux sortant nul ou négatif, la saturation d’une cellule amont ou une eau libre terminale inférieure à 10⁻⁸ km³ terminent le calcul. Les états à 100 ans absents sont explicitement marqués. Les résidus eau et sel sont normalisés respectivement par Q t et M₀ + Q S_in t. Chaque pas accepté impose un résidu inférieur à 10⁻⁹.

Le calcul temporel se poursuit jusqu’à 300 ans ou jusqu’à l’arrêt physique. Sur fond fixe, le bilan stationnaire des deux cellules amont et l’évaporation terminale à saturation donnent aussi une aire d’équilibre indépendante du schéma temporel. Son inversion donne le niveau et le contour. La convergence à 300 ans est vérifiée à 0,01 % sur les trois salinités et A₃. Le modèle avec déplacement par l’halite fournit des états datés.

## Superpositions et lecture des livrables

- **Repères et nappe.** Siwa, Qara, Moghra et El Alamein sont des repères ponctuels approximatifs. Le secteur d’étude hydrogéologique de Moghra et les quatre puits mesurés reprennent les coordonnées publiées. Le rectangle indique la couverture de l’étude. Le contour souterrain de la nappe et les fuites restent inconnus. [Étude de terrain de Moustafa et al., p. 560](https://jes.journals.ekb.eg/article_406818_f92ce643885dae07ed125152a8294808.pdf) · [Contexte hydrogéologique régional](https://www.mdpi.com/2073-4441/16/11/1562)
- **OpenStreetMap.** L’extrait Égypte de Geofabrik du 27 novembre 2026 remplace les serveurs Overpass qui n’ont pas répondu à la requête. Les nœuds et chemins portant les tags demandés sont découpés à l’emprise. Les relations seules et les ouvrages non cartographiés peuvent manquer. Les objets industriels ont des usages variés. La catégorie `oil_pipeline` exige `substance=oil`. La catégorie `pipeline` comprend aussi l’eau, le gaz et le fluide inconnu. La couche des concessions EGPC est vide avec un champ TODO. La sélection OSM figée est incluse sous `inputs/osm.geojson.gz`. [Geofabrik Égypte](https://download.geofabrik.de/africa/egypt.html) · [© OpenStreetMap contributors, ODbL](https://www.openstreetmap.org/copyright)
- **Distances et profils.** Les distances de rive sont calculées en UTM 35N sur le contour avant simplification. L’intersection avec l’emprise mouillée est fournie séparément. Les contours exportés sont simplifiés à 0,0003°. Les profils suivent trois géodésiques entre un point du trait de côte OSM et le point bas de C1, avec un échantillon du MNT natif tous les 100 m environ. La chute disponible est la différence entre la mer à 0 m et le plan d’eau C1. Le point haut du terrain renseigne l’obstacle rencontré sur la traversée.
- **Fichiers.** `out/hypsometry_qattara.csv` contient z, A et V. Les trois tables compressées `out/storage_*.csv.gz` donnent la relation volume occupé–surface–niveau effectivement utilisée pour chaque terminale. Le GeoPackage s’ouvre dans QGIS. Sa couche `contours` distingue cellule, débit, piège et époque sur fond fixe, et `arbre` contient les liens de fusion. Les tables `distances.csv` et `route_profiles.csv` fournissent les valeurs détaillées. `scenarios_results.json` enregistre les états annuels et les événements des 72 simulations. `scenarios_summary.csv` rassemble les états à 100 ans, à la fin et, pour le fond fixe, à l’équilibre analytique. La colonne `available` distingue une valeur absente d’un zéro mesuré. La salinité et la surface stationnaires sont définies même quand la masse solide continue d’augmenter. Les courbes, cartes et profils prêts à partager sont dans `out/figs/`.

## Attribution

Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30. [Licence GLO-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf)

© OpenStreetMap contributors. Les données OSM extraites sont distribuées sous ODbL 1.0. [Licence et attribution](https://www.openstreetmap.org/copyright)
