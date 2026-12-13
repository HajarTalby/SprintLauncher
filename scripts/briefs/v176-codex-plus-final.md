# Lot Codex : maquette « Plus » et TOUTES LES ICÔNES DE L'APPLI — version retenue par Hajar (12/12, ~21 h)

Même copie de travail, même branche `codex/plus-icones-maquette-20261212`. Toujours AUCUN code.
Ce brief REMPLACE tous les briefs précédents du même lot (zellige léger, couleurs douces, portes en zellige, icônes adultes) : ne garde rien de leurs fonds.
Supprime les fichiers non suivis laissés par les passages arrêtés (`plus_porte_arche.*`, `plus_porte_zellige.*` et tout autre fichier non suivi de ces essais), fichier par fichier
(`git clean` interdit) ; garde `codex-last.txt` hors commit.

## Modèle validé (à reproduire proprement, en mieux)
`D:\SprintLauncher\scripts\briefs\v176-plus-reference\planche-icones-porte.png` (33 icônes) ; méthode : `planche_porte.py` (+ `planche_complete.py`, `icones_modernes10.py`,
`icones_adultes.py` qu'il charge) dans le même dossier. Ce sont des brouillons dessinés vite par le pilote : reprends le STYLE exactement, redessine chaque icône avec soin.
1. **Carte** : carte arrondie comme dans l'appli ; bande haute = couleur pâle de la rubrique + zellige (étoiles à 8 branches et petits losanges) en NOIR à **10 %** d'opacité seulement ;
   bas de carte uni crème avec le mot (police et graisse de la planche : Hajar les aime).
2. **Cadre de l'icône = PORTE ISLAMIQUE à UNE SEULE LIGNE** (choix final de Hajar, 12/12 ~21 h 30, après plusieurs essais : « une seule ligne, pas deux cadres »,
   puis « la deuxième mais plus grande, tu as de l'espace ») : arc brisé à POINTE MARQUÉE en haut (variante « C » choisie par Hajar : comme B + un FIN TRAIT INTÉRIEUR parallèle de la même couleur, comme l'encadrement sculpté d'une porte), côtés DROITS qui descendent sans se resserrer (Hajar a refusé le resserrement du fer à cheval),
   intérieur blanc cassé, bord ÉPAIS bien visible de la couleur de la rubrique, ombre douce prune très légère dessous ; AUCUN autre cadre (pas d'alfiz, pas d'étoiles
   d'angle) ; le fin trait intérieur s'arrête sous l'icône si elle le touche. GRANDE : elle occupe presque toute la hauteur de la bande colorée, sans être coupée en haut ni par la bande du mot ; ICÔNE AGRANDIE (Hajar : « agrandir le contenu de la porte, l'icône, la rendre plus visible ») : elle remplit l'intérieur de la porte sans toucher le trait intérieur.
   Méthode exacte : `planche_porte8.py` (porte C, icône à 86 %), sur la base de `planche_porte7.py` (e = 0,5 × demi-largeur, R = 1,5 × demi-largeur, arc de 180° à 250,5° ; dérive de `planche_porte6.py`, `planche_porte5.py`, `planche_porte3.py` → `planche_porte2.py` → `planche_porte.py`), fonction `door_pts`.
3. **Icônes** (Hajar : « j'aime les icônes et les polices » ; testeurs : les anciennes faisaient « enfantin / dessin animé ») : style moderne et décontracté, trait prune `#3A1B56`
   régulier à bouts arrondis, UNE seule couleur d'accent par RUBRIQUE (pas par icône) en petit détail plein :
   Ma vie = abricot `#FE9733` ; Mon plan et mes repères = lilas ; Réglages = turquoise `#3BBABE` ; Aide et confidentialité = lilas ; barre du bas = corail `#FD6639` ; barre du haut = turquoise.
   Jamais plus de 2 couleurs (prune + accent). Aucune personne, aucun visage, aucun texte, aucun symbole religieux.
4. **Les 33 icônes** : 24 portes de Plus (Quotidien, Mise en route, Courses, Rendez-vous, Travail, Moments, Proches, Cycle ; Modèles, Bilan, Journal, Repères ; Connexion, Profil,
   Ambiance, Rappels, Abonnement, Voix ; Signaler, Diagnostic, Données, Avis, À propos, Guides), barre du bas (Accueil, Plan du jour, Repas, Ma semaine, Plus),
   barre du haut (Sortie, Profil, Cadeaux, Notifications). À AMÉLIORER par rapport au brouillon : Cycle (goutte + lune maladroites), Repas (couverts coupés au bord),
   Profil en double (une version pour la barre du haut, une autre pour Réglages, différentes), Proches (deux cœurs → plus lisible), Notifications ≠ Rappels.
   Fichiers : `docs/maquettes/v176/plus-icones/<mot>.svg` + PNG 256 × 256 transparent (icône seule, sans cadre) + PNG de la carte complète.

## Exports (mode CLAIR seulement)
- `plus-icones-planche.png` : les 33 cartes, comme le modèle, propres.
- Écran Plus complet français 390 × 844 et arabe (miroir), Android 360 × 640 (+ suite), avant / après (avant = capture actuelle reproduite).
- Barre du haut commune à 4 portes et barre du bas avec les NOUVELLES icônes dans ces maquettes ; titres de rubrique avec leur arche ; 3e carte coupée à droite ; ZenIA.
- Supprime les anciens exports sombres du lot (fichiers suivis : `git rm` fichier par fichier) et dis-le dans le rendu.

## Rendu
`docs/revues/v176/codex-plus-icones-rendu.md` réécrit : 1re ligne « RENDU COMPLET — PRÊT : oui — ICÔNES : 33 retenues / 33 », section « Version retenue par Hajar »,
liste exacte des fichiers, ce qui reste à trancher. Notes : comment le futur lot de code posera le cadre-porte (une forme vectorielle commune dans le contrôle `SerzeniaDoorTileRail`,
pas une image par carte) et les icônes (SVG → `serzenia_icon_*`).
Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commit « PRÊT : oui — Plus et 33 icônes, version retenue », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
