# Lot Codex : maquette « Plus » — zellige EN COULEURS DOUCES (choix de Hajar, 12/12 19 h 40)

Même copie de travail, même branche `codex/plus-icones-maquette-20261212`. Toujours AUCUN code.
Hajar a précisé : « Zellij avec des couleurs », puis a choisi la variante C « couleurs douces » de
`D:\SprintLauncher\scripts\briefs\v176-plus-zellige-couleurs-reference.png` (colonne de GAUCHE ; méthode :
`D:\SprintLauncher\scripts\briefs\v176-plus-zellige-couleurs-reference.py`, alpha 95).

REMPLACE le zellige d'une seule couleur de ton passage précédent par celui-ci, partout (mêmes exports que le brief `v176-codex-plus-zellige.md`) :
- étoiles à 8 branches de couleurs ALTERNÉES : bleu (38,110,160), vert (40,140,100), ocre (214,160,60), terre cuite (196,92,62), turquoise (70,160,170),
  contour et centre blanc cassé, petits losanges de couleur entre les étoiles ; posé sur la couleur pâle de la rubrique (abricot, lilas, turquoise) ;
  intensité DOUCE (comme la colonne C) ; voile clair ovale derrière l'arche de l'icône.
- Même motif, même départ sur chaque carte. Mode sombre : mêmes couleurs un peu moins claires, même discrétion.
- Tuiles répétables `plus_fond_zellige_<rubrique>.png` + SVG mises à jour ; planche : ligne « fond de carte » mise à jour.
- Vérifie à 390 et 360 de large que le mot et l'icône restent les premiers vus.
- Rendu : section « Zellige en couleurs douces (choix de Hajar) » ; 1re ligne « RENDU COMPLET — PRÊT : oui — ICÔNES : 24 retenues / 24 ».

Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commit « PRÊT : oui — zellige couleurs douces », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
