# Plans de la semaine du 07/12 au 11/12/2026 — préparés le dimanche 06/12 à ~18h30 Paris (19h30 serveur)

**Rien n'est posé ce soir** (ouverture 23h Paris : écarts de prix et spreads énormes). Tous les plans sont `en_veille`, « À CONFIRMER LUNDI » : le suivi de 10h les confirme, les modifie ou les annule après le nouveau rapport fondamental, et seulement là les ordres se posent.

Carte de contexte, pas un signal : nos tests n'ont trouvé aucun avantage mécanique dans ces signaux ; la structure H4 est un contrôle de cohérence (robot structure audité le 19/11 : aucun avantage).

Rapports lus : `Rapports fondamentaux Forex/Rapport_Forex_2026-11-30.pdf` (semaine qui se termine, lu en entier) + rapport USD exceptionnel du 04/12 (`Rapport d'Analyse Fondamentale - Dollar Américain (USD) - Décembre 2026-1.pdf`, à la racine du Bureau-projet, laissé à sa place). **Le rapport de lundi peut tout changer.**
Plans d'avance du 04/12 (EURUSD, GBPUSD, AUDUSD, BTCUSD) remplacés par ceux-ci, mesurés sur les clôtures finales de vendredi (bitcoin : samedi + dimanche, bougie en cours ignorée).

## Bilan de la semaine du 30/11 au 04/12 (compte 1515470133)
Équité 99 923,67 $ (−0,08 %, uniquement la vente d'or encore ouverte). Résultat **réalisé : 0 %**.
| Paire | Ce qui s'est passé | Résultat |
|---|---|---|
| XAUUSD vente 0,01 @3 715,1 (03/12) | déclenchée ; l'or est remonté à 3 790 vendredi (plus haut de semaine 3 794) ; H4 retourné à la hausse le 03/12 | en cours : −75,73 $ ≈ −0,08 % ≈ **−0,47 R** |
| AUDCAD SELL LIMIT 0,9520 | jamais touché (plus haut 0,94984 = manqué de 22 pip), retiré vendredi ; le prix est tombé à 0,9351 | 0 |
| CADJPY BUY LIMIT 111,40 | jamais touché (plus bas 112,27) ; retiré vendredi 10h55 : entrée sous le dernier creux H4 | 0 |
| EURUSD SELL LIMIT 1,0985 | perdu avec l'ancien compte, annulé le 03/12 ; baisse jusqu'à 1,0790 sans nous | 0 |
| BTCUSD SELL LIMIT 62 800 | jamais posé (règle 2), annulé le 03/12 ; bitcoin 59 400 → 40 822 (−31 %) sans nous | 0 |
| AUDJPY (semaine d'avant) | fermé lundi 30/11 à 105,49 (ancien compte) | +0,18 % = **+0,73 R** |

Leçons : quatre fois le bon sens, zéro entrée servie (entrées trop loin → règle du 03/12 « entrées proches 0,25-0,5 ATR ») ; une entrée sous la structure H4 (CADJPY) → règle du 04/12. Cette semaine, toutes les entrées sont à 0,28-0,47 ATR du cours.

## Les plans (tous « en veille, à confirmer lundi », valides jusqu'au vendredi 11/12)
| Priorité | Paire | Sens | Ordre | Entrée | SL | TP1 / TP2 | Lot (risque) | Déclenchement avant vendredi | Structure H4 | Posable ? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | EURUSD | vente | SELL LIMIT | 1,0855 (0,47 ATR) | 1,0932 (77 pip, 1,3 ATR) | 1,0795 / 1,0725 | 0,32 (0,25 %, 246 $) | 71 % (33 % lundi) | CONCORDANT en correction | **OUI** (2e dollar acheté) |
| 2 | AUDCAD | vente | SELL LIMIT | 0,9390 (0,33 ATR) | 0,9505 (115 pip, 1,74 ATR) | 0,9300 / 0,9225 | 0,61 (0,5 %, 493 $) | 80 % (40 % lundi) | CONCORDANT en impulsion | **OUI** (hors dollar) |
| veille | GBPUSD | vente | SELL LIMIT | 1,3015 (0,40 ATR) | 1,3100 (85 pip, 1,21 ATR) | 1,2925 / 1,2885 | 0,29 (0,25 %) | 76 % (41 % lundi) | CONCORDANT en correction | non : règle 2 + rapport 30/11 « à éviter » |
| veille | AUDUSD | vente | SELL LIMIT | 0,6605 (0,41 ATR) | 0,6669 (64 pip, 1,21 ATR) | 0,6560 / 0,6500 | 0,39 (0,25 %) | 75 % (28 % lundi) | CONCORDANT en correction | non : règle 2 + rapport « à éviter » |
| veille | BTCUSD | vente | SELL LIMIT | 47 700 (0,28 ATR) | 55 400 (2,07 ATR) | 41 300 / 38 000 | 0,03 (0,23 %) | 84 % (53 % lundi) | CONCORDANT en correction | non : règle 2 + TP1 à 0,83 R |
| — | XAUUSD | vente ouverte | position | 3 715,1 | 3 875 | 3 570 | 0,01 (0,16 %) | — | **CONTRAIRE** | position gardée, aucun nouveau plan |

**Ordres à poser lundi s'ils sont confirmés : 2** (EURUSD A + AUDCAD A) → 2 idées Magic Panel sur 3. Risque si les deux se déclenchent et touchent leur stop, avec l'or : 160 + 246 + 493 = **899 $ = 0,90 %** (limite 2 000 $).
Si la vente d'or est fermée avant lundi : EURUSD passe à 0,5 % (0,64 lot) et un 2e plan dollar (GBPUSD A, le plus souvent touché) devient posable à 0,25 %.
Départage des plans dollar (règle 2, proba_declenchement.py) : GBPUSD 76 % > AUDUSD 75 % > EURUSD 71 % ; mais EURUSD garde la priorité (seul cité en vente par les DEUX rapports, structure D1 la plus propre). Si le rapport de lundi préfère la livre, GBPUSD A remplace EURUSD A, jamais en plus.

### Structure H4 et rapport (3 lignes par plan) — `_risques/2026-12-06.md`
- **EURUSD** : H4 hauts/creux descendants, BOS baissier le 01/12 sous 1,08638, rebond 1,07897 → 1,08444 (40 %) ; CONCORDANT en correction ; entrée 1,0855 dans la bande 1,0842-1,0857, SL au-dessus du sommet H4 1,09256.
- **AUDCAD** : H4 CHoCH baissier le 04/12 sous 0,94072, jambe 161 % ; CONCORDANT en impulsion ; entrée proche 0,9390, SL au-dessus du sommet H4 0,94984.
- **GBPUSD** : BOS baissier le 02/12, correction 53 % ; CONCORDANT en correction (rapport USD), mais rapport du 30/11 « à éviter » ; SL au-dessus de 1,30923.
- **AUDUSD** : CHoCH baissier le 04/12, correction 42 % ; CONCORDANT en correction ; SL au-dessus de 0,66619.
- **BTCUSD** : BOS baissier le 04/12, correction 45 % (40 822 → 47 286) ; CONCORDANT en correction ; SL au-dessus de 55 029.
- **XAUUSD** : CHoCH HAUSSIER le 03/12, creux montants 3 570 → 3 630 ; **CONTRAIRE** au rapport (vente) → aucun nouveau plan ; la position ouverte est signalée, je ne la ferme jamais seul : à toi de décider.

## Regardées et NON retenues
- **CADJPY achat** (n°1 du rapport du 30/11, H4 haussier concordant en impulsion, zone 112,68-112,86) : la règle du rapport « bitcoin sous 58 525 = alléger CADJPY » est toujours active (bitcoin 46 650). Notre mesure du 04/12 n'a trouvé aucun avantage à cette règle : c'est au rapport de lundi de trancher. Pas de plan ce soir.
- **USDJPY achat** : rapport USD haussier « avec prudence », rapport du 30/11 « à éviter » (intervention japonaise au-dessus de 160-161,50) ; dernier creux H4 160,18 à 0,6 ATR seulement → stop trop proche. Et ce serait un 3e dollar acheté (règle 2).
- **EURCAD vente** (n°5 du rapport) : même pari « CAD acheté » qu'AUDCAD ; H4 en impulsion avec sommet structurel à 3,6 ATR. Gardé en réserve.
- **NZDUSD vente** : rapport « sur cassure uniquement » (clôture H4 sous 0,5432 : faite) mais saisonnalité très favorable au NZD et 3e dollar acheté (règle 2).
- **USDCHF, USDCAD** : rapport « à éviter ».

## Règles devises (si EURUSD A et AUDCAD A se déclenchent, avec l'or)
| Devise | Achetée | Vendue | Risque | État |
|---|---|---|---|---|
| USD | 2 (or 160 $ + EURUSD 246 $) | 0 | 406 $ | OK, maximum de paris atteint (règle 2) |
| EUR | 0 | 1 (246 $) | 246 $ | OK |
| AUD | 0 | 1 (493 $) | 493 $ | OK (≤ 750 $) |
| CAD | 1 (493 $) | 0 | 493 $ | OK (≤ 750 $) |
| XAU | 0 | 1 (160 $) | 160 $ | OK |
Total 899 $ = 0,90 % (≤ 2 000 $). Règle 1 respectée (aucune devise dans les deux sens). controle_devises.py ce soir (MT5) : seule la vente d'or ouverte (USD acheté 1 fois, 160 $) ; aucun ordre en attente ; garde-fou illisible le dimanche (pas de référence du jour).

## COT (deux caches rafraîchis ce soir, positions du mardi 01/12)
Fonds à levier, net (variation sur une semaine) : EUR −62 701 (−6 478) ; GBP +20 693 (−6 215) ; **AUD +9 621 (−26 359 : grosse vente)** ; JPY −25 512 (−17 830) ; CAD −64 356 (+7 441) ; NZD −19 007 (+2 065) ; CHF −12 055 (+4 747) ; USD −1 546 ; BTC −868. Legacy (Foule) : EUR −95 094 (rachat de 27 800), CAD −65 095 (vente de 30 100), AUD −167 381. Contexte, pas un signal (nos tests COT : aucun avantage fiable).

## Contexte DXY / or / US500 / bitcoin
DXY 104,94 (+0,87 % sur 5 j, MM D1/H4 4/4 en hausse) ; or 3 790 (+3,7 %) ; US500 7 285 (−1,6 % vendredi) ; bitcoin 46 650 (−25,8 % sur 5 j, plus bas 40 822 samedi). Dollar fort, bourse hésitante, bitcoin en chute : les investisseurs se protègent.

## Annonces de la semaine (heure de Paris ; serveur = Paris + 1 h)
- **Lun. 07/12 10h00** : nouveau rapport + confirmation. Rien n'est posé avant.
- **Mar. 08/12 04h30*** : RBA (Australie), statu quo attendu — AUDCAD, AUDUSD.
- **Mer. 09/12 02h00*** : RBNZ (Nouvelle-Zélande).
- **Mer. 09/12 15h45*** : Banque du Canada (hausse ≈ 80 %) — AUDCAD : aucun nouvel ordre de 14h45 à 15h45.
- **Mer. 09/12 20h00** : **Fed** (hausse de 25 pb à 91 %, projections, conférence 20h30) — aucun nouvel ordre de 19h à 20h.
- **Jeu. 10/12 09h30*** : BNS (Suisse).
- **Ven. 11/12** : retirer tout ordre non déclenché avant 20h30 (bitcoin compris).
(* heure habituelle, à confirmer avec le calendrier du rapport de lundi ; l'inflation américaine et les autres chiffres viendront avec ce calendrier.)

## Fichiers
plan_actif.json : EURUSD v29, AUDCAD v6, GBPUSD v2, AUDUSD v11, BTCUSD v8, XAUUSD v30 (anciens archivés en plan_v<N>_2026-12-06_fin.json, tous lus par suivi_plan.py) ; notes `journal/<PAIRE>/2026-12-06.md` ; PDF « Analyse <PAIRE> D1 2026-12-06.pdf » dans Magic Panel (MT5) ; chapitres ajoutés aux 6 contes (nouveau conte GBPUSD « La Livre et le Billet Vert »).
