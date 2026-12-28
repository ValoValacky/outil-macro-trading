# Compare chaque jour le rapport or de janvier 2027 (XAUUSD/rapport_or_janvier_2027.json) aux vrais prix MT5.
# Usage : PYTHONIOENCODING=utf-8 python -u rapport_or.py [--md ../_risques/<date>.md]   (MT5 LECTURE SEULE, aucun ordre)
# Repères MT5 : 2 derniers sommets et creux H4 confirmés, haut/bas de la semaine passée, haut/bas 20 jours, MM20/50 H4, MM20 D1.
# « Confluence » = repère MT5 dans la zone ou à moins de 0,15 ATR D1 d'un bord. Carte de contexte, pas un signal.
import sys, os, json, argparse
import pandas as pd, MetaTrader5 as mt5
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structure_h4 import bars, atr_d1, zigzag, etiquettes, evenements, TERMINAL
sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__)); S = "XAUUSD"
f = lambda x, n=2: f"{x:,.{n}f}".replace(",", " ").replace(".", ",").replace("-", "−")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--md"); a = ap.parse_args()
    R = json.load(open(os.path.join(ICI, "..", S, "rapport_or_janvier_2027.json"), encoding="utf-8"))
    if not mt5.initialize(path=TERMINAL): sys.exit(f"MT5 ne répond pas : {mt5.last_error()}")
    t = mt5.symbol_info_tick(S); px = t.bid; A = atr_d1(S)
    h = bars(S, mt5.TIMEFRAME_H4, 500); d = bars(S, mt5.TIMEFRAME_D1, 400); w = bars(S, mt5.TIMEFRAME_W1, 10)
    c = h.close; dl = c.diff()
    rsi = 100 - 100 / (1 + dl.clip(lower=0).ewm(alpha=1/14, adjust=False).mean() / (-dl.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean())
    r = mt5.copy_rates_from_pos(S, mt5.TIMEFRAME_H4, 1, 21); tv = [x["tick_volume"] for x in r]; vol = tv[-1] / (sum(tv[-20:]) / 20)
    piv = etiquettes(zigzag(h, A)); sH4 = evenements(h, piv)[1]; sD1 = evenements(d, etiquettes(zigzag(d, 2 * A)))[1]
    rep = [(p, f"{'sommet' if k == 'H' else 'creux'} H4 du {q:%d/%m}") for q, k, p, *_ in [x for x in piv if x[1] == "H"][-2:] + [x for x in piv if x[1] == "B"][-2:]]
    rep += [(w.high.iloc[-1], "haut semaine passée"), (w.low.iloc[-1], "bas semaine passée"), (d.high.iloc[-20:].max(), "haut 20 j"), (d.low.iloc[-20:].min(), "bas 20 j"), (d.high.iloc[-60:].max(), "haut 60 j"), (d.low.iloc[-60:].min(), "bas 60 j"),
            (c.rolling(20).mean().iloc[-1], "MM20 H4"), (c.rolling(50).mean().iloc[-1], "MM50 H4"), (d.close.rolling(20).mean().iloc[-1], "MM20 D1")]
    b, u = h.iloc[-1], h.iloc[-2]
    sens = {1: "hausse", -1: "baisse", 0: "indéterminé"}
    L = [f"## Rapport or janvier 2027 contre MT5 ({pd.Timestamp.now():%d/%m %Hh%M} Paris)", "",
         f"Prix {f(px)} $ | dernière clôture H4 {f(b.close)} $ (volume {f(vol)} x moyenne 20) | RSI H4 {f(rsi.iloc[-1], 1)} (plus bas des 10 dernières bougies {f(rsi.iloc[-10:].min(), 1)}) | ATR D1 {f(A)} $ | structure H4 {sens[sH4]}, D1 {sens[sD1]}", "",
         "| Niveau du rapport | Prix du rapport | Où est le prix MT5 | Repères MT5 proches | Verdict |", "|---|---|---|---|---|"]
    for z in R["zones"]:
        lo, hi = z["bas"], z["haut"]
        ou = "DEDANS" if lo <= px <= hi else (f"{f(px - hi, 0)} $ au-dessus" if px > hi else f"{f(lo - px, 0)} $ en dessous") + f" ({f(min(abs(px - hi), abs(px - lo)) / A)} ATR)"
        v = [f"{n} {f(p)}" for p, n in rep if lo - .15 * A <= p <= hi + .15 * A]
        L.append(f"| {z['nom']} | {f(lo, 0)}{'' if lo == hi else ' – ' + f(hi, 0)} | {ou} | {' ; '.join(v) or 'aucun'} | {'CONFLUENCE' if v else 'pas de confluence'} |")
    corps = abs(b.close - b.open); bas = min(b.open, b.close) - b.low
    marteau = bas >= 2 * corps and min(b.open, b.close) >= b.low + .6 * (b.high - b.low)
    aval = u.close < u.open and b.close > b.open and b.close >= u.open and b.open <= u.close
    rejet, sortie = marteau or aval, rsi.iloc[-10:].min() < 30 <= rsi.iloc[-1]
    zone = b.low <= 3635 and b.close >= 3600
    inval = h[(h.index >= "2026-12-28") & (h.close < 3560)]; cass = h[(h.index >= "2026-12-28 20:00") & (h.close > 3670)]
    oui = lambda x: "oui" if x else "non"
    L += ["", f"- Scénario A (achat 3 615-3 635, SL 3 560) : bougie dans la zone {oui(zone)}, rejet haussier {oui(rejet)}, RSI sorti de la survente {oui(sortie)} -> {'CONDITIONS DU RAPPORT REMPLIES' if zone and rejet and sortie else 'conditions non remplies'}.",
          f"- Scénario B (cassure 3 670, SL 3 620) : clôture H4 au-dessus de 3 670 depuis le 28/12 : " + (f"oui, la première le {cass.index[0]:%d/%m %Hh} serveur ({f(cass.close.iloc[0])}) ; vérifier volume et retest." if len(cass) else "non."),
          "- Invalidation (clôture H4 sous 3 560) : " + (f"OUI, le {inval.index[0]:%d/%m %Hh} serveur ({f(inval.close.iloc[0])}) : le scénario haussier du rapport est mort." if len(inval) else "non, elle tient.")]
    for k, s in R["scenarios"].items():
        e = sum(s["entree"]) / 2; q = e - s["sl"]
        L.append(f"- Contrôle {k} avec nos règles : stop {f(q, 1)} $ = {f(q / A)} ATR D1 ({'OK' if q >= 1.2 * A else 'trop court, minimum 1,2 ATR = ' + f(1.2 * A, 0) + ' $'}) ; gains " + ", ".join(f"{f(x, 0)} = +{f((x - e) / q)} R" for x in s["tp"]) + ".")
    pos = mt5.positions_get() or []; usd = [p.symbol for p in pos if (p.symbol[3:6] == "USD" and p.type == 1) or (p.symbol[:3] == "USD" and p.type == 0)]
    L += [f"- Règle 1 : acheter l'or vend le dollar ; dollar acheté par : {', '.join(usd) or 'aucune position'} -> {'achat d’or INTERDIT' if usd else 'pas de blocage par les positions (vérifier controle_devises.py)'}.", "", "Carte de contexte, pas un signal : MT5 fait foi, ce rapport ne modifie jamais un plan seul.", ""]
    if pd.Timestamp.now() > pd.Timestamp(R["valable_jusqu_au"]) + pd.Timedelta(days=1): L.insert(1, "\nATTENTION : ce rapport a dépassé sa validité (31/01/2027).")
    txt = "\n".join(L); print(txt)
    if a.md: open(a.md, "a", encoding="utf-8").write("\n\n" + txt)
    mt5.shutdown()
main()
