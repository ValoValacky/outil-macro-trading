# Plans de la semaine du 30/11 (préparés le dimanche 29/11, 18h45 Paris / 19h45 serveur)

Clôtures du vendredi 27/11 (bitcoin : samedi 28/11, dimanche en cours ignoré). MT5 en lecture seule, aucun ordre envoyé. **Tous les plans sont « à confirmer lundi »** (statut `en_veille`) : le suivi de 10h lundi les confirme, les modifie ou les annule. **Rien ne se pose ce dimanche soir** (ouverture 23h Paris : écarts de prix et spreads énormes). Carte de contexte, pas un signal : nos tests n'ont trouvé aucun avantage mécanique.

Rapport fondamental : celui de la semaine du 23/11 (aucun rapport daté de la semaine du 30/11 à la racine ce dimanche). Le rapport de lundi peut tout changer.
COT : les deux caches s'arrêtent au 17/11 (rapport du 24/11 retardé par Thanksgiving, attendu lundi).

## Bilan de la semaine du 23/11 (lu dans MT5)

| Paire | Plan | Ce qui s'est passé | En % du compte | En R |
|---|---|---|---|---|
| GBPNZD | achat du 19/11 | 0,38 lot fermé lundi 23/11 + 0,01 lot vendredi | +0,36 % (+355 $) | ≈ +1,0 R |
| USDCAD | BUY LIMIT 1,4300 | déclenché mar. 24/11, SL 1,4215 touché mer. 25/11 (PCE/PIB) | -0,26 % | -1 R |
| AUDJPY | SELL LIMIT 106,50 | déclenché ven. 27/11 10h14 Paris, **ouvert** (SL 107,85, TP 104,85) | +0,07 % latent | +0,28 R latent |
| EURUSD | SELL LIMIT 1,1015 | jamais atteint (plus haut 1,10058, à 9 pip), retiré vendredi | 0 | — |
| XAUUSD | SELL LIMIT 3 700 | jamais atteint (plus haut 3 689,53), retiré vendredi | 0 | — |
| AUDCHF | SELL LIMIT 0,5628 | jamais atteint (plus haut 0,56018), retiré vendredi | 0 | — |
| BTCUSD, EURJPY, AUDNZD, EURNZD, NZDCAD | en veille | rien | 0 | — |

Résultat fermé de la semaine : **+0,10 %** du compte (solde 99 571 → 99 671 $), équité 99 737 $ avec AUDJPY.
Leçons : (1) trois ventes « du rebond » ont manqué leur entrée de 9 à 26 pip : les entrées de cette semaine sont un peu plus proches du prix ; (2) mercredi, presque tout a cassé son plus bas puis refermé au-dessus (or, bitcoin, AUD, AUDJPY) : cassures ratées, pas de plan de cassure cette semaine ; (3) le CPI australien est sorti chaud (4,9 %) : c'est le risque de rachat de l'AUD que le rapport annonçait.

## Les plans (classés par priorité)

| Prio | Paire | Sens | Ordre | Entrée | SL | TP | Lot | Risque | Chances avant ven. soir | Statut | Posable ? | Dans MT5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | AUDJPY | vente | position | 106,500 | 107,850 | 104,850 | 0,29 | 0,25 % (245 $) | déclenché | position | — | gérer (rien à faire, SL en place) |
| 1 | USDCAD | achat | BUY LIMIT | 1,4205 | 1,4125 | 1,4340 / 1,4380 | 0,44 | 0,25 % (247 $) | 60 % | à confirmer lundi | OUI | rien ce soir ; lundi après le suivi (pas de 13h30 à 14h30, PIB Canada) |
| 2 | EURUSD | vente | SELL LIMIT | 1,0985 | 1,1075 | 1,0890 / 1,0830 | 0,27 | 0,24 % (243 $) | 55 % | à confirmer lundi | OUI | rien ce soir ; lundi après le suivi |
| 3 | XAUUSD | vente | SELL LIMIT | 3 715 | 3 875 | 3 570 / 3 440 | 0,01 | 0,16 % (160 $) | 64 % | à confirmer lundi + en veille | NON (règle 2) | rien |
| 4 | BTCUSD | vente | SELL LIMIT | 62 800 | 66 400 | 58 000 / 55 500 | 0,07 | 0,25 % (252 $) | 38 % | à confirmer lundi + en veille | NON (règle 2) | rien |
| 5 | NZDJPY | vente | SELL LIMIT | 87,95 | 88,90 | 86,55 / 86,00 | 0,42 | 0,25 % (250 $) | 43 % | à confirmer lundi + en veille | NON (même thème qu'AUDJPY) | rien |
| 6 | AUDCHF | vente | SELL LIMIT | 0,5625 | 0,5700 | 0,5525 / 0,5455 | 0,28 | 0,25 % (251 $) | 36 % | à confirmer lundi + en veille | NON (même thème) | rien |

Chances = proportion des semaines passées (H1 depuis 2013, départ lundi 11h serveur) où un niveau placé à la même distance en ATR a été touché avant vendredi soir. Déclencher n'est pas gagner.
2 ordres posables ensemble lundi : USDCAD A + EURUSD A (Magic Panel : 3 idées par jour, donc pas de problème).

## Contrôle devise par devise si USDCAD A + EURUSD A sont posés

| Devise | Sens | Par quoi | Risque | Règle |
|---|---|---|---|---|
| USD | acheté 2 fois | USDCAD A + EURUSD A | 490 $ | règle 2 : maximum atteint ; règle 3 : ≤ 750 $ OK |
| CAD | vendu 1 fois | USDCAD A | 247 $ | OK |
| EUR | vendu 1 fois | EURUSD A | 243 $ | OK |
| AUD | vendu 1 fois | AUDJPY (position) | 245 $ | OK |
| JPY | acheté 1 fois | AUDJPY (position) | 245 $ | OK |

**Total : 245 + 247 + 243 = 735 $ = 0,74 % du compte (limite 2 000 $) : OK.**

## Conflits

- **Quatre idées achètent le dollar** (USDCAD, EURUSD, vente d'or, vente de bitcoin) : la règle 2 n'en autorise que 2. Choix : USDCAD et EURUSD (conviction du rapport : moyenne-élevée et élevée). L'or a de meilleures chances de déclenchement (64 % contre 60 % et 55 %) mais une conviction faible ; il peut remplacer EURUSD si tu le préfères, jamais s'ajouter. Le bitcoin a les chances les plus faibles (38 %).
- **NZDJPY et AUDCHF** reprennent le thème de la position AUDJPY (devises « risquées » vendues contre refuges). Nos règles autoriseraient une 2e vente d'AUD ou un 2e achat de yen, mais le rapport demande de ne pas dépasser 1,5 fois le risque sur ce thème : en veille.
- EURUSD va contre la saisonnalité de décembre (dollar en baisse 68 % des années) : objectifs avant la Fed du 9/12.

## Annonces de la semaine (heure de Paris, serveur entre parenthèses)

| Jour | Heure Paris (serveur) | Devise | Annonce | Force |
|---|---|---|---|---|
| dim. 29/11 | toute la journée | pétrole | réunions OPEP | moyen (CAD) |
| lun. 30/11 | toute la journée | EUR | inflation allemande provisoire | moyen |
| lun. 30/11 | 14h30 (15h30) | CAD | PIB mensuel | **FORT** |
| mar. 01/12 | 11h00 (12h00) | EUR | inflation flash zone euro | moyen |
| mar. 01/12 | 16h00 (17h00) | USD | ISM manufacturier, JOLTS | moyen |
| mer. 02/12 | 01h30 (02h30) | AUD | PIB T3 | **FORT** |
| mer. 02/12 | 08h30 (09h30) | CHF | inflation | **FORT** |
| jeu. 03/12 | 16h00 (17h00) | USD | ISM services | moyen |
| ven. 04/12 | 14h30 (15h30) | USD + CAD | emploi US (NFP, salaires, chômage) + emploi Canada | **FORT** |
| ven. 04/12 | 16h00 (17h00) | USD | confiance Michigan | moyen |

Règle 7 : aucun nouvel ordre dans l'heure avant une annonce forte (un ordre déjà posé reste actif pendant l'annonce). Vendredi : retirer les ordres non déclenchés avant 20h30 Paris. Fed en période de silence depuis le 28/11.

## Contexte marchés

DXY 104,03 (plus haut de 52 semaines 104,53), MM D1 hausse 4/4. Or 3 654 $ (MM D1 baisse 4/4). US500 7 299 (+4,9 % sur la semaine). Bitcoin 59 247 $ (sous 62 000 $). Résultats de la semaine passée : CPI australien 4,9 % (attendu 4,7 %), PCE de fond 0,3 % (conforme), PIB US 4,3 % (attendu 3,5 %), CPI Tokyo 2,9 % (attendu 3,0 %).

Rappel : carte de contexte, pas un signal.
