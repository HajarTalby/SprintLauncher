# Lot Codex : maquette « Plus » — RETOUR aux cartes zellige « C » et ICÔNES REDESSINÉES pour adultes (Hajar, 12/12 vers 20 h 25)

Même copie de travail, même branche `codex/plus-icones-maquette-20261212`. Toujours AUCUN code.
Les essais « portes en zellige » sont ABANDONNÉS : supprime les 4 fichiers non suivis `docs/maquettes/v176/plus-icones/plus_porte_arche.{png,svg}` et
`plus_porte_zellige.{png,svg}` (fichiers seuls, `git clean` interdit) et ne garde rien des briefs `v176-codex-plus-porte-zellige*.md`.

## 1. Cartes : on revient à la variante C (référence `D:\SprintLauncher\scripts\briefs\v176-plus-cartes-C-reference.png`, colonne GAUCHE « C — couleurs douces »)
Carte arrondie comme aujourd'hui ; bande du haut = zellige en couleurs DOUCES (étoiles à 8 branches et petits losanges bleu, vert, ocre, terre cuite,
turquoise, posés sur la couleur pâle de la rubrique : abricot, lilas, turquoise), voile clair ovale derrière l'icône ; bas de carte uni avec le mot.
Méthode : `D:\SprintLauncher\scripts\briefs\v176-plus-zellige-couleurs-reference.py`, alpha 95. Mode CLAIR seulement (pas d'export sombre).

## 2. ICÔNES : à redessiner toutes les 24 — retour des testeurs et de Hajar : « on sent qu'elles sont enfantines, style dessin animé »
Direction artistique à suivre :
- Allure ADULTE, élégante, sobre, comme une appli de bien-être haut de gamme : dessin au trait fin et régulier (trait unique, ≈ 1,5-2 px à 48 px,
  bouts arrondis), couleur principale prune `#3A1B56`, UNE seule couleur d'accent par icône (turquoise `#3BBABE`, corail `#FD6639` ou abricot `#FE9733`)
  en petite surface pleine ou en aplat léger ; proportions justes, réalistes ; géométrie précise.
- INTERDIT : gros contours noirs épais, formes gonflées et rondes, visages ou objets « mignons », rayons de soleil en tirets, ombres portées cartoon,
  dégradés brillants, plus de 2 couleurs, petits détails décoratifs (cœurs, étincelles), l'arche pastel autour de chaque icône (le zellige de la carte
  joue déjà ce rôle).
- Toujours un seul sens par icône, deux icônes ne se ressemblent jamais, aucune personne, aucun texte, aucun symbole religieux.
- Garde les SUJETS déjà choisis quand ils sont bons (panier de courses, calendrier + horloge, sacoche, sablier, carnet ouvert, palette, cloche, micro, drapeau,
  loupe sur feuille, bouclier + cadenas, bulle, boussole, curseurs de réglage…) mais redessinés dans ce style ; Quotidien : une tasse sobre avec vapeur
  (plus de soleil) ; Profil et Proches : propose plus juste dans ce style.
- Fichiers : remplace `docs/maquettes/v176/plus-icones/plus_icone_<mot>.png` (256 × 256 transparent) et `.svg` ; regarde chaque icône à 48 px et 96 px.

## 3. Exports à refaire (mode clair)
Écran français, écran arabe (miroir), Android 360 × 640 (+ suite), avant / après (avant = icônes actuelles de l'appli, après = cartes C + nouvelles icônes),
planche des 24 icônes (anciennes à gauche en petit, nouvelles à droite) pour que Hajar voie la différence. Barre du haut commune à 4 portes, titres de rubrique
avec leur arche, 3e carte coupée à droite, ZenIA, barre du bas : inchangés.

## Rendu
Section « Cartes C et icônes pour adultes (choix de Hajar) », avec la direction artistique appliquée ; 1re ligne « RENDU COMPLET — PRÊT : oui — ICÔNES : 24 retenues / 24 ».
Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commit « PRÊT : oui — cartes C et icônes adultes », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
