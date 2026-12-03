# Test : à quelle distance du prix placer l'entrée LIMIT ? (03/12/2026)

Question de l'utilisatrice : « depuis trois semaines nos entrées ne se déclenchent pas ; pourquoi 111,40 et pas un prix plus proche comme 112,034 ? »

## 1. Nos 53 vrais plans LIMIT (versions du 03/11 au 01/12/2026, M15)
Entrée déplacée entre le prix au moment du plan (0 %) et notre vraie entrée (100 %). Stop et objectif (TP1) inchangés. Résultat en R (risque en $ constant).

| Entrée | Servis | Gagnants | Total (R) | Moyenne par plan (R) |
|---|---|---|---|---|
| au marché (0 %) | 47/53 (89 %) | 33 | +1,6 | +0,03 |
| 25 % du chemin | 41/53 (77 %) | 28 | +2,5 | +0,05 |
| 50 % du chemin | 36/53 (68 %) | 25 | +4,7 | +0,09 |
| 75 % du chemin | 29/53 (55 %) | 18 | +6,3 | +0,12 |
| notre entrée (100 %) | 21/53 (40 %) | 10 | +2,6 | +0,05 |

Forme moyenne de nos plans : entrée à 0,9 ATR du prix, stop 1,0 ATR plus loin, objectif à 1,45 ATR de l'entrée.
Attention : 53 plans sur un seul mois, souvent des versions successives de la même idée ; l'écart entre les lignes (quelques R) est plus petit que le hasard (marge ≈ ±5 R). Ce tableau seul ne permet pas de choisir.

## 2. Grand test : 28 paires + or, chaque semaine de 2015 au 27/11/2026, H1 (17 849 semaines-paires)
Ordre posé le lundi à l'ouverture, valable jusqu'au vendredi 21h serveur. Coût = spread médian (swap ignoré). Si stop et objectif dans la même bougie : compté perdant.
Deux façons de placer stop/objectif : STRUCTURE (stop et objectif fixes comme nos plans : stop à 1,9 ATR, objectif à +0,55 ATR du prix du lundi) et RELATIF (stop 1,0 ATR et objectif 1,45 ATR à partir de l'entrée). Deux façons de choisir le sens : TENDANCE (MM20 D1 au-dessus de MM50 = achat) et LES DEUX SENS.

Extrait (RELATIF, tendance ; les 4 tableaux complets sont dans grand_test_sortie.txt) :

| Entrée (ATR sous/sur le prix) | Ordre servi dans la semaine | R moyen par semaine | marge 95 % |
|---|---|---|---|
| 0 (au marché) | 100 % | -0,008 | ± 0,015 |
| 0,25 | 85 % | -0,013 | ± 0,014 |
| 0,5 | 71 % | -0,008 | ± 0,012 |
| 0,75 | 58 % | -0,005 | ± 0,010 |
| 1,0 | 46 % | -0,004 | ± 0,009 |
| 1,25 | 36 % | -0,001 | ± 0,008 |
| 1,5 | 27 % | -0,001 | ± 0,007 |

## Conclusion
1. **La distance change surtout la fréquence** : à 1 ATR, l'ordre n'est servi qu'une semaine sur deux (46 % ; nos vrais plans : 40 %). Rater 3 semaines de suite n'a rien d'anormal avec cette distance.
2. **Elle ne change pas le résultat moyen** : dans les 4 versions, toutes les distances donnent ≈ 0 R par semaine (moins le spread), à l'intérieur de la marge du hasard, sur les deux périodes 2015-2020 et 2021-2026. Aucune distance n'a d'avantage.
3. Entrer plus près (ex. 112,034 sur CADJPY, ≈ 0,15 ATR) = presque toujours servi, mais pas meilleur en moyenne. Entrer au marché avec un stop « structure » donne 70 % de gagnants… avec de tout petits gains : même résultat ≈ 0.
4. Le sens « tendance » (MM20 > MM50) n'apporte rien non plus (cohérent avec nos tests précédents).

Conséquence pratique : la distance d'entrée se choisit pour le confort (combien de fois on veut être servi, garder un stop ≥ 1,2 ATR), pas pour gagner plus. Plus près = plus de trades, donc plus de swap, plus d'idées Magic Panel et plus de place prise dans les règles devises. Décision laissée à l'utilisatrice. Carte, pas un signal.

Fichiers : rejeu_nos_plans.py, geometrie.py, grand_test.py, grand_test_sortie.txt, detail_nos_plans.json (MT5 lecture seule, aucun ordre envoyé).
