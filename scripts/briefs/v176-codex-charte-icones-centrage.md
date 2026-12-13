# Lot Codex : centrage et bords (demande de Hajar, à faire APRÈS le passage « tailles »)

Même copie `D:\wt-plus-icones`, branche `codex/plus-icones-maquette-20261212`, à partir de ton dernier commit « PRÊT : oui — icônes au moins aussi grandes qu'avant ».

Hajar demande, sur les 292 paires, à gauche ET à droite :
1. Aucun chevauchement avec les bords : le dessin intérieur ne touche ni ne dépasse le contour de la porte ; la porte ne touche ni ne dépasse le bord de sa carte, de son bandeau ou de son bouton.
2. Le dessin est bien CENTRÉ dans la porte (horizontalement ; verticalement dans la partie droite de la porte, sous l'arc).
3. Portes posées dans un carré ou une carte (rangées, bandeaux, tuiles) : la porte est centrée dans son carré.
4. Le texte sous la porte est centré sur le même axe que la porte (y compris quand il passe sur deux lignes, ex. « Rendez- / vous »), en arabe aussi.

Contrôle automatique ajouté au script, mesuré sur le rendu (boîtes réelles du navigateur) :
- marge minimale dessin ↔ contour de porte, porte ↔ bord du conteneur (> 0, seuil à justifier) ;
- écart de centre horizontal porte ↔ conteneur et texte ↔ porte ≤ 1 px ;
- résultats dans `controle-centrage.json` et dans le rendu (section « Centrage ») ; 0 écart attendu, sinon corriger puis recapturer.

Find-SecretShapes sur chaque fichier texte, commit « PRÊT : oui — centrage et bords », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, `.env`, `git pull`, `git stash`, `git clean`, réécriture d'historique, `main`, livraison ; rien sous `src/`.
