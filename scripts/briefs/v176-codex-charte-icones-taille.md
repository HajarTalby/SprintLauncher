# Lot Codex : la nouvelle icône garde AU MOINS la taille de l'ancienne (retour de Hajar sur la galerie)

Même copie `D:\wt-plus-icones`, branche `codex/plus-icones-maquette-20261212` (dernier commit c9bc816b).

Constat de Hajar : hors Accueil, la nouvelle porte paraît PLUS PETITE que l'ancienne (ex. `guide-g-priorities-01/02` : bulle « Classe tes repères », l'ancienne tuile fait 56 px, la nouvelle porte environ 30 px).

Cause trouvée par le pilote dans `scripts/maquettes/v176-charte/construire.py` : la règle `.charte-door:not([width]){width:30px;height:35px}` a une priorité CSS (classe + attribut = 0,2,0)
plus forte que les classes de taille des maquettes d'origine (`.btile{width:56px;height:56px}`, `.tile`, `.ic`…, 0,1,0). Partout où l'ancienne icône tenait sa taille d'une CLASSE (et pas d'un attribut
`width`) et où aucune règle `.new-charte …` dédiée n'existe (l'Accueil en a), la porte retombe à 30×35.

À faire :
1. Supprimer ce défaut 30×35 ; la nouvelle porte prend la boîte de l'ancienne icône (même hauteur que l'ancienne, largeur selon les proportions de la porte), sauf là où la charte fixe déjà une taille
   (rangées du plan, bandeaux, haut/bas d'écran — ne pas toucher l'Accueil validé ni les rangées défilantes).
2. Rappel charte : les portes sont 25 % plus petites QUE LA BOÎTE DE CARTE, pas que l'ancienne icône ; une icône seule (bulle du guide, liste, réglage, en-tête de section) ne doit jamais être plus petite que
   l'ancienne. Le dessin intérieur (sujet) doit rester lisible : trait au moins aussi épais à l'écran qu'avant.
3. Contrôle automatique ajouté au script : pour chaque paire, hauteur rendue de chaque porte nouvelle ≥ hauteur rendue de l'icône ancienne au même endroit (tolérance 2 px) ; liste des écarts dans
   `controle-tailles.json` et dans le rendu ; 0 écart attendu hors exceptions justifiées.
4. Recapturer les paires concernées, mettre à jour `index.html` et le rendu `docs/revues/v176/codex-charte-icones-rendu.md` (section « Tailles » : cause, correction, nombre de paires refaites, contrôle).

Find-SecretShapes sur chaque fichier texte, commit « PRÊT : oui — icônes au moins aussi grandes qu'avant », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, `.env`, `git pull`, `git stash`, `git clean`, réécriture d'historique, `main`, livraison ; rien sous `src/`.
