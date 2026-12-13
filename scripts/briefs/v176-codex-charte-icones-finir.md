# Lot Codex : FINIR la charte d'icônes sur tous les écrans (suite du passage arrêté)

Même copie `D:\wt-plus-icones`, branche `codex/plus-icones-maquette-20261212`. Consigne de fond : `D:\SprintLauncher\scripts\briefs\v176-codex-charte-icones-tous-ecrans.md` (relis-la).
Le passage précédent s'est arrêté AVANT tout commit : `docs/maquettes/v176/charte-icones/` (292 paires, inventaire, contrôles) et `scripts/maquettes/v176-charte/` existent mais ne sont pas suivis.
NE REFAIS PAS ce qui est fait : le pilote a relu des captures, la qualité est bonne. Commence par un commit « EN COURS — charte icônes : 292 paires » de ces deux dossiers (sans `__pycache__`, sans `codex-last.txt`) et pousse.

Corrections vues par le pilote :
1. Accueil (`a-accueil` et toutes les captures qui ont la rangée du plan : État, Bilan, Faits, Reportées, Rendez-vous, Plus) : à droite la rangée est COUPÉE (« Rend vou »). Elle doit tenir en entier dans 390 px comme le modèle validé
   `D:\SprintLauncher\scripts\briefs\v176-plus-reference\accueil-retenu-clair.png` (`accueil_v2.py` : 6 cartes, largeur ≈ 80 px, écart 6 px, « Rendez- / vous » sur deux lignes, même taille de mot et même ligne de base).
2. Titre de capture collé : « plan du jourexemple » → espace ou séparateur manquant ; vérifie tous les titres.
3. Accueil : l'icône de « Petit-déjeuner » à droite est un triangle d'alerte alors qu'à gauche c'est l'icône « en double » : garder le même SENS d'icône que l'appli (seul le style change). Vérifie ce point (même sens) sur toutes les paires par `sujets-a-verifier.json`.
4. Contrôle automatique : aucune carte, aucun mot coupé par le bord du téléphone dans les 292 paires ; liste dans le rendu.

Puis : rendu `docs/revues/v176/codex-charte-icones-rendu.md` (1re ligne « RENDU COMPLET — PRÊT : oui — ÉCRANS : n faits / n listés », inventaire, corrections faites, doutes), `index.html` à jour,
Find-SecretShapes sur chaque fichier texte, commit « PRÊT : oui — charte d'icônes sur tous les écrans », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, `.env`, `git pull`, `git stash`, `git clean`, réécriture d'historique, `main`, livraison ; rien sous `src/`.
