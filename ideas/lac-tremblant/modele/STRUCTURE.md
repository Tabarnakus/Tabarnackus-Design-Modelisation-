# Modèle A0 : structure cible du modèle éperlan–touladi

Version du 1er décembre 2026, mise à jour le 5 décembre 2026. Ce document décrit le modèle complet visé. La version actuelle (`a0_modele_seuils.py`) en implémente le noyau sous forme d'analyse de seuils ; voir la section 8.

## 1. Objectif

Un modèle fermé, vérifiable et reproductible, qui répond à : (i) quel recrutement d'éperlans soutient le touladi aux seuils du MFFP ; (ii) quelle survie œuf-éclosion en ruisseau est nécessaire ; (iii) quelle translocation depuis Ouimet est acceptable ; (iv) quelles trajectoires du touladi à 10, 25 et 40 ans selon les scénarios.

Nature de l'incertitude : biologique (paramètres) et structurelle (hypothèses H1–H8 du dossier). Le modèle produit donc des **scénarios avec plages et analyse de sensibilité**, pas des prévisions uniques.

## 2. Modules

**M1 — Éperlan, stock-recrutement** (pas annuel, sous-pas saisonnier pour la fraie)
- États : cohortes d'âge, œufs, larves.
- Œufs pondus : somme sur les ruisseaux de (adultes remontant × fécondité), plus fraie lacustre sur hauts-fonds (terme optionnel).
- Survie œuf-éclosion par ruisseau : produit de facteurs (colmatage, débit, température, chimie, oxygène interstitiel), chacun remplaçable pour tester H1–H6.
- Survie larvaire dans le lac, modulée par la prédation littorale (M3).
- Mortalité adulte naturelle et par prédation.

**M2 — Touladi, structuré par âge**
- Classes d'âge, ensemencés et naturels suivis séparément.
- Maturité tardive (vers 9 ans pour les femelles), fécondité selon la taille, recrutement stock-recrue.
- Mortalité : naturelle, pêche (mortalité après remise à l'eau), prédation sur les reproducteurs.
- Croissance dépendante de la ration en proies (lien avec M1).
- Sorties comparables aux seuils du MFFP : BPUE (5,1 kg/filet), reproductrices (1,6 kg/filet), mortalité totale.

**M3 — Prédateurs du littoral**
- Maskinongé et achigan à petite bouche : abondance relative en entrée de scénario.
- Prédation sur larves d'éperlans et jeunes touladis (achigan), sur reproducteurs de touladi (maskinongé), sur éperlans à la montaison (hypothèse).
- Ouananiche : concurrente à régime flexible.

**M4 — Forçages** : climat, niveau du lac et prélèvements, ensemencements, pêche.

**M5 — Translocation Ouimet → Tremblant** : prélèvement plafonné à une fraction de la production d'œufs d'Ouimet, incubation, relâche à l'embouchure d'un ruisseau réaménagé, fidélité au site natal comme paramètre incertain.

## 3. Scénarios

| Code | Description |
|---|---|
| S0 | Statu quo |
| S1 | S0 + réaménagement des frayères |
| S2 | S1 + translocation pilote depuis Ouimet |
| S3 | S0 + encadrement de la pêche en fraie du touladi |
| S4 | Cumul de prédateurs (maskinongé et achigan en hausse), avec ou sans S2 |
| S5 | S2 + S3 |
| C1/C2 | Variantes climatiques (modérée / forte) |

## 4. Critères pass/fail

1. Éperlan : taux de croissance ≥ 1 sur 10 ans.
2. Touladi : BPUE ≥ 5,1 kg/filet.
3. Touladi : reproductrices ≥ 1,6 kg/filet.
4. Touladi : probabilité de passer sous un seuil de quasi-extinction en 40 ans sous une valeur à fixer.
5. Donneur : Ouimet reste viable avec prélèvement.

Un scénario passe seulement s'il passe sur une fraction convenue des tirages (par exemple ≥ 80 %).

## 5. Vérification

1. Non-régression sur les valeurs connues (mortalité d'environ 42 %, structure d'âge de 2019).
2. Bilan d'individus et de biomasse fermé à chaque pas de temps.
3. Analyse de sensibilité globale.
4. Comparaison des modèles alternatifs de survie œuf-éclosion (H1–H6).
5. Calibration sur Ouimet comme témoin.

## 6. Données minimales

Fécondité de l'éperlan selon la taille ; survie œuf-éclosion en nature ; maturité et longévité de l'éperlan ; mortalité du touladi par âge ; croissance et ration du touladi ; ensemencements ; effort de pêche ; niveaux et débits ; tendances des prédateurs. Tout paramètre manquant est exprimé en plage large et marqué « non contraint ».

## 7. Livrables

Code reproductible avec fichier de paramètres et provenance, résultats par scénario, figures avec bandes d'incertitude, tableau de sensibilité, tableau pass/fail, texte de méthodes.

## 8. État d'implémentation (5 décembre 2026)

| Élément | État |
|---|---|
| M2 touladi (structure par âge, remplacement, leviers) | Implémenté en analyse de seuils |
| M1 éperlan (remplacement, gain d'incubation, disparition sans recrutement) | Implémenté en analyse de seuils |
| M3, M4, M5 ; scénarios S1–S5, C1–C2 | À faire : données locales manquantes |
| Critères 2 et 3 (BPUE) | Non évaluables sans capturabilité aux filets |
