# Lot Codex : nouvelle charte d'icônes appliquée à TOUS les écrans de maquette — « appli maintenant » / « appli avec la nouvelle charte »

Validé par Hajar le 12/12 au soir : « demande à Codex d'appliquer ceci sur l'ensemble des écrans de maquette, avec une vue appli maintenant et appli avec cette nouvelle charte
d'icônes », puis « Accroche tout » (TOUS les écrans de l'accroche et de la mise en route, sans exception).
Même copie de travail `D:\wt-plus-icones`, même branche `codex/plus-icones-maquette-20261212`. Toujours AUCUN code de l'appli (rien sous `src/`).
Ce brief REMPLACE `v176-codex-plus-final.md` et tous les briefs précédents du lot. Les fichiers modifiés non commités de la copie de travail viennent d'un passage arrêté :
tu peux les écraser. Fichiers non suivis d'essais (`plus_porte_arche.*`, `plus_porte_zellige.*`…) : supprime-les un par un (`git clean` interdit) ; `codex-last.txt` hors commit.
Commence par `git fetch --no-write-fetch-head origin main` puis `git merge origin/main` (jamais `git pull`), pour avoir les maquettes à jour.

## 1. La charte retenue (à reproduire EXACTEMENT, proprement)
Modèles dessinés par le pilote, dans `D:\SprintLauncher\scripts\briefs\v176-plus-reference\` :
- `planche-icones-retenue.png` + `planche_porte12.py` : LA carte validée (33 icônes). Charge `planche_complete.py`, `icones_modernes10.py`, `icones_adultes.py`.
- `accueil-retenu-clair.png` + `accueil_v2.py` (charge `accueil_maquette.py`) : l'Accueil validé ; `accueil-retenu-sombre-apercu.png` : aperçu sombre (conversion rapide,
  ZenIA et le « i » y sont gris à tort : en vrai ils restent sarcelle).
Règles (chaque point a été demandé par Hajar) :
1. **Porte « C »** : arc brisé à pointe marquée, côtés DROITS (jamais de resserrement en fer à cheval), bord épais de la couleur de la rubrique, fin trait intérieur parallèle,
   intérieur blanc cassé. Géométrie : fonction `door_pts` de `planche_porte12.py` (e = 0,5 × demi-largeur, R = 1,5 × demi-largeur, arc 180° → 250,5°).
2. **Icône** dans la porte : trait prune `#3A1B56` régulier à bouts arrondis + UN accent plein de la rubrique ; grande, sans toucher le trait intérieur. Jamais plus de 2 couleurs.
   Aucune personne, aucun visage, aucun texte, aucun symbole religieux. Style moderne, adulte (les anciennes faisaient « dessin animé »).
3. **Carte** (tuiles des écrans : Plus, plan du jour…) : bande haute = couleur pâle de la rubrique + zellige NOIR à 10 % ; porte centrée, sans aucun chevauchement de bords ;
   mot en Nunito ExtraBold dans sa propre bande, même taille et même ligne de base pour toutes les cartes d'une rangée, mot long coupé sur deux lignes au trait d'union.
4. **Taille** : portes réduites de 25 % par rapport à `planche_porte12.py`, ÉCRITURES GARDÉES GRANDES (Hajar : « mais garde les écritures grandes »). Barres et conteneurs réduits
   avec : rien ne doit paraître gonflé.
5. **Barre du haut et barre du bas, petits boutons** (idées, « ⋯ » d'une tâche, etc.) : la MÊME porte et la même icône, SANS carré et SANS mot. Logo d'en-tête inchangé.
6. **Pastilles** (nombres) : à l'intérieur de la carte, fond blanc, jamais sur un bord.
7. Accents : Ma vie abricot `#FE9733`, Mon plan et repères lilas, Réglages turquoise `#3BBABE`, Aide lilas, barre du bas corail `#FD6639`, barre du haut turquoise.
8. **Aucun élément spirituel dans les contenus d'exemple** (le volet peut être désactivé).

## 2. Les écrans : TOUS
- Tous les écrans de `docs/maquettes/v168/index.html` (la maquette validée qui fait foi, 64 sections `id="…"` : w-, a-, j-, r-, s-, p-, c-, d-, k-, t-).
- Toute l'accroche et la mise en route (« Accroche tout ») : `docs/maquettes/v175/lancement.html`, `guidage.html`, `guidage-suite.html`, et `docs/maquettes/v169-guide-v2/`,
  chaque étape, pas un échantillon.
- Plus `docs/maquettes/v175/accueil.html`, `ecrans.html`, `jardin.html`, `socle.html`, et l'écran Plus.
- Inventaire en tête du rendu : liste de chaque écran avec son identifiant, pour que Hajar voie qu'aucun ne manque.

## 3. Deux vues par écran
- **« Appli maintenant »** : l'écran tel que l'appli l'affiche aujourd'hui (icônes actuelles `serzenia_icon_*`, tuiles actuelles) — mise en page de la maquette, sans rien changer d'autre.
- **« Appli avec la nouvelle charte »** : la même mise en page EXACTE (Hajar : « la même maquette avec le style de porte qui change »), seules changent les icônes, portes, cartes
  et barres selon §1. Ne déplace ni ne renomme aucun élément ; ne change ni textes ni couleurs de fond.
Format : un fichier HTML statique par groupe dans `docs/maquettes/v176/charte-icones/` (`index.html` qui relie tout), chaque écran présenté côte à côte (gauche = maintenant,
droite = nouvelle charte), téléphone 390 × 844, mode CLAIR ; plus un PNG par paire (capture du HTML, script de capture versionné à côté, comme `scripts/maquettes/v169-*-captures.js`).
En plus : la paire Accueil en mode SOMBRE (fonds prune foncé, textes ivoire, ZenIA et « i » restent sarcelle, portes et accents gardés).
Icônes : SVG uniques dans `docs/maquettes/v176/charte-icones/icones/` (une porte vectorielle commune + une icône par sujet), réutilisés par tous les écrans — jamais une image par carte.
Écran trop proche d'un autre ou sans aucune icône : le dire dans l'inventaire (« sans icône, inchangé ») au lieu de l'omettre.

## 4. Rendu
`docs/revues/v176/codex-charte-icones-rendu.md` : 1re ligne « RENDU COMPLET — PRÊT : oui — ÉCRANS : n faits / n listés », inventaire complet, icônes ajoutées en plus des 33,
écarts ou doutes à trancher par Hajar, et une note pour le futur lot de code (porte = forme vectorielle commune dans `SerzeniaDoorTileRail`, icônes SVG → `serzenia_icon_*`).
Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commits intermédiaires permis (« EN COURS — charte icônes : <groupe> ») et poussés ; dernier commit « PRÊT : oui — charte d'icônes sur tous les écrans », puis
`git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
