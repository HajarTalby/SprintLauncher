# Lot Codex : ÉCHANTILLON d'abord (Hajar veut voir avant la totalité)

Même copie `D:\wt-plus-icones`, branche `codex/plus-icones-maquette-20261212`.
REPRISE : `construire.py`, `capturer.py` modifiés et `tailles.py` non suivi sont de toi (passage arrêté) : relis-les et continue, ne repars pas de zéro.

Applique les deux consignes suivantes (relis-les en entier) :
- `D:\SprintLauncher\scripts\briefs\v176-codex-charte-icones-taille.md` (tailles +5 %, vue de gauche aux couleurs d'aujourd'hui, épaisseurs ×2 / flèches ×3 des deux côtés,
  modèle `D:\SprintLauncher\scripts\briefs\v176-plus-reference\gauche-couleurs-aujourdhui-valide.png`) ;
- `D:\SprintLauncher\scripts\briefs\v176-codex-charte-icones-centrage.md` (bords, centrage, texte centré).

MAIS NE RECAPTURE PAS LES 292 PAIRES. Recapture SEULEMENT cet échantillon (par `capturer.py --id` / `--ids-file`) :
- `guide-g-priorities-01` et `guide-g-priorities-02` (bulles du guide, « Mes repères ») ;
- `a-accueil` (rangée du plan) ;
- une carte Repas, un écran de réglages avec liste d'icônes, l'écran Plus, un écran de mise en route (lancement ou guidage), un écran avec bouton retour en haut ;
- au total 8 à 10 paires, listées dans `docs/maquettes/v176/charte-icones/echantillon.txt`.
Lance les contrôles tailles et centrage sur cet échantillon seulement ; résultats dans le rendu.

Rendu `docs/revues/v176/codex-charte-icones-rendu.md`, 1re ligne « ÉCHANTILLON — PRÊT POUR AVIS : oui — n paires », section « Échantillon » (ids, contrôles, doutes).
Find-SecretShapes sur chaque fichier texte, commit « ÉCHANTILLON — tailles, couleurs d'aujourd'hui, centrage », `git push origin codex/plus-icones-maquette-20261212`, puis ARRÊTE-TOI (la totalité viendra après l'avis de Hajar).
Jamais Jira, `.env`, `git pull`, `git stash`, `git clean`, réécriture d'historique, `main`, livraison ; rien sous `src/`.
