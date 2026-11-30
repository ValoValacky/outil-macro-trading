# Test Centre de Gravité (Belkhayate) : Squeeze et Ressort, D1 et H4 (30/11/2026)

Script : `journal/_outils/test_centre_gravite.py` (lecture seule MT5, aucun ordre). 28 paires + XAUUSD, 2000-2026.

## Règles figées AVANT les résultats
- Centre = régression quadratique des clôtures sur 100 bougies (valeur au point final, calcul bougie par bougie, aucune donnée future) ; bandes = centre ± k écarts-types des résidus.
- **Squeeze** : la bougie touche la bande à ±2 σ, mèche côté bande >= 50 % de la bougie, volume (ticks) >= 1,5 x moyenne des 20 bougies précédentes ; entrée dans le sens du retour vers le centre.
- **Ressort** : le centre est dans la mèche, clôture du côté de la pente de la courbe, mèche >= 50 % ; entrée dans le sens de la tendance.
- Entrée à l'ouverture de la bougie suivante ; résultat en ATR14 après frais (spread actuel) ; horizon principal D1 = 3 bougies, H4 = 6 bougies ; 1 cas par symbole tous les « horizon » bougies.
- Les règles chiffrées de Belkhayate (capsules 16 et 17 payantes) ne sont pas publiques : ce sont NOS définitions de ce que l'image décrit. Couloirs horaires et « régime » (Ortogonex) non reproductibles.

## Résultats
**D1** (horizon 3) : Squeeze complet n=586, -0,036 ATR, 46,9 % gagnants, t -1,78 ; Ressort complet n=2 859, -0,018 ATR, 50,4 %, t -0,77. Les contrôles (touche seule, avec mèche, réversion de toute bougie) sont tous entre -0,045 et -0,006. Années positives 12-15 sur 27. Fenêtres 60 et 150 : même chose. **Aucun avantage.**

**H4** (horizon 6), première passe : Squeeze complet -0,358 ATR (t -10,96), Ressort -0,086. Résultat trompeur : il vient (a) de la bougie de 00h serveur (n=2 471, -1,09 ATR) qui contient le saut du week-end/rollover et dont le volume est toujours « pic » (artefact de données/horaire), (b) de 2019 (n=2 129 en FX, -1,16 ATR : le « piège volume 2019 FTMO » déjà connu), (c) de l'or (n=965, -1,0 ATR).
**H4 sans les bougies de 00h ni 2019** : Squeeze complet n=6 818, +0,010 ATR, 52,0 % gagnants, t +0,14 (14 années positives sur 26) ; Ressort n=11 891, -0,037 ATR, t -1,86. Même chose en FX seul. **Aucun avantage.**

## Conclusion
Ni le Squeeze ni le Ressort (tels que décrits sur l'image) ne battent le hasard après frais, ni en D1 ni en H4. Le centre de gravité reste une carte de contexte (même famille que Bollinger / MM20). Le volume en H4 est inutilisable tel quel sans retirer la bougie de 00h serveur et 2019.
