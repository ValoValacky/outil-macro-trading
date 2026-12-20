# Plans de la semaine du 21/12 au 24/12/2026 (semaine de Noël) — préparés le dimanche 20/12 vers 14h40 Paris (15h40 serveur)

**Rien n'est posé ce soir** (ouverture 23h Paris : écarts de prix et spreads énormes). Tous les nouveaux plans sont `en_veille`, « À CONFIRMER LUNDI » : le suivi de 10h les confirme, les modifie ou les annule après le nouveau rapport fondamental, et seulement là les ordres se posent.

Semaine courte : 4 séances. Jeudi 24/12 séance raccourcie (Allemagne fermée), vendredi 25/12 Noël (marchés fermés). Tous les plans valent jusqu'au **jeudi 24/12** ; tout ordre non déclenché est retiré jeudi avant 17h00 Paris (heure exacte de fermeture à vérifier dans MT5).

Carte de contexte, pas un signal : nos tests n'ont trouvé aucun avantage mécanique dans ces signaux. La structure H4 est un contrôle de cohérence (robot structure BOS/CHoCH audité le 19/11 : aucun avantage). La règle « MT5 prioritaire » (11/12) augmente le nombre de trades, elle ne les rend pas plus sûrs : rien ne prouve que MT5 a plus souvent raison que le rapport (registre : 18 désaccords, rapport 3 fois, MT5 7 fois, neutre 8 fois ; il en faut 20 à 30 pour conclure).

Rapport lu en entier : `Rapports fondamentaux Forex/Rapport fondamental Forex - semaine du 14 decembre 2026.pdf` (semaine qui se termine ; le nouveau arrive lundi). Laissé dans le dossier (c'est le suivi de lundi qui l'archive). **Le rapport de lundi peut tout changer** : en particulier, celui du 14/12 voulait que les trades en dollar soient fermés « au plus tard le mardi 22/12 » (fenêtre saisonnière défavorable au dollar du 23 au 31/12). Complément Gemini du 18/12 relu (source tierce, non officielle).
Prix de référence : clôtures D1 du vendredi 18/12 (bitcoin : clôture du samedi 19/12, bougie de dimanche ignorée).

## Correctif d'outil fait ce soir
`structure_h4.py` et `force_devises.py` jetaient le week-end la dernière bougie de vendredi comme si elle était « en cours » (le 13/12, force_devises s'arrêtait déjà au 10/12). Corrigé : du vendredi 23h au dimanche 23h (Paris), la bougie de vendredi est gardée ; la crypto ignore toujours la bougie en cours. Sauvegardes `.bak_2026-12-20`. Conséquence visible : EURAUD a clôturé vendredi sous l'ancien creux H4 1,65115 ; avec la bougie de vendredi, le zigzag donne un H4 toujours haussier avec un dernier creux à 1,64640.

## Bilan de la semaine du 14 au 18/12
Comptes : l'ancien compte 1515470133 a fini à 100 775,71 $ (+0,78 %), désactivé dans la nuit du 16 au 17/12 (fin de l'essai). Nouveau compte 1515615157 depuis le 17/12 : solde 99 997,26 $ (commissions 2,74 $), équité dimanche 99 772,01 $ (4 positions ouvertes, −225 $ latents ≈ −0,23 %).

| Paire | Ce qui s'est passé | Résultat |
|---|---|---|
| AUDCAD vente (sem. du 07/12) | stop remonté en gain, fermé mar. 15/12 23h20 Paris par l'écart de minuit (0,92874) ; objectif atteint 1h47 plus tard | **+542,78 $ = +0,54 % = +1,09 R** |
| BTCUSD vente @49 517 | fermée avec l'ancien compte (stop en gain 46 408) | ≈ +124 $ ≈ +0,12 % ≈ +0,62 R, **non vérifiable** (ancien compte inaccessible) |
| EURAUD achat | ancien BUY LIMIT 1,6710 sans doute déclenché le 16/12 sur l'ancien compte (non vérifiable) ; nouvel achat 0,20 @1,66399 jeu. 17/12 14h08 | en cours : **−177 $ ≈ −0,72 R** (prix 1,6503, plus bas de la semaine) |
| EURCHF achat | posé lun., perdu avec l'ancien compte, reposé jeu., déclenché ven. 08h31 @0,92877 | en cours : −60 $ ≈ −0,25 R (prix sur le dernier creux H4 0,92705) |
| GBPJPY vente (MT5 contre le rapport) | posée ven. 10h, déclenchée ven. 14h37 @206,851 | en cours : +30 $ ≈ +0,12 R |
| NZDJPY vente (MT5 contre le rapport) | posée ven. 10h03, déclenchée ven. 14h44 @86,598 | en cours : −11 $ ≈ −0,04 R |
| CADCHF achat (MT5 contre le rapport) | BUY LIMIT 0,5990 jamais touché, retiré ven. 20h42 | 0 |
| AUDJPY vente | posée lun., jamais touchée, retirée mer. (objectif atteint sans nous) | 0 |
| XAUUSD vente | posée lun. 3 755, perdue avec l'ancien compte, objectif atteint sans nous | 0 |
| USDCAD, CADJPY, AUDUSD, EURUSD, GBPUSD, USDCHF | en veille toute la semaine (règles devises, entrées trop loin) | 0 |

Leçons : (1) les trois ordres posés vendredi matin allaient contre notre propre règle « rien de nouveau le vendredi avant le week-end » : deux se sont déclenchés l'après-midi et sont restés ouverts pendant le week-end (avec stop). À trancher : garder la règle ou l'assouplir, mais ne plus la contourner sans le dire. (2) Deux objectifs atteints sans nous (AUDJPY, or) : les entrées proches limitent ce cas, elles ne l'empêchent pas. (3) Le seul résultat sûr de la semaine (AUDCAD) vient d'un stop rapproché fermé par l'écart de minuit : gagnant, mais 0,2 R laissé.

## Les plans (tous « en veille, à confirmer lundi », valables jusqu'au jeudi 24/12)
Équité de calcul 99 772 $ : 0,5 % ≈ 499 $, 0,25 % ≈ 249 $. Distances en ATR D1 (clôtures du 18/12) ; chances de déclenchement = même méthode que proba_declenchement.py (lundi 11h serveur → jeudi soir, achats inclus, semaines depuis 2019).

| Priorité | Paire | Sens | Ordre | Entrée (distance) | SL | TP1 / TP2 | Lot (risque) | Déclenchement avant jeudi soir | Structure / rapport | Posable lundi ? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | USDCAD | achat | BUY LIMIT | 1,4395 (0,31 ATR) | 1,4295 (100 pip, 1,32 ATR) | 1,4485 / 1,4530 (+0,90 R / +1,35 R) | 0,71 (0,50 %, 497 $) | 322 fois sur 412, soit 78 % (45 % lundi) | ACCORD (achat n°1), H4 en correction | **OUI** (1er pari USD et CAD) |
| 2 | AUDUSD | vente | SELL LIMIT | 0,6485 (0,42 ATR) | 0,6555 (70 pip, 1,23 ATR) | 0,6425 / 0,6390 (+0,86 R / +1,36 R) | 0,35 (0,25 %, 245 $) | 300 fois sur 412, soit 73 % (29 % lundi) | ACCORD (vente n°5), H4 en correction | **OUI** (2e USD, 2e AUD → 0,25 %) |
| veille | XAUUSD | vente | SELL LIMIT | 3 698 (0,40 ATR) | 3 840 (142 $, 1,39 ATR) | 3 620 / 3 560 (+0,55 R / +0,97 R) | 0,01 (0,14 %, 142 $) | 299 fois sur 411, soit 73 % (32 % lundi) | ACCORD (vente sur rebond) | non : 3e USD (règle 2) ; remplaçant d'AUDUSD seulement |
| veille | CADCHF | achat | BUY LIMIT | 0,6012 (0,40 ATR) | 0,5960 (52 pip) | 0,6038 / 0,6052 (+0,50 R / +0,77 R) | 0,41 (0,25 %) | 298 fois sur 412, soit 72 % | MT5 contre le rapport | non : règle 1 (USDCAD vend le CAD) |
| veille | AUDCAD | vente | SELL LIMIT | 0,9340 (0,39 ATR) | 0,9415 (75 pip) | 0,9280 / 0,9240 (+0,80 R / +1,33 R) | 0,47 (0,25 %) | 314 fois sur 412, soit 76 % | MT5 contre le rapport | non : règle 1 (CAD) + règle 2 (3e AUD) |
| veille | GBPUSD | vente | SELL LIMIT | 1,2798 (0,38 ATR) | 1,2895 (97 pip) | 1,2725 / 1,2660 (+0,75 R / +1,42 R) | 0,25 (0,24 %) | 312 fois sur 412, soit 76 % | MT5 contre le rapport | non : 3e USD (règle 2) |
| veille | NZDUSD | vente | SELL LIMIT | 0,5370 (0,38 ATR) | 0,5425 (55 pip) | 0,5312 / 0,5280 (+1,05 R / +1,64 R) | 0,45 (0,25 %) | 303 fois sur 412, soit 74 % | MT5 contre le rapport | non : 3e USD (règle 2) |
| veille | USDCHF | achat | BUY LIMIT | 0,8665 (0,39 ATR) | 0,8578 (87 pip) | 0,8735 / 0,8780 (+0,80 R / +1,32 R) | 0,24 (0,24 %) | 293 fois sur 412, soit 71 % | MT5 contre le rapport | non : 3e USD (règle 2) |
| veille | AUDJPY | vente | SELL LIMIT | 104,90 (0,40 ATR) | 106,05 (115 pip) | 104,00 / 103,50 (+0,78 R / +1,22 R) | 0,35 (0,25 %) | 316 fois sur 412, soit 77 % | ACCORD (vente n°2) | non : 3e yen et 3e AUD (règle 2) |
| veille | EURUSD | vente | SELL LIMIT | 1,0695 (0,42 ATR) | 1,0785 (90 pip) | 1,0625 / 1,0590 | 0,27 (0,24 %) | 280 fois sur 412, soit 68 % | MT5 contre le rapport | non : règle 1 (euro acheté 2 fois) |
| veille | CADJPY | vente | (aucun) | 112,45 calculé | 113,55 | 111,60 / 111,00 | — | — | **CONTRAIRE** (H4 baissier, D1 haussier) | non : aucun trade (règle du 11/12) + règle 2 |
| veille | BTCUSD | vente | (aucun) | retest 45 250 seulement après clôture H4 < 43 802 | 48 650 | 40 900 | 0,07 (0,24 %) | conditionnel | **CONTRAIRE** (H4 haussier depuis le 19/12, D1 baissier) | non : aucun trade |
| — | EURAUD | achat ouvert | position | 1,66399 | 1,6450 | 1,6965 | 0,20 (245 $) | — | ACCORD (achat n°3) | gérer : rien à faire ; −0,72 R |
| — | EURCHF | achat ouvert | position | 0,92877 | 0,9220 | 0,9335 | 0,31 (242 $) | — | hors liste, H4 sur son dernier creux | gérer : rien à faire ; −0,25 R |
| — | GBPJPY | vente ouverte | position | 206,851 | 208,45 | 205,00 | 0,25 (247 $) | — | MT5 PRIORITAIRE (vente) | gérer : rien à faire ; +0,12 R |
| — | NZDJPY | vente ouverte | position | 86,598 | 87,80 | 85,40 | 0,33 (245 $) | — | MT5 PRIORITAIRE (vente) | gérer : rien à faire ; −0,04 R |

**Ordres à poser lundi s'ils sont confirmés : 2** (USDCAD A à 0,5 %, AUDUSD A à 0,25 %) = 2 idées Magic Panel sur 3. Pas de 3e ordre possible sans casser une règle (toutes les autres idées touchent l'USD une 3e fois, le CAD dans les deux sens, l'euro ou le yen déjà pris deux fois).
Départage du 2e pari dollar (règle 2, chances de déclenchement avant jeudi soir depuis 2019) : AUDUSD 300 fois sur 412, soit 73 % (29 % lundi) = XAUUSD 299 fois sur 411, soit 73 % (32 % lundi) > NZDUSD 74 % / GBPUSD 76 % (MT5 contre le rapport, donc derrière les ACCORD) ; AUDUSD retenu : ACCORD (rang 5 du rapport, contre « conviction faible » pour l'or), meilleur rapport gain/risque (+0,86 R contre +0,55 R au TP1) et lot ajusté exactement à 0,25 % (l'or tombe à 0,14 %).

### Structure H4 et rapport (3 lignes par paire) — sortie complète dans `_risques/2026-12-20.md`
- **USDCAD** : creux et sommets montants (HL 1,43295 → HH 1,44923), BOS haussier du 14/12, correction de 51 % ; CONCORDANT en correction ; BUY LIMIT 1,4395 au-dessus du creux 1,43295.
- **AUDUSD** : sommets et creux descendants (LH 0,66121 → LL 0,63752), BOS baissier du 10/12, correction de 44 % ; CONCORDANT en correction ; SELL LIMIT 0,6485, SL au-dessus du PWH 0,65317 (le sommet structurel est à 2,65 ATR).
- **XAUUSD** : BOS baissier H4 du 16/12, D1 baissier (BOS 16/11), correction de 79 % ; CONCORDANT ; en veille (règle 2).
- **CADCHF / USDCHF / GBPUSD / NZDUSD / AUDCAD / EURUSD** : H4 et D1 d'accord contre le rapport → MT5 PRIORITAIRE ; tous en veille (règles 1 ou 2).
- **AUDJPY** : CONCORDANT (vente n°2), bloqué par la règle 2 (yen acheté 2 fois).
- **CADJPY / BTCUSD** : H4 et D1 pas d'accord → aucun trade.
- **Positions** : aucune structure H4 retournée contre une position. À surveiller : EURCHF (prix sur le dernier creux H4 0,92705) et EURAUD (39 pip au-dessus du dernier creux H4 1,64640, le SL 1,6450 est juste dessous).

## Contrôle rapport contre H4 et D1 (structure_h4.py du 20/12, bougies de vendredi incluses)
| Paire | Rapport 14/12 | H4 (dernière cassure) | D1 (dernière cassure) | Verdict |
|---|---|---|---|---|
| USDCAD | achat n°1 | hausse (BOS 14/12) | hausse (BOS 10/12) | ACCORD — plan A posable (priorité 1) |
| AUDJPY | vente n°2 | baisse (BOS 11/12) | baisse (BOS 15/12) | ACCORD — en veille (règle 2 : 3e yen, 3e AUD) |
| EURAUD | achat n°3 | hausse (CHoCH 11/12) | hausse (BOS 15/12) | ACCORD — position ouverte |
| CADJPY | vente n°4 | baisse (CHoCH 10/12) | hausse (CHoCH 02/11) | H4/D1 pas d'accord — aucun trade |
| AUDUSD | vente n°5 | baisse (BOS 10/12) | baisse (BOS 10/12) | ACCORD — plan A posable (priorité 2) |
| XAUUSD | vente sur rebond | baisse (BOS 16/12) | baisse (BOS 16/11) | ACCORD — en veille (règle 2) |
| BTCUSD | baissier sous 53 000 | hausse (CHoCH 19/12) | baisse (BOS 04/12) | H4/D1 pas d'accord — aucun trade |
| EURCHF | non cité | hausse (BOS 16/12) | hausse (CHoCH 08/12) | hors liste — position ouverte |
| GBPJPY | à éviter | baisse (CHoCH 14/12) | baisse (BOS 16/12) | MT5 PRIORITAIRE (vente) — position ouverte |
| NZDJPY | à éviter | baisse (BOS 16/12) | baisse (BOS 16/12) | MT5 PRIORITAIRE (vente) — position ouverte |
| USDJPY | à éviter | hausse (BOS 14/12) | hausse (BOS 01/12) | MT5 PRIORITAIRE (achat) — interdit (règle 1 : yen acheté) |
| EURUSD | à éviter | baisse (BOS 14/12) | baisse (BOS 11/11) | MT5 PRIORITAIRE (vente) — interdit (règle 1 : euro acheté) |
| GBPUSD | à éviter | baisse (BOS 10/12) | baisse (BOS 19/11) | MT5 PRIORITAIRE (vente) — en veille (règle 2) |
| EURGBP | à éviter | baisse (CHoCH 18/12) | baisse (CHoCH 12/10) | MT5 PRIORITAIRE (vente) — nouveau depuis vendredi ; interdit (règle 1 : euro acheté) |
| USDCHF | à éviter | hausse (BOS 14/12) | hausse (BOS 14/12) | MT5 PRIORITAIRE (achat) — en veille (règle 2) |
| NZDUSD | à éviter | baisse (BOS 15/12) | baisse (BOS 14/12) | MT5 PRIORITAIRE (vente) — en veille (règle 2) |
| AUDNZD | à éviter | baisse (CHoCH 11/12) | baisse (BOS 15/12) | MT5 PRIORITAIRE (vente) — interdit (règle 1 : NZD vendu via NZDJPY) |
| AUDCAD | à éviter | baisse (BOS 14/12) | baisse (BOS 14/12) | MT5 PRIORITAIRE (vente) — en veille (règle 1 avec USDCAD) |
| CADCHF | à éviter | hausse (BOS 15/12) | hausse (BOS 01/12) | MT5 PRIORITAIRE (achat) — en veille (règle 1 avec USDCAD) |
| EURJPY | à éviter | baisse (CHoCH 16/12) | baisse (BOS 16/12) | MT5 PRIORITAIRE (vente) — interdit (règle 1 : euro ; règle 2 : yen) |

## Rapport | MT5 | accord (paires des plans)
| Paire | Rapport du 14/12 | MT5 (H4 / D1 / MM H4-D1 / force 20 j) | Saison 18 → 31/12 (MT5) | Verdict |
|---|---|---|---|---|
| USDCAD | achat n°1 | hausse / hausse / 3-4 hausse / USD 1er, CAD 2e | hausse 9 fois sur 26, soit 35 % | **ACCORD** (saison et pétrole contre) |
| AUDUSD | vente n°5 | baisse / baisse / 3-4 baisse / AUD 5e, USD 1er | hausse 19 fois sur 26, soit 73 % | **ACCORD** (saison contre) |
| XAUUSD | vente sur rebond | baisse / baisse / 3-4 baisse | hausse 15 fois sur 22, soit 68 % | ACCORD (saison contre) |
| AUDJPY | vente n°2 | baisse / baisse / 3-4 baisse | hausse 22 fois sur 26, soit 85 % | ACCORD (saison très contre) |
| CADJPY | vente n°4 | baisse / hausse / mixte | hausse 13 fois sur 19, soit 68 % | CONTRAIRE |

Saison : clôture du 18/12 → clôture du 31/12 de chaque année disponible dans MT5. Écrit, pas un filtre (non testé comme règle).

## Vérification du classement sur MT5
Pas de nouveau rapport : aucun reclassement à vérifier ce soir (à faire lundi si une devise bouge de 3 places ou 3 points). Rappel du 14/12 : le CAD (7e du rapport) reste 2e sur 20 jours dans MT5 et monte sur 5 jours (+0,42 %) avec le pétrole (+5,56 %) : le déclassement du CAD n'est confirmé que contre l'USD.

## Règles devises (si USDCAD A et AUDUSD A se déclenchent, avec les 4 positions ouvertes)
| Devise | Achetée | Vendue | Risque | État |
|---|---|---|---|---|
| USD | 2 (USDCAD 497 $ + AUDUSD 245 $) | 0 | 742 $ | OK, maximum de paris atteint (règle 2) ; **8 $ sous la limite de 750 $** (règle 3) |
| CAD | 0 | 1 (USDCAD 497 $) | 497 $ | OK |
| AUD | 0 | 2 (EURAUD 245 $ + AUDUSD 245 $) | 490 $ | OK, maximum atteint |
| EUR | 2 (EURAUD + EURCHF) | 0 | 487 $ | OK, maximum atteint |
| JPY | 2 (GBPJPY + NZDJPY) | 0 | 492 $ | OK, maximum atteint |
| CHF | 0 | 1 (EURCHF) | 241 $ | OK |
| GBP | 0 | 1 (GBPJPY) | 247 $ | OK |
| NZD | 0 | 1 (NZDJPY) | 245 $ | OK |
Total : 979 $ (positions) + 497 $ + 245 $ = **1 721 $ ≈ 1,72 %** (≤ 2 000 $, règle 4). Règle 1 respectée (aucune devise dans les deux sens). `controle_devises.py` ce soir (MT5) : 4 positions (EURAUD, EURCHF, GBPJPY, NZDJPY), aucun ordre en attente, 979 $ = 0,98 % ; garde-fou illisible le dimanche (pas de référence du jour).
Si GBPJPY ou NZDJPY se ferme : AUDJPY reste bloqué (3e AUD). Si EURAUD se ferme : l'AUD libère une place (AUDJPY possible à 0,25 % si le yen a aussi une place).

## Force des devises (force_devises.py corrigé, clôtures D1 jusqu'au 18/12)
USD +2,23 % (1er) > CAD +1,67 % > JPY −0,08 % > NZD −0,17 % > AUD −0,48 % > GBP −0,53 % > EUR −0,95 % > CHF −1,68 % (8e) sur 20 jours. USDCAD : le plus fort contre le 2e (petit écart) ; AUDUSD : dans le sens du classement. Carte de contexte (test du 30/10 : aucun avantage).

## COT (deux caches rafraîchis ce soir ; rapport CFTC publié le 18/12, daté 16/12 dans les caches)
Fonds à levier, net (variation depuis le 08/12) : EUR −79 224 (+2 356) ; GBP +5 188 (−1 956) ; AUD +20 437 (+11 709) ; JPY −27 749 (**−27 105**) ; CAD −57 168 (+301) ; NZD −21 662 (+552) ; CHF −12 750 (−996) ; USD +1 386 (+5 166) ; BTC −2 942 (−254).
Legacy — Foule (gros spéculateurs) : CAD −126 089 (−21 058), AUD −88 451 (+7 371), EUR −80 294, NZD −45 911 (+6 158), CHF −20 840, GBP −10 105, JPY +4 824 (**−35 733**), USD +17 617 (+5 871), BTC −1 075. Sages (commerciaux) : CAD +134 058, AUD +88 921, NZD +49 250, EUR +42 462, CHF +30 499, GBP +27 160, USD −19 526. COT Index : USD « vente forte » (Sages 12,6 / Foule 87,4) ; extrême NZDUSD « ACHAT FORT » (signal dont le bilan réel est mauvais : 4 semaines après, bon sens 37 % des 112 cas). Une ligne datée 14/12 dans les caches ne correspond à aucune publication régulière : non utilisée. Contexte, pas un signal (nos tests COT : aucun avantage fiable).

## Scan des 3 screeners (scan_confluences.py, ce soir)
USDCAD : MM D1 4/4 + MM H4 3/4 hausse. AUDUSD : MM D1 4/4 + MM H4 3/4 baisse. XAUUSD : MM baisse + QML H1 vente « TP1 atteint ». CADCHF : MM 4/4 + 4/4 hausse. NZDJPY (position) : QML H4 vente « dans la zone », QML H1 vente déclenchée. GBPJPY (position) : QML H1 vente TP1. EURAUD (position) : QML H4 achat 1,64653 « éviter » (stop trop court) et 1,64082 « OK ». EURCHF (position) : QML H4 vente 0,93243 (attente, contre la position). Doubles D1 : double sommet EURNZD (0 j), double creux GBPCHF (8 j). BTCUSD : QML H4 vente 48 139 (attente).

## Profil de semaine (weekly_profile_ref.py --niveaux, semaine terminée)
USDCAD Rallye lundi [H] (PWH 1,44923, PWL 1,43636, milieu 1,44280) ; AUDUSD Chute lundi [B] (PWH 0,65317 = notre invalidation) ; XAUUSD Chute lundi [B] (PWH 3 747,47) ; EURAUD Midweek mercredi [B] (PWL 1,65008 = clôture) ; EURCHF Midweek [B] (PWL 0,92704 = clôture) ; GBPJPY Chute lundi [B] (milieu 207,128) ; NZDJPY Chute lundi [B] (PWH 87,021) ; BTCUSD Chute lundi [B] (milieu 45 250 = retest du plan). Carte de contexte.

## Contexte DXY / or / US500 / pétrole / bitcoin (clôtures du 18/12)
DXY 106,44 (+0,89 % sur 5 j, +2,47 % sur 20 j, MM D1/H4 4/4 en hausse) : **clôture au-dessus de 106,00 = signal du rapport « prolongation de la hausse »**. Or 3 657,1 (−1,97 % sur 5 j). US500 7 305,2 (+3,20 % sur 5 j) : **au-dessus de 7 300**, moitié du signal « retour du risk-on » du rapport (avec VIX < 20 : couper les ventes d'AUDJPY et de CADJPY) — VIX à vérifier lundi. Pétrole USOIL 81,40 (+5,56 % sur 5 j) : soutien du CAD, cité par le rapport comme invalidation possible d'USDCAD (« rebond durable du pétrole »). Bitcoin 47 249 (samedi), entre 45 000 et 53 000 $ = « pas de signal ».

## Surveillance des désaccords : bilan final de la semaine du 14/12 (clôtures de vendredi)
Le registre avait été rempli vendredi à 10h avec les prix du moment ; corrigé ce soir avec les clôtures (règle E : « après la clôture la plus proche possible »). Avant → après : USDCHF neutre → MT5, CADCHF neutre → MT5, AUDCAD neutre → MT5, USDCAD RAPPORT → neutre (+0,46 ATR), CADJPY RAPPORT → neutre (+0,26 ATR) ; inchangés : EURUSD MT5, GBPUSD MT5, NZDUSD MT5, AUDUSD RAPPORT, USDJPY neutre, EURAUD neutre.
Semaine du 14/12 : MT5 6 fois, rapport 1 fois, neutre 4 fois sur 11. **Registre cumulé : 18 désaccords, MT5 7, rapport 3, neutre 8.** Il faut 20 à 30 désaccords avant de conclure. Trades « MT5 contre le rapport » fermés : 0 sur 20 (GBPJPY et NZDJPY en cours).

## Annonces de la semaine (heure de Paris ; serveur = Paris + 1 h)
- **Lun. 21/12 10h00** : nouveau rapport + confirmation. Rien n'est posé avant. Aucune annonce forte lundi.
- Mar. 22/12 16h00 : confiance des consommateurs (Conference Board), moyen pour le dollar. Rapport du 14/12 : trades en dollar à fermer d'ici ce soir-là (à revoir lundi).
- **Mer. 23/12 14h30** : PCE core + PIB T3 final américains, PIB canadien d'octobre — FORT pour l'USD et le CAD : aucun nouvel ordre USD, CAD ou or de 13h30 à 14h30 (règle 7).
- **Jeu. 24/12 02h05** : discours d'Ueda (BoJ), fort pour le yen (GBPJPY, NZDJPY).
- **Jeu. 24/12** : veille de Noël, séance raccourcie ; retirer tout ordre non déclenché avant 17h00 Paris ; décider des positions avant les fêtes.
- Ven. 25/12 : Noël, marchés fermés.
(Source : flux ForexFactory via news_calendar.py ; le calendrier du rapport de lundi fait foi.)

## Regardées et NON retenues
- **XAUUSD vente** (ACCORD) : 3e dollar (règle 2) ; remplaçant d'AUDUSD seulement.
- **AUDJPY vente** (ACCORD, n°2) : yen acheté 2 fois (GBPJPY, NZDJPY) et 3e AUD (règle 2) ; saison très contraire (22 hausses sur 26).
- **CADJPY vente** (n°4) : H4 et D1 pas d'accord (règle du 11/12).
- **GBPUSD, NZDUSD, USDCHF** (MT5 prioritaire) : 3e dollar (règle 2).
- **CADCHF achat, AUDCAD vente** (MT5 prioritaire) : CAD dans les deux sens avec USDCAD A (règle 1). Scénario « hors dollar » possible si lundi le rapport retire USDCAD : CADCHF A + AUDCAD A (CAD acheté 2 fois, 0,25 % chacun ; AUDCAD = 2e AUD avec EURAUD, donc sans AUDUSD).
- **EURUSD, EURGBP, EURJPY ventes ; USDJPY achat ; AUDNZD vente** : règle 1 (euro et yen déjà pris dans l'autre sens, NZD vendu).

## Fichiers
plan_actif.json : USDCAD v20, AUDUSD v16, XAUUSD v39, CADCHF v6, AUDCAD v16, GBPUSD v7, NZDUSD v1 (nouveau dossier suivi), USDCHF v3, BTCUSD v18, AUDJPY v15, CADJPY v14, EURUSD v34 (anciens archivés en plan_v<N>_2026-12-20_fin.json) ; positions : GBPJPY v6 et NZDJPY v7 (passés en « déclenché », le fichier disait encore « en_attente »), EURAUD v7, EURCHF v11 (validité prolongée au 24/12). Tous lus par suivi_plan.py. Notes `journal/<PAIRE>/2026-12-20.md` ; PDF « Analyse <PAIRE> D1 2026-12-20.pdf » dans Magic Panel (MT5) (12 paires) ; un chapitre ajouté à chacun des 12 contes (sauvegardes .bak_2026-12-20).
