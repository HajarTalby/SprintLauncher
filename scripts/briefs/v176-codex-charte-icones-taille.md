# Lot Codex : la nouvelle icône garde AU MOINS la taille de l'ancienne (retour de Hajar sur la galerie)

REPRISE : un passage précédent a été arrêté pour ajouter des précisions ; `construire.py` modifié et `tailles.py` non suivi sont de toi : relis-les et continue (ne repars pas de zéro).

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
4. DEMANDE DE HAJAR — vue de GAUCHE (« Appli maintenant ») refaite dans le même esprit, pour comparer à design égal :
   - les icônes de gauche prennent EXACTEMENT la même taille que celles de droite (même boîte, même place) ;
   - HAJAR : « agrandis de 5 % » : hors Accueil et rangées défilantes validés, chaque porte (gauche ET droite) = taille de l'ancienne icône + 5 % (hauteur), le contrôle du point 3 vérifie ce +5 % (tolérance 1 px) ;
   - elles prennent le MÊME dessin que la nouvelle charte (même forme de porte, même sujet intérieur, même trait, mêmes portes nues en haut/bas, même zellige)
     MAIS avec les COULEURS de l'appli actuelle : porte REMPLIE de la couleur pleine d'aujourd'hui de cette icône (+ zellige 10 %), DESSIN INTÉRIEUR EN BLANC (flèche du retour comprise, plus jamais violette)
     et TRAIT DU DESSIN DEUX FOIS PLUS ÉPAIS que le trait de la charte d'aujourd'hui (Hajar : « plus de bold ») ; FLÈCHES (retour, précédent, suivant…) : trait TROIS FOIS plus épais que le trait de la charte d'aujourd'hui (Hajar : « plus de bold pour la flèche ») ; un éventuel point d'accent reste dans la couleur d'accent d'aujourd'hui (ex. jaune #FFD66B) ;
   - modèle validé par Hajar : `D:\SprintLauncher\scripts\briefs\v176-plus-reference\gauche-couleurs-aujourdhui-valide.png` (colonne du milieu = ta vue de gauche ; colonne de droite = vue de droite) ;
   - seule différence restante entre gauche et droite = les couleurs (remplissage) ; le reste de l'écran à gauche ne change pas (textes, fonds, mises en page d'aujourd'hui) ;
   - titres de colonnes : gauche « Couleurs d'aujourd'hui », droite « Nouvelle charte » ; le rendu explique ce changement ;
   - le contrôle du point 3 vérifie aussi : taille gauche = taille droite (tolérance 1 px), et liste les écarts.
4 bis. HAJAR : « même chose pour bold et grandeurs à DROITE aussi, sans changer les couleurs » : à droite (nouvelle charte), dessin intérieur trait DEUX FOIS plus épais qu'aujourd'hui, flèches TROIS FOIS ; portes +5 % ;
   couleurs de la charte INCHANGÉES (porte claire, contour couleur de section, dessin violet). Gauche et droite ont donc exactement les mêmes épaisseurs ; ne pas changer l'Accueil validé hors épaisseur du dessin.
5. Recapturer TOUTES les paires concernées, mettre à jour `index.html` et le rendu `docs/revues/v176/codex-charte-icones-rendu.md` (section « Tailles » : cause, correction, nombre de paires refaites, contrôle).

Find-SecretShapes sur chaque fichier texte, commit « PRÊT : oui — icônes au moins aussi grandes qu'avant », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, `.env`, `git pull`, `git stash`, `git clean`, réécriture d'historique, `main`, livraison ; rien sous `src/`.
