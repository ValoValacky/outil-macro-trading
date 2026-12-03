# Test : entrées en retracement de Fibonacci / zone premium-discount (03/12/2026)

Proposition de l'utilisatrice, après le test sur la distance d'entrée : placer les entrées sur les retracements de Fibonacci, en zone discount pour un achat (premium pour une vente).

## Méthode (règles figées avant de lancer, détail dans test_fibo.py)
- 28 paires + or, chaque lundi de 2015 au 27/11/2026, données H1 de MT5 (lecture seule).
- Jambe = les 10 ou 20 dernières bougies D1 clôturées (haut et bas). Jambe haussière (haut après le bas) : on ACHÈTE le retracement ; baissière : on VEND.
- Niveaux Fibonacci 38,2 / 50 / 61,8 / 70,5 (OTE) / 78,6 % ; niveaux témoins NON Fibonacci 45 / 55 / 67 %. Sous 50 % = premium, au-dessus = discount.
- Ordre LIMIT valable du lundi au vendredi 21h ; stop derrière l'autre extrême de la jambe + 0,1 ATR ; objectif = retour à l'extrême de la jambe, ou 2 R ; position gardée 10 jours ouvrés au maximum.
- Coût = spread médian (swap ignoré) ; en cas de doute dans une bougie, compté perdant.
- 11 800 à 17 200 ordres posables par niveau et par variante (4 variantes : jambe 10 ou 20 jours × 2 objectifs).

## Résultat (extrait : jambe de 20 jours, objectif retour au haut ; les 4 tableaux complets sont dans sortie.txt)
| Niveau | Zone | Servis | R moyen par ordre posé | marge 95 % |
|---|---|---|---|---|
| 38,2 % | premium | 50 % | -0,004 | ± 0,008 |
| 45 % (témoin) | premium | 44 % | -0,005 | ± 0,008 |
| 50 % | milieu | 40 % | -0,003 | ± 0,008 |
| 55 % (témoin) | discount | 36 % | -0,004 | ± 0,008 |
| 61,8 % | discount | 31 % | -0,005 | ± 0,009 |
| 67 % (témoin) | discount | 27 % | -0,004 | ± 0,009 |
| 70,5 % (OTE) | discount | 25 % | -0,005 | ± 0,009 |
| 78,6 % | discount | 21 % | -0,005 | ± 0,010 |

## Conclusion
1. **Aucun niveau de Fibonacci n'a d'avantage** : dans les 4 variantes, tous les niveaux donnent ≈ 0 R (moins le spread), dans la marge du hasard, sur 2015-2020 comme sur 2021-2026. 61,8 % ne fait pas mieux que 55 % ou 67 % (niveaux témoins inventés).
2. **La zone discount ne fait pas mieux que la zone premium** : par ordre servi, les entrées profondes (70,5 et 78,6 %) font même un peu moins bien (-0,02 à -0,03 R), dans la marge.
3. **Ça aggraverait notre problème de départ** : en discount, l'ordre n'est servi que 21 à 42 % des semaines, moins que nos entrées actuelles (≈ 46 %).
4. Cohérent avec nos tests précédents (distance d'entrée, profils de semaine, Quasimodo) et avec le bilan de HORIIZON (entrées OTE/FVG, robot arrêté car non rentable).

Fibonacci et premium/discount restent utilisables comme carte pour placer une entrée et un stop de façon logique, pas comme une raison de penser qu'un trade a plus de chances. Carte, pas un signal.
