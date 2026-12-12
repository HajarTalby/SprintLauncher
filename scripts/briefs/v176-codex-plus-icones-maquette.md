# Lot Codex : MAQUETTE de l'écran « Plus » — icônes plus parlantes, plus visibles, qui profitent de la place

Tu travailles dans la copie de travail courante (branche `codex/plus-icones-maquette-20261212`, dépôt SERZENIA, partie de `origin/main`).
Toi : design, maquette et images. AUCUN code, aucun test, rien dans `src/` sauf les images proposées (voir plus bas).

## Demande de Hajar (12/12, 18 h 53, mot pour mot)
« Regénère stp les icônes de cette page pour les rendre plus significatives, visibles et en bénéficiant de l'espace ; propose-moi la maquette pour cette page seulement stp. »

## Ce qu'on voit aujourd'hui (capture iPhone de Hajar)
- 4 rubriques en rangées qui défilent de côté : « Ma vie » (Quotidien, Mise en route, Courses, Rendez-vous, Travail, Moments, Proches, Cycle),
  « Mon plan et mes repères » (Modèles, Bilan, Journal, Repères), « Réglages » (Connexion, Profil, Ambiance, Rappels, Abonnement, Voix),
  « Aide et confidentialité » (Signaler, Diagnostic, Données, Avis, À propos, Guides). Source : `src/SERZENIA.Application/Features/Plus/PlusDoors.cs`
  (lignes 100-125 : identifiant, rubrique, nom d'icône, mot FR/EN/AR).
- Chaque porte = une carte avec une grande bande colorée vide en haut et une TOUTE PETITE icône en arche au milieu (≈ 15 % de la carte), mot en dessous.
  Les icônes sont des pictogrammes génériques (coche, lune, liste, étoile, micro…) peu parlants : « Modèles » et « Quotidien » ont presque la même.
- Défauts visibles : la 1re carte d'une rangée qui a défilé est coupée à gauche et son MOT disparaît (« Réglages » et « Aide » : carte sans nom).
- Contrôle : `src/SERZENIA.App/Controls/SerzeniaDoorTileRail*` ; icônes : table unique `SerzeniaIcons`, fichiers `serzenia_icon_*` dans `src/SERZENIA.App/Resources/`.

## À concevoir (`docs/maquettes/v176/plus-icones-notes.md`, français simple)
1. Une icône ILLUSTRÉE par porte (26 portes), qui dit tout de suite ce qu'il y a derrière (ex. Courses = panier avec légumes ; Rendez-vous = calendrier
   avec une pastille d'heure ; Travail = sacoche ; Proches = deux cœurs ou une maison avec deux fenêtres allumées ; Cycle = goutte et lune ; Bilan = lune
   et petite liste cochée ; Journal = carnet ouvert ; Repères = courbe douce sur un carnet ; Modèles = trois cartes de journée empilées ; Ambiance = palette ;
   Rappels = cloche ; Abonnement = étoile dans une arche ; Voix = micro avec ondes ; Données = bouclier avec cadenas ; Diagnostic = loupe sur une feuille ;
   Signaler = drapeau ; Avis = bulle avec un cœur ; Guides = boussole ou livret…). Choisis toi-même, deux icônes ne doivent jamais se ressembler.
   Même famille que la charte (portes en arche, couleurs de la maquette v168, traits arrondis, style doux) ; AUCUN symbole religieux, aucune personne,
   aucun visage, aucun texte dans l'icône.
2. Mise en page de la carte qui PROFITE de la place : l'icône remplit la bande du haut (≈ 55-65 % de la hauteur de la carte), mot lisible dessous ;
   pastille (nombre ou rond d'action) gardée en haut à droite. Compare 2 variantes au plus (ex. A : carte actuelle, icône agrandie ; B : grille de
   2 ou 3 colonnes sans défilement de côté) et recommande-en UNE, en tenant compte des décisions de Hajar : défilement horizontal pour les catégories,
   portes, barre du haut commune, barre du bas, ZenIA flottant, pas de paragraphe à l'écran.
3. Défilement de côté : aucune carte avec un mot coupé ou caché (la rangée commence alignée sur la marge, la dernière carte visible est clairement
   coupée à droite pour inviter à glisser).
4. Lisibilité : fond photo (mer) derrière ; contraste suffisant des mots et des icônes ; police agrandie ; petit téléphone Android 360 × 640 ; arabe
   de droite à gauche (rangées en miroir).

## Images et maquette
- Les 26 icônes en PNG transparent 256 × 256 dans `docs/maquettes/v176/plus-icones/` (noms `plus_icone_<mot>.png`), créées avec `imagegen`
  (une création originale par appel) ou dessinées en vectoriel (SVG + PNG) si c'est plus net ; regarde chacune sur fond clair et sombre, refais une ratée
  (3 essais au plus). Crédits `docs/maquettes/v176/plus-icones-CREDITS.md` (auteur « SERZENIA », licence « image SERZENIA (générée) », SHA-256).
- Maquette `docs/maquettes/v176/plus-icones-ecran.png` : l'écran Plus complet sur un téléphone 390 × 844 (barre du haut, 4 rubriques, ZenIA, barre du bas),
  variante recommandée, en français ; plus `plus-icones-ecran-arabe.png` (droite à gauche) ; plus `plus-icones-avant-apres.png` (capture actuelle
  reproduite à gauche, proposition à droite) ; plus `plus-icones-planche.png` (les 26 icônes avec leur mot, fond clair et sombre). PNG 1600 points
  de large au plus.

## À rendre
- Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
- Commits et push par tranches. Fin : `docs/revues/v176/codex-plus-icones-rendu.md`, 1re ligne « RENDU COMPLET — PRÊT : oui — ICÔNES : n retenues / 26 »,
  tes choix, les questions à trancher par Hajar, la liste exacte des fichiers. Commit commençant par « PRÊT : oui », `git push -u origin codex/plus-icones-maquette-20261212`.
- Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
