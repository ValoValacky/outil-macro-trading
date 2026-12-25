# Leçon : pourquoi les achats EURAUD et EURCHF ont perdu (étude du 25/12/2026)

## Les faits (MT5)
| | EURAUD | EURCHF |
|---|---|---|
| Achat | 17/12 14h08 Paris à 1,66399 | 18/12 08h31 Paris à 0,92877 |
| Meilleur moment | +0,21 R le 17/12 | +0,23 R le 18/12 |
| Sortie | 22/12 12h30 à 1,64499 | 23/12 23h05 à 0,92179 |
| Total | −254,98 $ = −1,04 R | −248,57 $ = −1,03 R |
| Mouvement contre les 7 autres devises, de la clôture avant l'achat à la sortie | euro −0,49 %, AUD +1,23 % (clôtures 16 → 22/12) | euro −0,69 % (la plus faible des 8), franc +0,05 % (clôtures 17 → 23/12) |

## Pourquoi
1. EURAUD : l'AUD vendu était la devise la plus faible (−2,77 % sur 20 jours). Il s'est retourné avec la bourse (US500 +3,0 % le 17/12, jour de l'achat).
2. EURCHF : c'est l'euro qui a lâché. Il n'était déjà que moyen (4e sur 8, −0,33 % sur 20 jours).
3. Écart de minuit sur EURCHF : ce n'est pas la cause principale. Sans lui, le stop n'aurait pas été touché avant Noël, mais le trade valait encore −0,82 R à la clôture du 24/12.
4. Stops : corrects (1,67 et 1,32 ATR). Après la sortie, EURAUD est encore descendu à 1,63809.

## La vraie erreur : le niveau d'alerte a bougé
- EURAUD : creux H4 de référence 1,64640 le 17/12, 1,65115 le 18/12, puis de nouveau 1,64640 le 20/12. Le 18/12 au soir, la clôture H4 (1,65027) était sous 1,65115 et la note disait « plan invalidé, décision lundi ». Lundi, l'outil avait repris 1,64640 et la position a été dite « H4 haussier ». Cause : structure_h4.py recalcule ses creux avec l'ATR du jour.
- EURCHF : niveau 0,92705 cassé en clôture H4 le 21/12 (0,92675, −0,30 R), signalé, puis un autre seuil (0,9253 en clôture D1) a été ajouté.
- Couper à ces clôtures : −0,72 R et −0,30 R au lieu de −1,04 R et −1,03 R, soit environ 1 R de moins, avant frais.

## Est-ce une règle générale ? Test 28 paires, 2009-2026 sans 2019, 7 539 trades (dossier Test Lecon EURAUD EURCHF)
- Q1 couper au niveau figé ou garder jusqu'au stop (objectif 1,7 R) : −0,037 R contre −0,034 R ; différence −0,003 R ± 0,010 : aucun écart. Dans les 1 680 cas où cela change quelque chose, couper fait mieux 83 % du temps, mais les 17 % restants (rebonds) annulent le gain.
- Q2 acheter une devise forte (3 premières) : −0,050 R contre −0,002 R : pas mieux.
- Q3 vendre la devise la plus faible : −0,049 R contre −0,025 R : écart trop petit pour conclure.
- Q4 deux trades ouverts ensemble, même devise, même côté : perdent tous les deux 35,5 % du temps, contre 29,7 % s'ils étaient indépendants (corrélation 0,27 ; sans devise commune : 30,6 % et 0,02).
- Le plan type lui-même ne gagne rien (−0,03 R en moyenne). Limites : plan type simplifié, coût fixe 0,04 ATR, sans rapport fondamental.

## Leçon
Deux stops touchés ne prouvent pas deux mauvaises analyses. Ce qui est à corriger est la tenue du plan : figer le niveau d'alerte au moment de l'entrée et ne plus le changer.
Règle VALIDÉE par l'utilisatrice le 25/12 : champ « niveau_fige » à l'entrée, contrôlé chaque jour par suivi_plan.py.

## Correction (25/12, en appliquant la règle)
Les niveaux inscrits dans les plans en vigueur à l'entrée étaient 1,64640 (EURAUD, v5) et 0,92643 (EURCHF, v9), pas 1,65115 et 0,92705, qui ont été cités après l'entrée. Avec la règle stricte :
- EURAUD : première clôture H4 sous 1,64640 le 22/12 (1,64543), après la sortie au stop : la règle n'aurait rien évité.
- EURCHF : première clôture H4 sous 0,92643 le 22/12, bougie de 04h serveur (0,92546) = −0,49 R au lieu de −1,03 R, soit environ 0,5 R de moins.
Le gain d'« environ 1 R » écrit plus haut supposait d'autres niveaux : il ne vaut pas pour la règle adoptée.
