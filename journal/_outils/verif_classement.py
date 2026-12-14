# Vérifie sur MT5 un changement de classement d'une devise annoncé par le rapport fondamental
# (règle de l'utilisatrice du 14/12/2026, après « CAD de la 1re à la 7e place en une semaine »).
# Pour chaque devise demandée : rang et variation sur 5 j et 20 j (28 paires, clôtures D1, bougie du jour ignorée),
# variation contre chacune des 7 autres devises depuis une date (veille de l'évènement), et structure H4 / D1
# (dernière cassure en clôture, via structure_h4.py) de chacune de ses 7 paires, lue « du point de vue de la devise ».
# Lecture seule MT5. Carte de contexte, pas un signal.
# Usage : PYTHONIOENCODING=utf-8 python -u verif_classement.py CAD [AUD ...] [--depuis 2026-12-08] [--md ..\_risques\<date>.md]
import sys, argparse, itertools, MetaTrader5 as mt5, pandas as pd
import structure_h4 as sh
sys.stdout.reconfigure(encoding="utf-8")

DEV = ["USD", "EUR", "GBP", "JPY", "CHF", "CAD", "AUD", "NZD"]
ORDRE = ["EUR", "GBP", "AUD", "NZD", "USD", "CAD", "CHF", "JPY"]  # ordre de cotation standard

def paire(a, b):
    return (a + b, 1) if ORDRE.index(a) < ORDRE.index(b) else (b + a, -1)

def d1(sym, n=60):
    r = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 0, n)
    d = pd.DataFrame(r); d["time"] = pd.to_datetime(d.time, unit="s")
    return d.set_index("time").close.iloc[:-1]

def sens_struct(txt, tf):
    for l in txt.splitlines():
        if l.strip().startswith(f"{tf} :"):
            return 1 if "structure HAUSS" in l else -1 if "structure BAISS" in l else 0
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("devises", nargs="+")
    ap.add_argument("--depuis", help="date AAAA-MM-JJ (clôture de référence, ex. veille de la banque centrale)")
    ap.add_argument("--md")
    a = ap.parse_args()
    if not mt5.initialize(path=sh.TERMINAL):
        print("MT5 ne répond pas"); return
    closes = {}
    for x, y in itertools.combinations(DEV, 2):
        p, _ = paire(x, y); closes[p] = d1(p)
    def force(n):
        f = {}
        for c in DEV:
            v = []
            for o in DEV:
                if o == c: continue
                p, k = paire(c, o); s = closes[p]
                v.append(k * (s.iloc[-1] / s.iloc[-1 - n] - 1) * 100)
            f[c] = sum(v) / len(v)
        return f
    f5, f20 = force(5), force(20)
    r5 = {c: i + 1 for i, c in enumerate(sorted(DEV, key=lambda c: -f5[c]))}
    r20 = {c: i + 1 for i, c in enumerate(sorted(DEV, key=lambda c: -f20[c]))}
    fin = next(iter(closes.values())).index[-1]
    L = [f"## Vérification MT5 d'un changement de classement (clôtures D1 jusqu'au {fin:%d/%m/%Y})", ""]
    for c in [d.upper() for d in a.devises]:
        L += [f"### {c} : 20 jours {f20[c]:+.2f} % (rang {r20[c]}/8) | 5 jours {f5[c]:+.2f} % (rang {r5[c]}/8)", ""]
        L += ["| Contre | depuis le " + (a.depuis or "—") + " | 5 j | 20 j | Paire | H4 de la paire | D1 de la paire | Structure du point de vue de " + c + " |", "|---|---|---|---|---|---|---|---|"]
        for o in DEV:
            if o == c: continue
            p, k = paire(c, o); s = closes[p]
            dep = ""
            if a.depuis:
                b = s[s.index <= pd.Timestamp(a.depuis)]
                dep = f"{k * (s.iloc[-1] / b.iloc[-1] - 1) * 100:+.2f} %" if len(b) else "—"
            v5 = k * (s.iloc[-1] / s.iloc[-6] - 1) * 100; v20 = k * (s.iloc[-1] / s.iloc[-21] - 1) * 100
            txt = sh.analyse(p, None, mt5.symbol_info(p).digits)
            s4, s1 = k * sens_struct(txt, "H4"), k * sens_struct(txt, "D1")
            mot = {1: "hausse", -1: "baisse", 0: "?"}
            lect = (f"{c} en hausse H4+D1" if s4 == s1 == 1 else f"{c} en baisse H4+D1" if s4 == s1 == -1 else "H4 et D1 pas d'accord")
            L.append(f"| {o} | {dep} | {v5:+.2f} % | {v20:+.2f} % | {p} | {mot[sens_struct(txt,'H4')]} | {mot[sens_struct(txt,'D1')]} | {lect} |")
        nb = sum(1 for o in DEV if o != c and k_sign(c, o, closes) < 0)
        L += ["", f"Lecture : {c} en baisse sur 5 jours contre {nb} devises sur 7. Un déclassement du rapport est CONFIRMÉ par les prix seulement s'il se voit sur 5 j ET dans la structure H4/D1 ; sinon c'est une note de fondamentaux, pas encore une réalité de prix (à dire, et à surveiller).", ""]
    L.append("Carte de contexte, pas un signal (test du 30/10 : aucun avantage aux classements de devises).")
    out = "\n".join(L)
    import re
    out = re.sub(r"(\d)\.(\d)", r"\1,\2", out)
    print(out)
    if a.md:
        open(a.md, "a", encoding="utf-8").write("\n\n" + out + "\n")
    mt5.shutdown()

def k_sign(c, o, closes):
    p, k = paire(c, o); s = closes[p]
    return k * (s.iloc[-1] / s.iloc[-6] - 1)

if __name__ == "__main__":
    main()
