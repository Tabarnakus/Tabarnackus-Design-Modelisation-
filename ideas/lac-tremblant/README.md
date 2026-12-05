# Lac Tremblant : éperlan arc-en-ciel et touladi

Design et modélisation pour le rétablissement d'un réseau trophique d'eau froide au lac Tremblant (Laurentides, Québec).

**Statut : idée en développement (v0.1.0).** Le dossier et le modèle sont publiés pour être vérifiés et critiqués. Ce dossier vit dans le dépôt du projet Qattara ; il n'a pas encore de DOI propre.

## Le problème en bref

Le lac Tremblant est profond, froid et riche en oxygène : son habitat d'eau froide n'est pas en cause. Le problème est trophique et démographique :

- le touladi reste sous les seuils de biomasse du ministère malgré des décennies d'ensemencement ;
- l'éperlan arc-en-ciel, sa proie principale, ne semble plus se reproduire dans les ruisseaux surveillés ;
- les prédateurs du littoral (maskinongé, achigan à petite bouche) seraient en hausse.

## Ce que le modèle montre (analyse de seuils)

1. Sans ensemencement, le touladi ne se remplace pas : environ 14 % de l'abondance actuelle après 40 ans.
2. Deux leviers équivalents permettent le remplacement : multiplier la survie des jeunes touladis par environ 1,74, ou réduire la mortalité annuelle des adultes de 42 % à environ 37 %.
3. La mortalité des touladis adultes dépasse largement la mortalité naturelle, et la remise à l'eau ne peut pas expliquer cet écart à elle seule.
4. L'éperlan se remplace facilement si ses œufs éclosent ; l'incubation multiplie l'éclosion par 13 à 145.

Détails et limites : [`modele/RESULTATS.md`](modele/RESULTATS.md).

## Contenu

| Dossier | Contenu |
|---|---|
| [`dossier/DOSSIER.md`](dossier/DOSSIER.md) | État des connaissances, avec une grille de preuve (écrit, observation non publiée, hypothèse, modèle) |
| [`modele/`](modele/) | Structure du modèle, code, résultats et figures |
| [`donnees_A1/`](donnees_A1/) | Données et recherche documentaire : paramètres (L1), séries (L2), coûts (L3), calendrier réglementaire (L4), littérature (L5), demandes de données (L6), lacunes (L7), catalogue des sources |
| [`tests/`](tests/) | Tests de non-régression du modèle |

## Reproduire

```bash
pip install -r requirements.txt
cd modele
python a0_modele_seuils.py   # écrit a0_resultats.json et a0_figures_data.json
python a0_figures.py         # écrit les figures
cd .. && python -m pytest -q tests
```

Les résultats publiés (20 000 tirages, graine 20261203) sont reproduits à l'identique par les tests.

## Méthode et branches

Le travail suit la même méthode que le projet [Qattara](../../README.md) : modèle fermé et vérifiable, critères pass/fail numériques, aucune valeur inventée. Les valeurs introuvables sont déclarées comme lacunes.

Le travail est réparti en branches indépendantes, notées A0, A1, etc. A1 a mené la recherche documentaire ; A0 a construit et vérifié le modèle, et contre-vérifié des sources de A1. Séparer les branches permet de croiser les résultats sans qu'une branche influence l'autre. Ces branches incluent des systèmes d'intelligence artificielle générative, sous la direction et la responsabilité de l'auteur.

## Observations de terrain

Une partie du dossier repose sur des observations non publiées (suivi de frayères, pêcheurs et guides). Elles sont marquées **O**, rapportées sans identifier les personnes, et doivent être confirmées par des rapports écrits avant toute décision.

## Licences

- Code : [MIT](../../LICENSE).
- Textes, figures et données compilées : [CC BY 4.0](../../LICENSE-CC-BY-4.0.md). Les données tirées de sources publiques restent soumises aux conditions de leurs producteurs (voir `donnees_A1/sources.csv`).

## Auteur et citation

Richard Bélisle (Tabarnakus), chercheur indépendant, Québec.

Citation suggérée : Bélisle, R. (2026). *Lac Tremblant : éperlan arc-en-ciel et touladi — design et modélisation*, v0.1.0 (travail en cours). Dépôt Tabarnakus/Tabarnackus-Design-Modelisation-, dossier `ideas/lac-tremblant`.
