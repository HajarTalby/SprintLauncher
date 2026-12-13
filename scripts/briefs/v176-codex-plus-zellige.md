# Lot Codex : maquette « Plus » — zellige LÉGER dans le haut des cartes (choix de Hajar, 12/12 19 h 30)

Même copie de travail, même branche `codex/plus-icones-maquette-20261212`. Toujours AUCUN code.

Hajar : « En background de l'icône, ajoute un peu de zellij pour garder l'identité, la partie haute du background de l'icône. » Aperçu validé :
`D:\SprintLauncher\scripts\briefs\v176-plus-zellige-reference.png`, colonne de GAUCHE « A — zellige léger » (méthode :
`D:\SprintLauncher\scripts\briefs\v176-plus-zellige-reference.py`, alpha 70) : étoiles à 8 branches + petits losanges + liens, dans la couleur
de la rubrique (abricot, lilas, turquoise), voile clair ovale derrière l'arche de l'icône pour que l'icône reste lisible ; bas de carte uni avec le mot.

1. Applique ce fond zellige léger à la bande haute de TOUTES les cartes (24 portes) dans : écran français, arabe (motif symétrique, rien à inverser),
   sombre (motif un peu plus foncé que la bande, même discrétion), Android 360 × 640, avant / après, planche (ajoute une ligne « fond de carte » qui montre
   le motif seul pour chaque couleur de rubrique). Motif identique d'une carte à l'autre (même pas, même départ) pour un rendu calme en rangée.
2. Le motif est un dessin ORIGINAL simple (géométrie classique libre), aucun motif copié d'une marque ; fournis-le aussi en tuile répétable
   `docs/maquettes/v176/plus-icones/plus_fond_zellige_<rubrique>.png` (et SVG), pour le futur lot de code. Dis dans les notes son poids et comment
   l'appli le posera (une tuile répétée par couleur, ou dessinée par le contrôle commun).
3. Regarde chaque export sur téléphone (390 et 360 de large) : le mot et l'icône restent les premiers vus ; contraste des mots inchangé.
4. Rendu : section « Zellige (choix de Hajar) » ; 1re ligne inchangée dans sa forme (« RENDU COMPLET — PRÊT : oui — ICÔNES : 24 retenues / 24 »).

Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commit « PRÊT : oui — zellige léger », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
