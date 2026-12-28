# Contrôle des alertes MT5 (Screener MM, Swing_Patterns, Valoalgo...). MT5 en LECTURE SEULE, aucun ordre.
# Usage : PYTHONIOENCODING=utf-8 python -u controle_alertes.py GBPUSD USDJPY ... (paires citées par les alertes)
# Ajoute toujours les paires des positions et des ordres réels. Affiche, par paire :
#   alignement des moyennes (prix, MM20, 50, 100, 200) en H4 et D1, bougie CLÔTURÉE et bougie EN COURS,
#   MM20 D1, dernière bougie H4 clôturée et son volume / moyenne 20.
import sys, json, os, glob
import pandas as pd, MetaTrader5 as mt5
sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
if not mt5.initialize(path=r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe"):
    sys.exit(f"MT5 ne répond pas : {mt5.last_error()}")

def score(c):
    v = [c.iloc[-1]] + [c.rolling(k).mean().iloc[-1] for k in (20, 50, 100, 200)]
    up = sum(v[i] > v[i + 1] for i in range(4))
    return f"HAUSSE {up}/4" if up > 2 else f"BAISSE {4 - up}/4" if up < 2 else "mixte 2/4"

pos, ords = mt5.positions_get(), mt5.orders_get()
if pos is None or ords is None:
    sys.exit(f"Positions ou ordres illisibles : {mt5.last_error()}")
print("== Positions")
for p in pos:
    print(f"{p.symbol} {'achat' if p.type == 0 else 'vente'} {p.volume} @{p.price_open} | prix {p.price_current} SL {p.sl} TP {p.tp} | {p.profit + p.swap:+.2f}")
print("== Ordres en attente")
T = {2: "BUY LIMIT", 3: "SELL LIMIT", 4: "BUY STOP", 5: "SELL STOP"}
for o in ords:
    print(f"{o.symbol} {T.get(o.type, o.type)} {o.volume_current} @{o.price_open} | prix {o.price_current} SL {o.sl} TP {o.tp}")
print("== Plans en veille ou en attente (plan_actif.json)")
for f in sorted(glob.glob(os.path.join(ICI, "..", "*", "suivi", "plan_actif.json"))):
    d = json.load(open(f, encoding="utf-8"))
    for p in d.get("plans", []):
        if p.get("statut") in ("en_veille", "en_attente", "armé"):
            print(f"{os.path.basename(os.path.dirname(os.path.dirname(f)))} {p['id']} {p.get('side', '?')} {p.get('type')} {p.get('entry')} | {p['statut']} | valable jusqu'au {d.get('valid_until')}")
print("== Vérification des alertes (clôturé = bougie fermée ; en cours = peut encore changer)")
for s in dict.fromkeys(sys.argv[1:] + [p.symbol for p in pos] + [o.symbol for o in ords]):
    if not mt5.symbol_select(s, True):
        print(f"{s} : symbole introuvable dans MT5"); continue
    out = []
    for nom, tf in (("H4", mt5.TIMEFRAME_H4), ("D1", mt5.TIMEFRAME_D1)):
        r = mt5.copy_rates_from_pos(s, tf, 0, 260)
        if r is None or len(r) < 202:
            out.append(f"{nom} : pas assez d'historique"); continue
        d = pd.DataFrame(r); c = d.close
        out.append(f"{nom} clôturé {score(c.iloc[:-1])}, en cours {score(c)}")
        if nom == "H4":
            b = d.iloc[-2]; rv = b.tick_volume / d.tick_volume.iloc[-21:-1].mean()
            h4 = f"dernière H4 clôturée {pd.to_datetime(b.time, unit='s'):%d/%m %Hh} serveur : {b.open} -> {b.close}, volume {rv:.2f} x moyenne 20"
        else:
            h4 += f" | prix {c.iloc[-1]}, MM20 D1 {c.rolling(20).mean().iloc[-1]:.5f}"
    print(f"{s} | " + " | ".join(out) + (f" | {h4}" if len(r if r is not None else []) >= 202 else ""))
mt5.shutdown()
