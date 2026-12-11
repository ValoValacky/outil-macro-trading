# -*- coding: utf-8 -*-
"""
Réaction des devises à une annonce (Fed, NFP, CPI...) : qui a le plus bougé contre le dollar ?

Compare, en %, la clôture de la bougie juste AVANT l'annonce et la clôture N bougies APRÈS,
sur toutes les paires avec le dollar (EURUSD, GBPUSD, AUDUSD, NZDUSD, USDJPY, USDCAD, USDCHF, or).
En déduit le mouvement des paires croisées (ex. CADJPY ≈ %USDJPY − %USDCAD) et le compare au vrai.

MT5 en LECTURE SEULE. Aucun ordre envoyé.

Exemples (heure de PARIS, le serveur MT5 = Paris + 1 h) :
  python -u reaction_annonce.py --heure "2026-12-11 20:00"                       # Waller, H4
  python -u reaction_annonce.py --heure "2026-12-10 14:30" --tf H1 --apres 3      # CPI, 3 bougies H1 après
  python -u reaction_annonce.py --heure "2026-12-09 20:00" --croisees CADJPY AUDCAD EURCHF
Carte de lecture, pas un signal : la réaction d'un jour ne prédit pas le lendemain.
"""
import argparse
import sys
from datetime import datetime, timedelta

import MetaTrader5 as mt5

TERMINAL = r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe"
TFS = {"M15": (mt5.TIMEFRAME_M15, 15), "M30": (mt5.TIMEFRAME_M30, 30), "H1": (mt5.TIMEFRAME_H1, 60), "H4": (mt5.TIMEFRAME_H4, 240)}
# paire, devise d'en face, True si le dollar est la 1re devise (USDxxx)
PAIRES_USD = [("EURUSD", "EUR", False), ("GBPUSD", "GBP", False), ("AUDUSD", "AUD", False), ("NZDUSD", "NZD", False),
              ("USDJPY", "JPY", True), ("USDCAD", "CAD", True), ("USDCHF", "CHF", True), ("XAUUSD", "OR", False)]
NOMS = {"EUR": "euro", "GBP": "livre", "AUD": "dollar australien", "NZD": "dollar néo-zélandais", "JPY": "yen",
        "CAD": "dollar canadien", "CHF": "franc suisse", "OR": "or", "USD": "dollar"}
ART = {"EUR": "l'euro", "GBP": "la livre", "AUD": "le dollar australien", "NZD": "le dollar néo-zélandais", "JPY": "le yen",
       "CAD": "le dollar canadien", "CHF": "le franc suisse"}


def pct(a, b):
    return (b - a) / a * 100


def fr(x, d=2):
    return f"{x:+.{d}f}".replace(".", ",")


def mesure(sym, tf, minutes, t_srv, apres):
    """Clôture de la dernière bougie fermée avant l'annonce, et clôture N bougies après (ou prix actuel)."""
    r = mt5.copy_rates_range(sym, tf, t_srv - timedelta(days=5), t_srv + timedelta(minutes=minutes * (apres + 1)))
    if r is None or len(r) == 0:
        return None
    ts = [datetime.utcfromtimestamp(int(x)) for x in r["time"]]
    # bougie qui contient l'annonce : ouverture <= t < ouverture + durée
    idx = next((i for i, t in enumerate(ts) if t <= t_srv < t + timedelta(minutes=minutes)), None)
    if idx is None or idx == 0:
        return None
    depart = float(r["close"][idx - 1]); t_dep = ts[idx - 1] + timedelta(minutes=minutes)
    fin = idx + apres - 1
    maintenant = datetime.utcfromtimestamp(mt5.symbol_info_tick(sym).time)
    if fin < len(r) and ts[fin] + timedelta(minutes=minutes) <= maintenant:
        arrivee = float(r["close"][fin]); t_arr = ts[fin] + timedelta(minutes=minutes); etat = "clôturée"
    else:
        arrivee = mt5.symbol_info_tick(sym).bid; t_arr = maintenant; etat = "EN COURS (prix actuel)"
    bloc = r[idx:fin + 1] if fin < len(r) else r[idx:]
    haut, bas = float(max(bloc["high"])), float(min(bloc["low"]))
    return depart, arrivee, t_dep, t_arr, etat, haut, bas


def main():
    ap = argparse.ArgumentParser(description="Réaction des devises au dollar autour d'une annonce")
    ap.add_argument("--heure", required=True, help='heure de PARIS de l\'annonce, ex. "2026-12-11 20:00"')
    ap.add_argument("--tf", default="H4", choices=TFS, help="unité de temps (H4 par défaut ; H1 ou M15 = plus précis)")
    ap.add_argument("--apres", type=int, default=1, help="nombre de bougies après l'annonce (1 = la bougie de l'annonce)")
    ap.add_argument("--croisees", nargs="*", default=["CADJPY", "AUDCAD", "EURJPY", "GBPJPY", "EURCHF", "AUDJPY"],
                    help="paires sans dollar à expliquer")
    a = ap.parse_args()
    t_paris = datetime.strptime(a.heure, "%Y-%m-%d %H:%M")
    t_srv = t_paris + timedelta(hours=1)  # serveur MT5 = Paris + 1 h (hiver comme été)
    tf, minutes = TFS[a.tf]
    if not mt5.initialize(path=TERMINAL):
        print("MT5 ne répond pas"); sys.exit(1)

    print(f"=== Réaction à l'annonce de {t_paris:%d/%m %Hh%M} Paris ({t_srv:%Hh%M} serveur) | {a.tf}, {a.apres} bougie(s) après ===")
    print("Départ = clôture de la dernière bougie fermée AVANT l'annonce ; arrivée = clôture de la dernière bougie mesurée.")
    if a.tf == "H4":
        print("Attention H4 : la bougie de l'annonce contient aussi les heures d'AVANT l'annonce ; pour isoler la réaction, utiliser --tf H1 (ou M15).")
    print()
    usd_contre = {}
    print("| Paire | Départ | Arrivée | Variation | Haut-bas pendant | Le dollar contre... |")
    print("|---|---|---|---|---|---|")
    info = None
    for sym, dev, usd_d_abord in PAIRES_USD:
        if not mt5.symbol_select(sym, True):
            continue
        m = mesure(sym, tf, minutes, t_srv, a.apres)
        if not m:
            print(f"| {sym} | pas de données | | | | |"); continue
        dep, arr, t_dep, t_arr, etat, haut, bas = m
        info = (t_dep, t_arr, etat)
        v = pct(dep, arr)
        u = v if usd_d_abord else -v  # variation du dollar contre la devise
        usd_contre[dev] = u
        dg = mt5.symbol_info(sym).digits
        print(f"| {sym} | {dep:.{dg}f} | {arr:.{dg}f} | {fr(v)} % | {bas:.{dg}f} – {haut:.{dg}f} | {NOMS[dev]} : {fr(u)} % |")
    if info:
        print(f"\nPériode mesurée (heure serveur) : {info[0]:%d/%m %Hh%M} -> {info[1]:%d/%m %Hh%M} ; dernière bougie {info[2]}.")
    if not usd_contre:
        mt5.shutdown(); return

    devs = [d for d in usd_contre if d != "OR"]
    moy = sum(usd_contre[d] for d in devs) / len(devs)
    print(f"\nDollar en moyenne contre les 7 devises : {fr(moy)} % -> " +
          ("le dollar a MONTÉ" if moy > 0.05 else "le dollar a BAISSÉ" if moy < -0.05 else "le dollar n'a presque pas bougé"))
    print("\nQui a le plus réagi ? (classement : devise la plus FORTE face au dollar en premier)")
    for i, d in enumerate(sorted(devs, key=lambda d: usd_contre[d]), 1):
        print(f"  {i}. {NOMS[d]} ({d}) : le dollar a fait {fr(usd_contre[d])} % contre cette devise")
    if "OR" in usd_contre:
        print(f"  (or : le dollar a fait {fr(usd_contre['OR'])} % contre l'or)")

    if a.croisees:
        print("\nPaires croisées (sans dollar) : calcul ≈ %(USD contre la 2e devise) − %(USD contre la 1re), puis le vrai mouvement MT5")
        print("| Paire | Calcul | Vrai | Lecture |")
        print("|---|---|---|---|")
        for c in a.croisees:
            c = c.upper(); d1, d2 = c[:3], c[3:6]
            if d1 not in usd_contre or d2 not in usd_contre:
                continue
            calc = usd_contre[d2] - usd_contre[d1]
            vrai = "—"
            if mt5.symbol_select(c, True):
                m = mesure(c, tf, minutes, t_srv, a.apres)
                if m:
                    vrai = f"{fr(pct(m[0], m[1]))} %"
            plus_faible = d2 if calc > 0 else d1
            lect = (f"{ART[plus_faible]} a plus réagi (plus faible) -> {c} {'monte' if calc > 0 else 'baisse'}"
                    if abs(calc) >= 0.05 else "les deux devises ont réagi pareil -> presque rien")
            print(f"| {c} | {fr(calc)} % | {vrai} | {lect} |")
    print("\nCarte de lecture, pas un signal : la réaction à une annonce ne prédit pas la suite (aucun avantage testé).")
    mt5.shutdown()


if __name__ == "__main__":
    main()
