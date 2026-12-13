# Lot Codex : rangées de portes sur UNE ligne qui défile (correction après relecture du pilote)

Même copie `D:\wt-plus-icones`, branche `codex/plus-icones-maquette-20261212` (dernier commit 4f7dca43).
Erreur du pilote dans la consigne précédente : les « 80 px » venaient d'un dessin à une autre échelle. Le modèle validé (`v176-plus-reference/accueil-retenu-clair.png`) et la décision de Hajar du 09/12
(« défilement horizontal ») veulent : les six cartes du plan (État, Bilan, Faits, Reportées, Rendez-vous, Plus) sur UNE SEULE ligne qui DÉFILE horizontalement, la dernière visible coupée au bord droit
(signe qu'on peut faire défiler), jamais repliées sur deux lignes.
1. Annule le repli « deux lignes de trois » sur l'Accueil et sur TOUTES les rangées `.pdoors` et autres rangées de portes repliées pour éviter la coupure : rangée horizontale défilante (`overflow-x: auto`),
   cartes à leur taille du modèle (environ 4,5 cartes visibles dans 390 px, mots toujours grands, « Rendez- / vous » sur deux lignes), en arabe le défilement part de la droite.
2. Le contrôle « 0 coupure latérale » doit EXCEPTER ces rangées défilantes (coupure voulue) et rester strict ailleurs.
3. Recapture les paires concernées, mets à jour le rendu (section « Version retenue » : rangées défilantes) et `index.html`.
Find-SecretShapes sur chaque fichier texte, commit « PRÊT : oui — rangées de portes défilantes », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, `.env`, `git pull`, `git stash`, `git clean`, réécriture d'historique, `main`, livraison ; rien sous `src/`.
