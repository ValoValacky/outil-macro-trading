# Plans de la semaine du 14/12 au 18/12/2026 — préparés le dimanche 13/12 vers 16h30 Paris (17h30 serveur)

**Rien n'est posé ce soir** (ouverture 23h Paris : écarts de prix et spreads énormes). Tous les nouveaux plans sont `en_veille`, « À CONFIRMER LUNDI » : le suivi de 10h les confirme, les modifie ou les annule après le nouveau rapport fondamental, et seulement là les ordres se posent.

Carte de contexte, pas un signal : nos tests n'ont trouvé aucun avantage mécanique dans ces signaux. La structure H4 est un contrôle de cohérence (robot structure BOS/CHoCH audité le 19/11 : aucun avantage). La règle « MT5 prioritaire » (11/12) augmente le nombre de trades, elle ne les rend pas plus sûrs : rien ne prouve que MT5 a plus souvent raison que le rapport (registre au 11/12 : 7 désaccords, rapport 2 fois, MT5 1 fois, neutre 4 fois).

Rapport lu en entier : `Rapports fondamentaux Forex/Rapport fondamental Forex - semaine du 7 decembre 2026.pdf` (semaine qui se termine ; le nouveau arrive lundi). Laissé dans le dossier (c'est le suivi de lundi qui l'archive). **Le rapport de lundi peut tout changer.**
Prix de référence : clôtures D1 du vendredi 11/12 (bitcoin : clôture du samedi 12/12, bougie de dimanche ignorée).

## Bilan de la semaine du 07/12 au 11/12 (compte 1515470133, USD)
Solde 100 042,62 $, équité 100 172,18 $ dimanche (2 positions ouvertes). Résultat réalisé de la semaine, frais compris : **+45 $ ≈ +0,05 %**, mais **−0,59 R** au total (3 trades fermés : 1 gagnant à 0,5 % de risque, 2 perdants plus petits).

| Paire | Ce qui s'est passé | Résultat |
|---|---|---|
| EURCHF achat 0,40 @0,9272 | posé mer. 09/12, déclenché jeu. 10/12 06h30 Paris, objectif 0,9330 touché jeu. 11h22 (sortie 0,93298) | **+265 $ = +0,27 % = +0,54 R** |
| CADJPY achat 0,44 @112,649 | déclenché lun. 07/12 16h54 ; H4 retourné jeu. 10/12 (CHoCH baissier) ; fermé à la main ven. 11/12 18h38 Paris à 112,242 | **−113 $ = −0,11 % = −0,46 R** |
| XAUUSD vente 0,01 @3 715,1 (semaine du 30/11) | fermée à la main mer. 09/12 21h47 Paris à 3 821,64 (moins de 2 h après la Fed) | **−108 $ = −0,11 % = −0,67 R** |
| AUDCAD vente 0,71 @0,94047 | déclenchée mer. 09/12 15h45 (BoC) ; gardée le week-end, SL 0,9505, TP 0,9265 | en cours : +101 $ ≈ +0,20 R |
| BTCUSD vente 0,04 @49 517 | déclenchée mer. 09/12 13h42 ; gardée le week-end, SL 54 500, TP 41 100 | en cours : +59 $ ≈ +0,30 R (dimanche) |
| EURUSD, GBPUSD, AUDUSD ventes | en veille toute la semaine (rapport « à éviter ») ; les trois auraient touché leur TP1 | 0 (manque à gagner → règle MT5 prioritaire du 11/12) |

Leçons : (1) 4 ordres posés, 4 déclenchés : les entrées proches (règle du 03/12) font bien leur travail de déclenchement ; (2) les deux pertes viennent de positions gardées alors que la structure H4 s'était retournée (or le 03/12, CADJPY le 10/12) : le signalement a été fait, la décision reste la tienne ; (3) le résultat en % est positif seulement parce que le gagnant pesait 0,5 % et les perdants moins : en R, la semaine est négative.

## Les plans (tous « en veille, à confirmer lundi », valides jusqu'au vendredi 18/12)
Équité de calcul 100 172 $ : 0,25 % ≈ 250 $. Distances en ATR D1 de structure_h4.py ; chances de déclenchement = même méthode que proba_declenchement.py (lundi 11h serveur → vendredi soir), achats inclus.

| Priorité | Paire | Sens | Ordre | Entrée (distance) | SL | TP1 / TP2 | Lot (risque) | Déclenchement avant vendredi (depuis 2019) | Structure H4 / rapport | Posable lundi ? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CADCHF | achat | BUY LIMIT | 0,5985 (0,30 ATR) | 0,5930 (55 pip, 1,30 ATR) | 0,6050 / 0,6085 (+1,18 R / +1,82 R) | 0,39 (0,25 %, 249 $) | 338 fois sur 411, soit 82 % (47 % lundi) | CONCORDANT en correction (achat n°1) | **OUI** (2e CAD acheté → 0,25 %) |
| 2 | EURCHF | achat | BUY LIMIT | 0,9280 (0,39 ATR) | 0,9210 (70 pip, 1,27 ATR) | 0,9335 / 0,9365 (+0,79 R / +1,21 R) | 0,31 (0,25 %, 252 $) | 297 fois sur 411, soit 72 % (33 % lundi) | CONCORDANT en correction (achat n°4) | **OUI** (2e CHF vendu → 0,25 %) |
| 3 | GBPUSD | vente | SELL LIMIT | 1,2945 (0,39 ATR) | 1,3070 (125 pip, 1,62 ATR) | 1,2860 / 1,2800 (+0,68 R / +1,16 R) | 0,20 (0,25 %, 250 $) | 317 fois sur 411, soit 77 % (40 % lundi) | **MT5 contre le rapport** (« à éviter », H4+D1 baissiers) | **OUI** (2e USD acheté avec BTCUSD) |
| veille | XAUUSD | vente | SELL LIMIT | 3 775 (0,38 ATR) | 3 920 (145 $, 1,23 ATR) | 3 650 / 3 590 (+0,86 R / +1,28 R) | 0,01 (0,14 %, 145 $) | 315 fois sur 410, soit 77 % (32 % lundi) | MT5 contre le rapport (rapport : achat) | non : 3e USD (règle 2) ; remplaçant de GBPUSD seulement |
| veille | EURUSD | vente | SELL LIMIT | 1,0810 (0,39 ATR) | 1,0905 (95 pip) | 1,0760 / 1,0700 | 0,26 (0,25 %) | 307 fois sur 411, soit 75 % | MT5 contre le rapport | non : règle 1 (EUR acheté via EURCHF) + règle 2 |
| veille | AUDUSD | vente | SELL LIMIT | 0,6545 (0,38 ATR) | 0,6620 (75 pip) | 0,6490 / 0,6440 | 0,33 (0,25 %) | 318 fois sur 411, soit 77 % | MT5 contre le rapport | non : 3e USD (règle 2) |
| veille | USDCHF | achat | BUY LIMIT | 0,8605 (0,30 ATR) | 0,8505 (100 pip) | 0,8655 / 0,8700 | 0,22 (0,25 %) | 333 fois sur 411, soit 81 % | CONCORDANT en impulsion (achat n°3) | non : horizon du rapport (« sortie avant le 15/12 ») + 3e CHF vendu et 3e USD (règle 2) |
| veille | CADJPY | achat | (aucun) | seulement après clôture H4 > 113,44 | — | — | — | — | **CONTRAIRE** (H4 baissier, D1 haussier) | non : aucun trade (règle du 11/12) ; et 3e CAD |
| — | AUDCAD | vente ouverte | position | 0,94047 | 0,9505 | 0,9265 | 0,71 (495 $) | — | CONCORDANT (vente n°2) | gérer : rien à faire |
| — | BTCUSD | vente ouverte | position | 49 517 | 54 500 | 41 100 | 0,04 (199 $) | — | CONCORDANT (sous 52 000) | gérer : rien à faire |

**Ordres à poser lundi s'ils sont confirmés : 3** (CADCHF A, EURCHF A, GBPUSD A) = 3 idées Magic Panel sur 3 (pas de 4e possible le même jour). Les trois sont au bouton **0,25 %**.
Départage du 2e pari dollar (règle 2, chances de déclenchement depuis 2019) : GBPUSD 77 % (40 % lundi) ≈ XAUUSD 77 % (32 % lundi) ≈ AUDUSD 77 % > EURUSD 75 % > NZDUSD 74 % ≈ USDJPY 74 %. GBPUSD retenu (plus souvent servi dès lundi, pas de conflit avec l'AUD déjà vendu ni avec l'euro acheté). L'or peut le remplacer si tu préfères, jamais s'y ajouter.

### Structure H4 et rapport (3 lignes par paire) — sortie complète dans `_risques/2026-12-13.md`
- **CADCHF** : creux montants 0,58110 → 0,59545, BOS haussier du 01/12, correction de 78 % ; CONCORDANT en correction ; BUY LIMIT 0,5985 au-dessus du creux 0,59545.
- **EURCHF** : creux montants 0,91727 → 0,92643, CHoCH haussier du 07/12, correction de 92 % ; CONCORDANT en correction ; BUY LIMIT 0,9280 au-dessus du creux 0,92643.
- **GBPUSD** : BOS baissier du 10/12 sous 1,29710, D1 baissier depuis le 19/11 ; MT5 PRIORITAIRE (vente) ; SELL LIMIT 1,2945, SL au-dessus du sommet 1,30535.
- **XAUUSD** : CHoCH baissier H4 le 10/12 sous 3 717,63, D1 baissier (BOS 16/11) ; MT5 PRIORITAIRE (vente) contre le rapport acheteur ; en veille (règle 2).
- **EURUSD / AUDUSD** : BOS baissiers du 10/12 en H4, D1 baissiers ; MT5 PRIORITAIRE (vente) ; en veille (règles 1 et 2).
- **USDCHF** : BOS haussier du 10/12, D1 haussier ; CONCORDANT en impulsion ; en veille (horizon + règle 2).
- **CADJPY** : CHoCH baissier H4 le 10/12, D1 haussier : **CONTRAIRE**, aucun trade.
- **AUDCAD / BTCUSD** (positions) : H4 et D1 toujours baissiers, dans le sens des positions.

## Rapport | MT5 | accord (paires du rapport et paires « à éviter »)
| Paire | Rapport du 07/12 | MT5 (H4 / D1 / MM H4-D1 / force 20 j) | Saison de décembre (MT5) | Verdict |
|---|---|---|---|---|
| CADCHF | achat n°1 | hausse / hausse / 4-4 hausse / CAD 2e, CHF 6e | hausse 9 fois sur 25, soit 36 % | **ACCORD** |
| AUDCAD | vente n°2 | baisse / baisse / 4-3 baisse / AUD 8e, CAD 2e | hausse 15 fois sur 26, soit 58 % | **ACCORD** (position ouverte) |
| USDCHF | achat n°3 (avant le 15/12) | hausse / hausse / 4-4 hausse | hausse 9 fois sur 26, soit 35 % | ACCORD, mais horizon échu + règle 2 |
| EURCHF | achat n°4 | hausse / hausse / 4 hausse - 2 | hausse 10 fois sur 26, soit 38 % | **ACCORD** |
| CADJPY | achat n°5 | baisse / hausse / −3 / −3 | hausse 11 fois sur 19, soit 58 % | **CONTRAIRE** (H4 ≠ D1) |
| XAUUSD | achat sur repli | baisse / baisse / +2 / −3 | hausse 13 fois sur 22, soit 59 % | MT5 PRIORITAIRE (vente) |
| BTCUSD | baissier sous 52 000 | baisse / baisse | — | **ACCORD** (position ouverte) |
| EURUSD | à éviter | baisse / baisse / 4-4 baisse | hausse 18 fois sur 26, soit 69 % (rapport : 68 %) | MT5 PRIORITAIRE (vente) |
| GBPUSD | à éviter | baisse / baisse / 4-4 baisse | hausse 14 fois sur 26, soit 54 % | MT5 PRIORITAIRE (vente) |
| AUDUSD | à éviter | baisse / baisse / 4-4 baisse | hausse 14 fois sur 26, soit 54 % | MT5 PRIORITAIRE (vente) |
| NZDUSD | à éviter | baisse / baisse / −3 / −4 | hausse 19 fois sur 26, soit 73 % (rapport : 72 %) | MT5 PRIORITAIRE (vente) — non retenu (règle 2) |
| USDJPY | à éviter | hausse / hausse / 4 / 3 | hausse 13 fois sur 26, soit 50 % | MT5 PRIORITAIRE (achat) — non retenu (règle 2, risque d'intervention) |
| USDCAD | à éviter | hausse / hausse / 3 / 4 | — | MT5 PRIORITAIRE (achat) — **interdit** (règle 1 : CAD déjà acheté) |

Saison : variation du 30/11 au 31/12 de chaque année disponible dans MT5 (≈ 2000-2025 selon la paire). La saisonnalité de décembre va **contre** nos deux achats contre le franc : c'est écrit, ce n'est pas un filtre (non testé comme règle).

## Règles devises (si CADCHF A, EURCHF A et GBPUSD A se déclenchent, avec les 2 positions ouvertes)
| Devise | Achetée | Vendue | Risque | État |
|---|---|---|---|---|
| USD | 2 (BTCUSD 199 $ + GBPUSD 250 $) | 0 | 449 $ | OK, maximum de paris atteint (règle 2) |
| CAD | 2 (AUDCAD 495 $ + CADCHF 249 $) | 0 | 744 $ | OK, **6 $ sous la limite de 750 $** (règle 3) |
| CHF | 0 | 2 (CADCHF 249 $ + EURCHF 252 $) | 501 $ | OK, maximum de paris atteint |
| EUR | 1 (252 $) | 0 | 252 $ | OK |
| GBP | 0 | 1 (250 $) | 250 $ | OK |
| AUD | 0 | 1 (495 $) | 495 $ | OK |
| BTC | 0 | 1 (199 $) | 199 $ | OK |
Total 694 + 249 + 252 + 250 = **1 445 $ ≈ 1,44 %** (≤ 2 000 $). Règle 1 respectée (aucune devise dans les deux sens). `controle_devises.py` ce soir (MT5) : 2 positions (AUDCAD, BTCUSD), aucun ordre en attente, 694 $ = 0,69 % ; garde-fou illisible le dimanche (pas de référence du jour).
Si AUDCAD est fermé avant lundi : CADCHF peut passer à 0,5 % (CAD 1er pari).

## Force des devises (force_devises.py, MT5 ; l'outil s'arrête à la clôture du 10/12)
USD +2,70 % (1er) > CAD +1,56 % > JPY +1,43 % > GBP −0,16 % > EUR −0,35 % > CHF −1,32 % > NZD −1,33 % > AUD −2,53 % (8e) sur 20 jours. Nos trois plans vont dans le sens du classement (CAD > CHF, EUR > CHF de peu, USD > GBP). Carte de contexte (test du 30/10 : aucun avantage).

## COT (deux caches rafraîchis ce soir : COT et COT_LW, positions du mardi 08/12 publiées vendredi)
Fonds à levier, net (variation sur une semaine) : EUR −81 580 (−18 879) ; GBP +7 144 (−13 549) ; AUD +8 728 (−893) ; JPY −644 (**+24 868**) ; CAD −57 469 (+6 887) ; NZD −22 214 (−3 207) ; CHF −11 754 (+301) ; USD −3 780 (−2 234) ; BTC −2 688 (−1 820).
Legacy — Foule (gros spéculateurs) : AUD −95 822 (**+71 559 : gros rachat**), CAD −105 031 (−39 936), CHF −20 487 (−12 235), EUR −82 516 (+12 578), GBP −10 735 (+25 280), JPY +40 557 (−50 058), NZD −52 069, USD +11 746, BTC −226 (−3 182). Sages (commerciaux) : CAD +113 805, AUD +95 038, EUR +57 908, CHF +34 071. Divergence extrême signalée par l'outil : NZD (Sages 88,3 / Foule 13,7). Contexte, pas un signal (nos tests COT : aucun avantage fiable).

## Scan des 3 screeners (scan_confluences.py, ce soir)
CADCHF : MM D1 4/4 + MM H4 4/4 en hausse + **double creux D1 actif** (cou 0,59299, cible 0,60552). EURCHF : MM H4 4/4 hausse + QML H1 achat 0,92861 (TP1 déjà touché, « OK calme »). GBPUSD, EURUSD, AUDUSD : MM D1 et H4 4/4 en baisse. XAUUSD : MM D1 3/4 baisse + QML H1 vente 3 802,81 (attente). AUDCAD : MM baisse + QML H1 vente 0,93932. CADJPY : MM D1 et H4 3/4 baisse, QML achat « éviter ». BTCUSD : QML H1 achat déclenché (prudence), MM D1 3/4 baisse. NZDUSD : QML H4 vente 0,54079 dans la zone.

## Profil de semaine (weekly_profile_ref.py --niveaux, semaine terminée)
CADCHF Jeudi [H] (PWH 0,60130, PWL 0,59545, milieu 0,59837 = notre entrée) ; EURCHF Rallye lundi [H] (milieu 0,92708) ; GBPUSD Midweek mercredi [B] (PWH 1,30627 derrière notre SL) ; XAUUSD Midweek mercredi [B] ; EURUSD Jeudi [B] ; AUDUSD Midweek [B] ; AUDCAD Creux vendredi [H] ; BTCUSD Rallye lundi [H] ; CADJPY Midweek [B]. Carte de contexte.

## Contexte DXY / or / US500 / bitcoin (clôtures du 11/12)
DXY 105,49 (+0,53 % sur 5 j, +2,01 % sur 20 j, MM D1/H4 4/4 en hausse, plus haut 105,76 jeudi : au-dessus du seuil 105,25 du rapport = « régime dollar fort prolongé »). Or 3 730 (−1,58 % sur 5 j). US500 7 078,5 (−2,83 % sur 5 j, −6,11 % sur 20 j, **sous 7 200** = seuil de « vrai risk-off » du rapport, avec le VIX à vérifier lundi). Bitcoin 48 025 (samedi), sous 52 000 (prix réalisé), au-dessus de 41 000 (pas de signal de contagion).

## Regardées et NON retenues
- **NZDUSD vente** (MT5 prioritaire, QML H4 dans la zone, 74 %) : 3e dollar (règle 2) et saison très favorable au NZD (19 décembres sur 26).
- **USDJPY achat** (MT5 prioritaire) : 3e dollar, risque d'intervention au-dessus de 161 (prix 161,40), BoJ vendredi 18/12.
- **USDCAD achat** (MT5 prioritaire) : interdit, règle 1 (CAD déjà acheté via AUDCAD).
- **AUDCHF / GBPCHF / NZDCHF** (achats de franc « cohérents » selon le rapport) : le franc est déjà vendu 2 fois (règle 2).

## Annonces de la semaine (heure de Paris ; serveur = Paris + 1 h)
- **Lun. 14/12 00h50** : Tankan T4 (Japon), moyen.
- **Lun. 14/12 10h00** : nouveau rapport + confirmation. Rien n'est posé avant.
- **Jeu. 17/12 13h00*** : Banque d'Angleterre (hausse ≈ 83 %) — GBPUSD : aucun nouvel ordre de 12h00 à 13h00.
- **Jeu. 17/12 14h15*** : BCE (hausse ≈ 93-96 %), conférence 14h45* — EURCHF : aucun nouvel ordre de 13h15 à 14h15.
- **Ven. 18/12 ≈ 04h00*** : Banque du Japon (hausse à 1,50 % annoncée par Kyodo ; heure non fixée).
- **Ven. 18/12** : retirer tout ordre non déclenché avant 20h30 (bitcoin compris).
- Saison : le rapport du 07/12 signale les séances du 17 au 22 décembre comme défavorables au dollar en moyenne.
(* heure habituelle ; le reste du calendrier, notamment américain, arrive avec le rapport de lundi.)

## Fichiers
plan_actif.json : CADCHF v1 (nouveau), EURCHF v5, GBPUSD v5, XAUUSD v35, EURUSD v32, AUDUSD v14, USDCHF v1 (nouveau), CADJPY v12, AUDCAD v12, BTCUSD v14 (anciens archivés en plan_v<N>_2026-12-13_fin.json, tous lus par suivi_plan.py) ; notes `journal/<PAIRE>/2026-12-13.md` ; PDF « Analyse <PAIRE> D1 2026-12-13.pdf » dans Magic Panel (MT5) ; chapitres ajoutés aux contes (2 contes nouveaux : CADCHF « Le Huard et le Franc », USDCHF « Le Billet Vert et le Franc »).

## Ajout du dimanche soir : lecture de l'indicateur DoubleTopBottom D1 (captures de l'utilisatrice)
- **CADCHF** : double creux D1 actif (cou 0,59299, cible 0,60552, +63 % du chemin fait, R:R 0,2 mesuré jusqu'à l'invalidation du motif 0,5791). Ancien motif du 28/10 : cible 0,60270, pas encore atteinte (plus haut 0,6013). Même sens que CADCHF A : confluence de lecture, pas d'avantage prouvé (test 2007-2026, 2 476 motifs : doubles creux sans avantage). Notre R:R est différent car le stop est sous le creux H4 (0,5930), pas sous l'invalidation du motif. Option à trancher lundi : TP1 0,6050 gardé, ou abaissé à 0,6025 (juste avant 0,6027 ; +40 pip = +0,73 R).
- **GBPCHF** : double creux D1 confirmé le 08/12 (cou 1,11147, cible 1,13939, +19 %, R:R 0,7), clôture de confirmation à volume faible (0,92 fois la moyenne). Vendredi : retour sous le cou jusqu'à 1,10897 puis clôture 1,11406 au-dessus (retest). structure_h4.py : rapport « à éviter » mais H4 et D1 haussiers → MT5 PRIORITAIRE (ACHAT), 0,25 %. Plan possible (non écrit dans plan_actif) : BUY LIMIT 1,1115 (retest du cou, 0,38 ATR), SL 1,1030 (85 pip, 1,21 ATR, sous 1,10897 et 1,10407), TP1 1,1190 (+0,88 R, avant 1,1200), TP2 1,1230 (+1,35 R), 0,25 lot = 0,25 % ; déclenchement 301 fois sur 411 semaines depuis 2019, soit 73 % (36 % lundi). **Non posable avec les plans prioritaires** : GBP acheté contre GBP vendu dans GBPUSD A (règle 1) et 3e pari « CHF vendu » (règle 2). Il ne peut que remplacer EURCHF A ET GBPUSD A à la fois (le 2e pari dollar pourrait alors aller à XAUUSD A). Recommandation : garder la combinaison prévue (EURCHF est en ACCORD avec le rapport, GBPCHF est « contre le rapport ») ; GBPCHF en réserve si le rapport de lundi retire EURCHF ou GBPUSD.
