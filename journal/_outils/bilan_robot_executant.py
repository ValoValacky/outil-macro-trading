"""Bilan du Robot exécutant (« robot stagiaire ») : lit journal/_executant (decisions_*.jsonl + robot_executant.log) et écrit
journal/_executant/Bilan_robot_stagiaire_<date>.xlsx (onglets : Résumé, Vrais signaux, Bruit technique, Incidents, Par jour).
Lecture seule : aucun ordre, aucun accès MT5. Usage : python bilan_robot_executant.py [AAAA-MM-JJ de fin, défaut = aujourd'hui]"""
import json, glob, re, sys, collections, datetime as dt
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

D = Path(__file__).resolve().parent.parent / "_executant"
fin = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()

rows = []
for f in sorted(D.glob("decisions_*.jsonl")):
    for l in open(f, encoding="utf-8", errors="replace"):
        try:
            r = json.loads(l)
        except Exception:
            continue
        r["date"] = r["serveur"][:10]
        rows.append(r)
rows = [r for r in rows if r["date"] <= fin]
days_with_noise = {r["date"] for r in rows if "introuvable dans MT5" in (r.get("raison") or "") or "non connecté au compte" in (r.get("raison") or "")}


def categorie(r):
    a, raison, plan = r.get("action"), (r.get("raison") or ""), r.get("plan")
    if "introuvable dans MT5" in raison or "non connecté au compte" in raison or "référence du jour inconnue" in raison:
        return "Bruit : MT5 déconnecté / référence du jour"
    if r["date"] in days_with_noise and (plan == "HORS PLAN" or "au lieu de 0.0 " in raison):
        return "Bruit : MT5 déconnecté / référence du jour"
    if plan == "HORS PLAN":
        return "Ordre posé sans plan correspondant"
    if a in ("SIGNALER", "REPOSER") and "écart" in raison:
        return "Ordre posé différent du plan (lot / TP / SL)"
    if "INTERDIT" in raison:
        return "Règle devises (ordre interdit)"
    if "ne jamais entrer au marché" in raison:
        return "Prix déjà au-delà de l'entrée (jamais au marché)"
    if "TP déjà dépassé" in raison:
        return "TP déjà dépassé"
    if a == "ATTENDRE" and ("vendredi" in raison or "spread" in raison):
        return "Attente : vendredi soir / spread trop large"
    if a == "SIGNALER" and "condition est remplie" in raison:
        return "Plan en veille dont la condition est remplie"
    if a == "POSER":
        return "Ordre à poser (plan prêt)"
    return "Autre : " + str(a)


for r in rows:
    r["cat"] = categorie(r)
seen, uniq = set(), []
for r in rows:
    k = (r["date"], r.get("paire"), r.get("plan"), r["cat"])
    if k in seen or r.get("action") == "RIEN":
        continue
    seen.add(k); uniq.append(r)

NOISE = "Bruit : MT5 déconnecté / référence du jour"
real = [r for r in uniq if r["cat"] != NOISE and r.get("action") != "RIEN"]
noise = [r for r in uniq if r["cat"] == NOISE]
cat_count = collections.Counter(r["cat"] for r in real)

log_lines = open(D / "robot_executant.log", encoding="utf-8", errors="replace").read().splitlines()
passes = [l for l in log_lines if "passage terminé" in l and l[:10] <= fin]
incidents = [l for l in log_lines if ("[ERROR]" in l or "[WARNING]" in l) and l[:10] <= fin]
by_day = collections.defaultdict(collections.Counter)
for r in rows:
    by_day[r["date"]][r["action"]] += 1
start = min(r["date"] for r in rows)
ndays = len({l[:10] for l in passes})

wb = Workbook()
HF = PatternFill("solid", fgColor="D9E2F3"); BF = Font(bold=True)


def sheet(ws, header, data, widths):
    ws.append(header)
    for c in ws[1]:
        c.font = BF; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical="top")
    for d in data:
        ws.append(list(d))
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"


ws = wb.active; ws.title = "Résumé"
res = [
    ("Période observée", f"{start} → {fin}"),
    ("Jours avec passages", ndays),
    ("Passages du robot (toutes les 15 min)", len(passes)),
    ("Mode", "OBSERVATION : aucun ordre envoyé (envoi réel verrouillé sans autorisation.json)"),
    ("Décisions enregistrées (changements seulement)", len(rows)),
    ("Épisodes distincts (jour / paire / plan / type)", len(uniq)),
    ("dont vrais signaux utiles", len(real)),
    ("dont bruit technique (MT5 déconnecté, référence du jour)", len(noise)),
    ("Incidents techniques (ERROR / WARNING du journal)", len(incidents)),
    ("", ""),
    ("Ce que le robot a signalé (épisodes distincts, hors bruit)", ""),
]
res += [(k, v) for k, v in cat_count.most_common()]
res += [("", ""), ("Recommandation (à compléter à la lecture)", "voir onglet « Recommandation »")]
sheet(ws, ["Mesure", "Valeur"], res, [62, 70])

ws = wb.create_sheet("Vrais signaux")
sheet(ws, ["Date", "Heure serveur", "Paire", "Plan", "Action du robot", "Type", "Pourquoi", "Catégorie"],
      [(r["date"], r["serveur"][11:], r.get("paire"), r.get("plan"), r.get("action"), r.get("type"), r.get("raison"), r["cat"]) for r in real],
      [11, 10, 10, 11, 14, 12, 90, 44])

ws = wb.create_sheet("Bruit technique")
sheet(ws, ["Date", "Heure serveur", "Paire", "Plan", "Pourquoi", "Cause probable"],
      [(r["date"], r["serveur"][11:], r.get("paire"), r.get("plan"), r.get("raison"),
        "MT5 a refusé la connexion (Authorization failed)" if r["date"] in days_with_noise else "Calcul du garde-fou (perte du jour) pas encore disponible") for r in noise],
      [11, 10, 10, 11, 70, 55])

ws = wb.create_sheet("Incidents")
sheet(ws, ["Journal du robot"], [(l,) for l in incidents], [160])

ws = wb.create_sheet("Par jour")
acts = ["POSER", "REPOSER", "SIGNALER", "NE PAS POSER", "ATTENDRE", "RIEN"]
sheet(ws, ["Date"] + acts, [(d, *[by_day[d][a] for a in acts]) for d in sorted(by_day)], [12] + [14] * len(acts))

ws = wb.create_sheet("Recommandation")
sheet(ws, ["Question", "Réponse"], [
    ("Le robot a-t-il évité des erreurs réelles ?", "(à compléter : voir « Vrais signaux »)"),
    ("Combien de fausses alertes, et pourquoi ?", f"{len(noise)} épisodes de bruit technique ; causes connues : MT5 déconnecté le 24/11, référence du jour le 20/11"),
    ("Faut-il débloquer l'envoi réel ?", "(à compléter, avec l'accord de l'utilisatrice uniquement)"),
    ("Rappel", "Aucun avantage de gains prouvé : le robot est un contrôleur d'exécution, pas une stratégie."),
], [52, 100])

out = D / f"Bilan_robot_stagiaire_{fin}.xlsx"
wb.save(out)
print("écrit :", out)
print(f"{ndays} jours, {len(passes)} passages, {len(uniq)} épisodes dont {len(real)} utiles et {len(noise)} de bruit ; incidents : {len(incidents)}")
for k, v in cat_count.most_common():
    print(f"  {v:3d}  {k}")
