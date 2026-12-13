# Lot Codex : SUITE DE REVUE — maquette de l'écran « Plus »

Même copie de travail, même branche `codex/plus-icones-maquette-20261212` (ton rendu `docs/revues/v176/codex-plus-icones-rendu.md`).
Relecture Opus du 12/12 (19 h 10) avant envoi à Hajar. Corrige TOUS les points, puis refais les exports concernés. Toujours AUCUN code.

1. **Barre du haut identique à l'appli actuelle** : sur l'iPhone de Hajar, la barre commune montre 4 portes en arche (sortie, profil à gauche ;
   cadeau avec pastille « 1 », cloche à droite) autour du logo. Ta maquette n'en montre que 3, dont une icône différente. Reprends exactement la barre
   commune actuelle (`SerzeniaPageCanvas` / barre du haut dans `src/SERZENIA.App/Controls/`), sans rien changer.
2. **Titres de rubrique** : garde l'icône en arche à gauche de chaque titre comme aujourd'hui (Ma vie, Mon plan et mes repères, Réglages, Aide et
   confidentialité), à la même taille qu'aujourd'hui ; la petite barre lilas la remplace mal.
3. **Inviter à glisser** : dans chaque rangée, la 3e carte doit être visiblement coupée à droite (on voit environ un tiers d'une 4e carte, ou la 3e
   coupée à mi-largeur), pour qu'on comprenne qu'il y a d'autres portes. Le mot de chaque carte entière reste entier.
4. **Profil** : l'étiquette avec un crayon ne dit pas « mon profil ». Propose une icône plus évidente, sans personne ni visage ni silhouette
   (ex. carte de membre avec une petite fleur ou feuille à la place de la photo, ou porte en arche avec un cœur sur une fiche). Une seule.
5. **Proches** : la maison ressemble à l'Accueil de la barre du bas ; propose un dessin qui dit « mes proches » sans personne (ex. deux cœurs liés,
   deux tasses côte à côte).
6. **Réserves** : retire Licences et Présentation (le compte voulu est 24 portes ; l'erreur venait de la consigne). Planche : 24 icônes.
7. **Titre de rubrique « Ma vie »** : garde le titre ACTUEL du code (« Au quotidien » si c'est celui de main), pas un nouveau.
8. Mets à jour la planche, les écrans français, arabe, sombre, Android 360 × 640 et l'avant / après, puis le rendu (1re ligne
   « RENDU COMPLET — PRÊT : oui — ICÔNES : 24 retenues / 24 ») avec une section « Suite de revue » point par point.

Avant chaque commit : `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Find-SecretShapes.ps1 -Path <fichier>` sur chaque fichier texte.
Commit commençant par « PRÊT : oui — suite revue », `git push origin codex/plus-icones-maquette-20261212`.
Jamais Jira, jamais `.env`, jamais `git pull`, jamais `git stash`, jamais de réécriture d'historique, jamais `main`, jamais de livraison.
