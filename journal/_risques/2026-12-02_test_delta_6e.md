# Test du delta du futures EUR/USD 6E (Databento) : 1 an (02/12/2026)

Script : `journal/_outils/test_delta_6e.py` (règles figées avant les résultats, dans l'en-tête). Données : `HORIIZON/data/cme_6e_delta_1min.csv` (bruts `HORIIZON/data/6e_trades/*.dbn.zst`, à ne pas retélécharger), téléchargées par `HORIIZON/scripts/download_6e_trades_delta.py`.

Coût : 11,72 $ pris sur les 125 $ de crédit gratuit (solde 122,44 $ avant). Limite mensuelle Databento relevée à 15 $ par l'utilisatrice le 02/12 (à remettre à 5 $). 6E contrat le plus liquide (6E.v.0), 2025-12-01 -> 2026-11-30, 38,8 millions de contrats classés acheteur/vendeur agressif.

Contrôle de cohérence : le delta d'une heure est corrélé à +0,30 avec le mouvement du prix de la même heure (5 615 heures) : le sens acheteur/vendeur est correct.

## Résultats (net en pips après 1 pip de frais, 6E)
| Test | n | net | gagnants | t | déc-mai | juin-nov |
|---|---|---|---|---|---|---|
| T1 delta horaire -> 1 h | 157 | -0,42 | 43,3 % | -0,58 | -1,04 | +0,21 |
| T1 delta horaire -> 4 h | 128 | -1,05 | 43,8 % | -0,60 | -2,99 | +1,14 |
| Contrôle prix seul -> 1 h | 433 | -1,09 | 44,1 % | -1,95 | -1,30 | -0,90 |
| Contrôle prix seul -> 4 h | 283 | -0,54 | 46,6 % | -0,43 | -1,39 | +0,24 |
| T2 delta du jour -> lendemain | 74 | -6,31 | 40,5 % | -1,18 | -15,70 | +0,85 |
| T3 divergence prix/delta -> retournement | 14 | -11,46 | 35,7 % | -1,13 | -7,43 | -15,50 |

Aucun test n'est positif dans les deux moitiés de l'année ; aucun t-stat significatif. Le delta horaire fait environ +0,6 pip BRUT (continuation), inférieur au 1 pip de frais.

## Conclusion
Le delta (qui domine, acheteurs ou vendeurs agressifs) du 6E n'a pas de pouvoir prédictif mesurable sur le sens suivant d'EURUSD sur 1 an, ni à 1 h, 4 h ou 1 jour. Même verdict que les autres tests. Limites : 1 an seulement (T2 et T3 : peu de cas), règles figées simples, aucun réglage. Le delta reste une information de lecture (ce qui se passe maintenant), pas un signal d'entrée.
