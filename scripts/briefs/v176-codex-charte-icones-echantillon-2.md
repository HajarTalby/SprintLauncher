# Lot Codex : corrections de l'échantillon (avis de Hajar), toujours SUR L'ÉCHANTILLON SEULEMENT

Même copie `D:\wt-plus-icones`, branche `codex/plus-icones-maquette-20261212`, à partir de d2dc207a (« ÉCHANTILLON — … »).

1. Vue de GAUCHE, fond des carrés / bandeaux derrière les portes (rangées, tuiles de Plus, rangée du plan…) : aujourd'hui un pastel sans lien avec la porte. À la place : DÉGRADÉ CLAIR DE LA COULEUR DE SA PORTE
   (TRÈS LÉGER, Hajar « plus light » : haut ≈ 6 % de la couleur de la porte mêlée au blanc, bas ≈ 15 %), zellige conservé ; même contraste porte ↔ fond pour toutes les cartes ; les couleurs doivent « se marier ».
   Modèle : `D:\SprintLauncher\scripts\briefs\v176-plus-reference\gauche-fond-carre-degrade.png` (2e rangée). Vue de droite inchangée.
2. Accueil, gauche : le bouton ZenIA en bas montre une porte blanche VIDE (micro disparu). Le micro doit être visible des deux côtés.
3. Plus, gauche, « Modèles » : le dessin est en bleu plein, illisible → dessin BLANC sur porte de couleur, comme les autres.
4. Accueil, « Bloc travail » : le petit cadenas est trop petit des deux côtés → même règle de taille (ancienne + 5 %), centré.
5. Vérifie les mêmes défauts (sujet absent, sujet non blanc à gauche, icône minuscule) sur les 10 paires ; ajoute ces trois cas au contrôle automatique.

Recapture les 10 paires de `echantillon.txt` seulement, mets à jour `echantillon.html` et la section « Échantillon » du rendu (1re ligne « ÉCHANTILLON 2 — PRÊT POUR AVIS : oui — 10 paires »).
Find-SecretShapes sur chaque fichier texte, commit « ÉCHANTILLON 2 — fonds en dégradé, corrections », `git push origin codex/plus-icones-maquette-20261212`, puis ARRÊTE-TOI.
Jamais Jira, `.env`, `git pull`, `git stash`, `git clean`, réécriture d'historique, `main`, livraison ; rien sous `src/`.
