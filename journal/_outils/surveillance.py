# Surveillance des paires en DÉSACCORD entre le rapport fondamental et MT5 (règle du 07/12/2026).
# Lundi : les désaccords sont écrits dans journal/_surveillance/semaine_<lundi>.json.
# Mardi-jeudi : `python -u surveillance.py [--md fichier.md]` re-mesure chaque paire sur MT5
#   (bougies clôturées) : structure H4, structure D1, MM H4, MM D1, force des devises 20 j,
#   et dit si MT5 rejoint le rapport, maintient son avis, ou est mixte.
# Vendredi : `python -u surveillance.py --bilan` : prix du lundi -> dernier prix (clôture du vendredi),
#   en ATR D1 du lundi ; un côté « a raison » s'il a avancé d'au moins 0,5 ATR dans son sens,
#   sinon « neutre ». Lignes ajoutées au registre journal/_surveillance/Qui_avait_raison.xlsx.
# MT5 en lecture seule. Carte de contexte, pas un signal : 20 à 30 désaccords au moins avant de conclure.
import sys, os, json, glob, argparse, datetime as dt
import numpy as np, pandas as pd
import MetaTrader5 as mt5
sys.path.insert(0, os.path.dirname(__file__))
from structure_h4 import bars, atr_d1, zigzag, etiquettes, evenements, TERMINAL

ICI = os.path.dirname(os.path.abspath(__file__))
DOS = os.path.join(ICI, "..", "_surveillance")
REG = os.path.join(DOS, "Qui_avait_raison.xlsx")
SEUIL = 0.5
ORDRE = ["EUR", "GBP", "AUD", "NZD", "USD", "CAD", "CHF", "JPY"]


def sens_structure(sym, tf, n, mult, a):
    df = bars(sym, tf, n)
    ev, s = evenements(df, etiquettes(zigzag(df, mult * a)))
    return s  # +1 haussière, -1 baissière, 0 indéterminée


def sens_mm(sym, tf):
    r = mt5.copy_rates_from_pos(sym, tf, 1, 260)
    c = pd.Series(r["close"])
    m = [c.rolling(k).mean().iloc[-1] for k in (20, 50, 100, 200)]
    p = c.iloc[-1]
    chaine = [p] + m
    up = sum(chaine[i] > chaine[i + 1] for i in range(4))
    return 1 if up >= 3 else (-1 if up <= 1 else 0)


def forces20():
    closes = {}
    for i, a in enumerate(ORDRE):
        for b in ORDRE[i + 1:]:
            r = mt5.copy_rates_from_pos(a + b, mt5.TIMEFRAME_D1, 1, 30)
            if r is not None and len(r) >= 22:
                closes[(a, b)] = r["close"]
    out = {c: [] for c in ORDRE}
    for (a, b), v in closes.items():
        ch = np.log(v[-1]) - np.log(v[-21])
        out[a].append(ch); out[b].append(-ch)
    return {c: float(np.mean(x)) * 100 for c, x in out.items() if x}


def mesures(sym, F):
    a = atr_d1(sym)
    m = {"H4": sens_structure(sym, mt5.TIMEFRAME_H4, 500, 1.0, a),
         "D1": sens_structure(sym, mt5.TIMEFRAME_D1, 400, 2.0, a),
         "MM H4": sens_mm(sym, mt5.TIMEFRAME_H4),
         "MM D1": sens_mm(sym, mt5.TIMEFRAME_D1)}
    b, q = sym[:3], sym[3:]
    m["Force 20 j"] = (1 if F[b] > F[q] else -1) if (b in F and q in F) else 0
    return m, a


def signe(sens):
    """+1 achat, -1 vente, 0 si pas de sens (« neutre », « mixte »)."""
    return {"achat": 1, "vente": -1}.get(sens, 0)


def verdict(mv_prix, sens_rapport, sens_mt5):
    """Qui avait raison ? mv_prix = mouvement du PRIX en ATR (+ = hausse).
    Corrigé le 25/12/2026 : un côté n'a raison que s'il avait un sens ET que le prix est allé dans ce sens.
    Avant, toute perte du rapport était comptée « MT5 », même si MT5 avait tort ou était « mixte »."""
    r, m = signe(sens_rapport), signe(sens_mt5)
    if r and r == m:
        return "accord (non compté)"
    if r and mv_prix * r >= SEUIL:
        return "RAPPORT"
    if m and mv_prix * m >= SEUIL:
        return "MT5"
    return "neutre"


def score(m, sens):
    k = signe(sens)
    if k == 0:
        return 0, len(m)
    return sum(1 for v in m.values() if v == k), len(m)


def derniere_semaine():
    f = sorted(glob.glob(os.path.join(DOS, "semaine_*.json")))
    if not f:
        sys.exit("aucune liste de surveillance")
    return f[-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bilan", action="store_true")
    ap.add_argument("--md")
    ap.add_argument("--fichier")
    x = ap.parse_args()
    fic = x.fichier or derniere_semaine()
    S = json.load(open(fic, encoding="utf-8"))
    if not mt5.initialize(path=TERMINAL):
        sys.exit("MT5 ne répond pas")
    F = forces20()
    L = [f"## Surveillance des désaccords rapport / MT5 (semaine du {S['lundi']}, {dt.datetime.now():%d/%m %H:%M} Paris)", "",
         "Carte de contexte, pas un signal. Mesures sur bougies clôturées : structure H4, structure D1, MM H4, MM D1, force des devises 20 j.", ""]
    if not x.bilan:
        L += ["| Paire | Rapport | MT5 lundi | Prix lundi → maintenant (ATR, sens du rapport) | Score sens rapport | Score sens MT5 | Ce qui a changé | État |", "|---|---|---|---|---|---|---|---|"]
    lignes_reg = []
    for p in S["paires"]:
        sym = p["paire"]; mt5.symbol_select(sym, True)
        m, a = mesures(sym, F)
        sr, n = score(m, p["sens_rapport"]); sm, _ = score(m, p["sens_mt5"])
        prix = mt5.symbol_info_tick(sym).bid
        mv_prix = (prix - p["prix_lundi"]) / p["atr_lundi"]
        mv = mv_prix * (signe(p["sens_rapport"]) or 1)  # rapport sans sens : mouvement brut du prix
        avant = p.get("mesures_lundi", {})
        chg = [f"{nom} {'+' if v > 0 else ('-' if v < 0 else '0')} (lundi {'+' if avant.get(nom, 0) > 0 else ('-' if avant.get(nom, 0) < 0 else '0')})"
               for nom, v in m.items() if avant and avant.get(nom) != v]
        sr_lundi = score(avant, p["sens_rapport"])[0] if avant else 0
        if sr >= 4 and sr_lundi >= 4 and p.get("blocage"):
            etat = f"technique MT5 d'accord depuis lundi ; reste bloqué par : {p['blocage']}"
        elif sr >= 4:
            etat = "MT5 REJOINT LE RAPPORT" + (" : à PROPOSER (règles devises à vérifier)" if p.get("rapport_trade") else " (pas de trade proposé par le rapport)")
        elif sm >= 4:
            etat = "MT5 maintient son avis"
        else:
            etat = "mixte"
        if x.bilan:
            qui = verdict(mv_prix, p["sens_rapport"], p["sens_mt5"])
            ref = "dans le sens du rapport" if signe(p["sens_rapport"]) else "de mouvement du prix (rapport sans sens)"
            if not qui.startswith("accord"):
                lignes_reg.append([S["lundi"], sym, p["rapport"], p["sens_rapport"], p["sens_mt5"], p["raison"], p["prix_lundi"], prix, round(mv, 2), qui])
            L.append(f"- **{sym}** : rapport « {p['rapport']} » ({p['sens_rapport']}) contre MT5 ({p['sens_mt5']}) : {p['prix_lundi']} → {prix} = {mv:+.2f} ATR {ref} → **{qui}**")
        else:
            L.append(f"| {sym} | {p['rapport']} ({p['sens_rapport']}) | {p['sens_mt5']} | {p['prix_lundi']} → {prix} ({mv:+.2f}) | {sr}/{n} | {sm}/{n} | {', '.join(chg) or 'rien'} | {etat} |")
    mt5.shutdown()
    if x.bilan and lignes_reg:
        from openpyxl import Workbook, load_workbook
        H = ["Semaine (lundi)", "Paire", "Rapport", "Sens du rapport", "Sens MT5", "Raison du désaccord", "Prix lundi", "Prix vendredi", "Mouvement (ATR, sens du rapport)", "Qui avait raison (seuil 0,5 ATR)"]
        if os.path.exists(REG):
            wb = load_workbook(REG); ws = wb.active
            deja = {(r[0], r[1]) for r in ws.iter_rows(min_row=2, values_only=True)}
        else:
            wb = Workbook(); ws = wb.active; ws.title = "Registre"; ws.append(H); deja = set()
        for r in lignes_reg:
            if (r[0], r[1]) not in deja:
                ws.append(r)
        rows = list(ws.iter_rows(min_row=2, values_only=True))
        tot = {k: sum(1 for r in rows if r[9] == k) for k in ("RAPPORT", "MT5", "neutre")}
        wb.save(REG)
        L += ["", f"Registre cumulé ({len(rows)} désaccords) : rapport {tot['RAPPORT']}, MT5 {tot['MT5']}, neutre {tot['neutre']}. Il faut 20 à 30 désaccords avant de conclure."]
    txt = "\n".join(L)
    print(txt)
    if x.md:
        open(x.md, "a", encoding="utf-8").write("\n\n" + txt + "\n")


if __name__ == "__main__":
    main()
