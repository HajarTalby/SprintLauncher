# Lot Codex : maquette « Plus » — zellige des portes PLUS EN ARRIÈRE-PLAN (Hajar, 12/12 vers 20 h 15)

Même copie de travail, même branche `codex/plus-icones-maquette-20261212`. Toujours AUCUN code. Suite directe du brief `v176-codex-plus-porte-zellige.md` (tout le reste s'applique).
Hajar : « Plus en arrière-plan, ces couleurs en contraste » → elle a choisi **45 %** : le zellige du bord est fondu à 45 % dans le fond clair de la page
(couleurs prune, turquoise, corail, abricot, lilas mélangées à 55 % avec le crème `#FAF4EE`). Référence : `D:\SprintLauncher\scripts\briefs\v176-plus-porte-zellige-45-reference.png`
(méthode : `...-45-reference.py`, `Image.blend(fond, zellige, 0.45)`).
- Applique-le à TOUS les exports (mode clair seulement) et à la tuile `plus_porte_zellige.png` + SVG (donne aussi les couleurs déjà mélangées dans les notes).
- Vérifie que le mot et l'icône passent devant, sur la photo de la mer comme sur le crème.
- Rendu : ajoute « Zellige à 45 % (choix de Hajar) » ; 1re ligne « RENDU COMPLET — PRÊT : oui — ICÔNES : 24 retenues / 24 ».
Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commit « PRÊT : oui — zellige des portes à 45 % », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
