# Lot Codex : maquette « Plus » — PORTES EN ZELLIGE (version validée par Hajar, 12/12 vers 20 h)

Même copie de travail, même branche `codex/plus-icones-maquette-20261212`. Toujours AUCUN code.
Ce brief REMPLACE les briefs « zellige léger » et « zellige en couleurs douces » : ne garde rien de ces deux fonds.

Après plusieurs essais, Hajar a retenu (aperçu de référence : `D:\SprintLauncher\scripts\briefs\v176-plus-porte-zellige-reference.png`,
méthode exacte : `D:\SprintLauncher\scripts\briefs\v176-plus-porte-zellige-reference.py`) :
1. **Plus de carte carrée** : chaque porte de Plus n'est PLUS une carte rectangulaire. C'est UNE PORTE EN ARCHE (plein cintre) qui va du haut jusqu'au mot.
2. **Seul le bord de la porte est dessiné**, ÉPAIS (≈ 17 % de la largeur de la porte), en **vrai zellige « étoile et croix »** : étoiles à 8 pointes qui se touchent
   par les pointes, croix entre elles, joints BLANCS, filet blanc le long des deux bords de l'arche ; GRANDS motifs (environ 2 étoiles dans l'épaisseur).
3. **Couleurs de l'appli** : croix prune `#3A1B56` ; étoiles alternées turquoise `#3BBABE`, corail `#FD6639`, abricot `#FE9733`, lilas (celui des icônes) ;
   petit cœur blanc au centre de chaque étoile. Mêmes couleurs pour toutes les rubriques.
4. **Intérieur de la porte VIDE** (transparent) : on voit le fond de la page (photo de la mer). Dedans : l'icône (tes 24 icônes, inchangées) et le mot en bas.
   Vérifie la lisibilité du mot sur la photo de la mer ; si elle est insuffisante, propose la plus petite aide (ombre douce sous le mot ou voile clair très léger
   seulement derrière le mot) et dis-le dans le rendu.
5. **MODE CLAIR SEULEMENT** (Hajar : « pas le mode dark, le light ») : supprime l'export sombre de la maquette.
6. Le reste de l'écran ne change pas (barre du haut commune avec 4 portes, titres de rubrique avec leur arche, 3e porte coupée à droite pour inviter à glisser,
   ZenIA, barre du bas). Exports à refaire : écran français, écran arabe (rangées en miroir ; le zellige est symétrique), Android 360 × 640 (+ suite), avant / après,
   planche des 24 icônes dans leur porte. Fournis la tuile du zellige répétable (`plus_porte_zellige.png` + SVG) et le dessin de l'arche pour le futur lot de code.
7. Rendu : section « Portes en zellige (choix de Hajar) » ; 1re ligne « RENDU COMPLET — PRÊT : oui — ICÔNES : 24 retenues / 24 ».

Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commit « PRÊT : oui — portes en zellige », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
