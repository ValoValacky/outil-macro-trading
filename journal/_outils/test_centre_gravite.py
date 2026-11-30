"""Test Centre de Gravite (Belkhayate) : Squeeze et Ressort, D1 et H4, 28 paires + or.

Regles FIGEES AVANT de regarder les resultats (30/11/2026) :
- Centre = regression quadratique des CLOTURES sur les N=100 dernieres bougies, valeur au point final ;
  bandes = centre +/- k x ecart-type des residus. Aucune donnee future (calcul bougie par bougie).
- Squeeze : la bougie touche la bande a +/-2 ecarts-types ; mèche (cote de la bande) >= 50 % de la bougie ;
  volume (ticks) >= 1,5 x moyenne des 20 bougies precedentes ; entree dans le sens du retour vers le centre.
- Ressort : la mèche traverse le centre (centre dans la mèche), cloture du cote de la tendance (pente de la
  courbe au point final), mèche >= 50 % de la bougie ; entree dans le sens de la tendance.
- Entree a l'OUVERTURE de la bougie suivante ; resultat = (cloture apres k bougies - entree) x sens / ATR14.
- Frais : spread actuel du symbole (aller simple, en ATR) retire de chaque trade.
- Horizon principal fixe : D1 = 3 bougies, H4 = 6 bougies. Espacement : 1 evenement par symbole et par
  configuration tous les 'horizon' bougies (pas de chevauchement).
- Variantes de controle : sans condition de mèche / de volume (ablation), reversion pure de toute bougie.
Lecture seule MT5, aucun ordre.
"""
import MetaTrader5 as mt5, numpy as np, datetime as dt, itertools, sys
from numpy.lib.stride_tricks import sliding_window_view as swv
from collections import defaultdict

assert mt5.initialize(path=r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe")
CUR = ["USD", "EUR", "GBP", "JPY", "AUD", "NZD", "CAD", "CHF"]
SYMS = []
for a, b in itertools.permutations(CUR, 2):
    s = a + b
    if mt5.symbol_info(s) is not None and (b + a) not in SYMS and s not in SYMS:
        SYMS.append(s)
SYMS.append("XAUUSD")
print("Symboles :", len(SYMS), SYMS)

TF = {"D1": (mt5.TIMEFRAME_D1, 3, [1, 3, 5]), "H4": (mt5.TIMEFRAME_H4, 6, [1, 3, 6, 12])}
COUNTS = {"D1": [9000, 6000, 4000], "H4": [60000, 40000, 30000, 20000, 10000]}


def get(sym, tf):
    for cnt in COUNTS[tf]:
        r = mt5.copy_rates_from_pos(sym, TF[tf][0], 0, cnt)
        if r is not None and len(r) > 300:
            return r[:-1]  # on retire la bougie en cours
    return None


def reg_tools(N):
    x = np.arange(N, dtype=float)
    X = np.vstack([np.ones(N), x, x ** 2]).T
    G = np.linalg.inv(X.T @ X) @ X.T            # 3 x N
    P = X @ G                                   # N x N (matrice chapeau)
    end = X[-1] @ G                             # centre au point final
    der = np.array([0.0, 1.0, 2 * x[-1]]) @ G   # pente au point final
    return P, end, der


TOOLS = {}


def gravity(c, N):
    if N not in TOOLS:
        TOOLS[N] = reg_tools(N)
    P, end, der = TOOLS[N]
    Y = swv(c, N)
    cen = Y @ end
    slope = Y @ der
    res = Y - Y @ P.T
    sig = np.sqrt((res ** 2).sum(1) / (N - 3))
    pad = np.full(N - 1, np.nan)
    return np.r_[pad, cen], np.r_[pad, slope], np.r_[pad, sig]


def build(sym, tf, N=100):
    r = get(sym, tf)
    if r is None:
        return None
    t, o, h, l, c, v = r['time'], r['open'], r['high'], r['low'], r['close'], r['tick_volume'].astype(float)
    n = len(c)
    cen, slope, sig = gravity(c, N)
    tr = np.maximum(h[1:] - l[1:], np.maximum(abs(h[1:] - c[:-1]), abs(l[1:] - c[:-1])))
    cs = np.r_[0, np.cumsum(tr)]
    atr = np.full(n, np.nan)
    atr[14:] = (cs[14:] - cs[:-14]) / 14           # moyenne des 14 vrais ecarts finissant en i
    cv = np.r_[0, np.cumsum(v)]
    vavg = np.full(n, np.nan)
    vavg[20:] = (cv[20:n] - cv[0:n - 20]) / 20      # moyenne des 20 bougies PRECEDENTES
    rng = h - l
    body_hi, body_lo = np.maximum(o, c), np.minimum(o, c)
    lw = body_lo - l
    uw = h - body_hi
    ok = np.isfinite(cen) & np.isfinite(atr) & np.isfinite(vavg) & (rng > 0) & (sig > 0)
    low_b, up_b = cen - 2 * sig, cen + 2 * sig
    volsp = v >= 1.5 * vavg
    # --- Squeeze (retour vers le centre)
    s0b = ok & (l <= low_b); s0s = ok & (h >= up_b)
    s1b = s0b & (lw >= 0.5 * rng); s1s = s0s & (uw >= 0.5 * rng)
    s2b = s1b & volsp; s2s = s1s & volsp
    # --- Ressort (sens de la tendance)
    r0b = ok & (slope > 0) & (l <= cen) & (c > cen); r0s = ok & (slope < 0) & (h >= cen) & (c < cen)
    r1b = r0b & (cen <= body_lo) & (lw >= 0.5 * rng); r1s = r0s & (cen >= body_hi) & (uw >= 0.5 * rng)
    # --- controle : reversion pure de toute bougie (sens du retour vers le centre)
    allb = ok & (c < cen); alls = ok & (c > cen)
    setups = {
        "S0 touche +/-2 sigma": (s0b, s0s), "S1 + meche": (s1b, s1s), "S2 SQUEEZE complet": (s2b, s2s),
        "R0 centre touche": (r0b, r0s), "R1 RESSORT complet": (r1b, r1s),
        "C0 reversion de toute bougie": (allb, alls),
    }
    info = mt5.symbol_info(sym)
    spread = info.spread * info.point
    return dict(t=t, o=o, c=c, atr=atr, setups=setups, spread=spread, n=n)


def events(d, tf, name, spacing):
    out = []
    b, s = d['setups'][name]
    last = -10 ** 9
    ks = TF[tf][2]
    idx = np.where(b | s)[0]
    for i in idx:
        if i - last < spacing or i + max(ks) >= d['n']:
            continue
        sens = 1 if b[i] else -1
        if b[i] and s[i]:
            continue
        last = i
        e = d['o'][i + 1]
        cost = d['spread'] / d['atr'][i]
        res = {k: sens * (d['c'][i + k] - e) / d['atr'][i] - cost for k in ks}
        out.append((int(d['t'][i]), res, sens))
    return out


def summarize(evs, k, label, fmt_years=True):
    if not evs:
        print(f"  {label:34s} 0 cas"); return
    vals = np.array([e[1][k] for e in evs])
    # moyenne par date (correlation entre paires le meme jour) -> t-stat par date
    byd = defaultdict(list)
    for e in evs:
        byd[e[0] // 86400].append(e[1][k])
    dm = np.array([np.mean(x) for x in byd.values()])
    tstat = dm.mean() / (dm.std(ddof=1) / np.sqrt(len(dm))) if len(dm) > 2 and dm.std() > 0 else float('nan')
    years = defaultdict(list)
    for e in evs:
        years[dt.datetime.utcfromtimestamp(e[0]).year].append(e[1][k])
    ypos = sum(1 for y in years.values() if np.mean(y) > 0)
    print(f"  {label:34s} n={len(vals):5d} | net {vals.mean():+.3f} ATR | gagnants {100*(vals>0).mean():4.1f} % | t(par date) {tstat:+.2f} | annees > 0 : {ypos}/{len(years)}")


def run(tf, N=100, verbose=True):
    _, spacing, ks = TF[tf]
    D = {}
    for s in SYMS:
        d = build(s, tf, N)
        if d is not None:
            D[s] = d
    if verbose:
        n0 = min(d['n'] for d in D.values()); n1 = max(d['n'] for d in D.values())
        t0 = min(int(d['t'][0]) for d in D.values())
        t1 = max(int(d['t'][-1]) for d in D.values())
        print(f"\n=== {tf} (N={N}) : {len(D)} symboles, {n0}-{n1} bougies, du {dt.datetime.utcfromtimestamp(t0).date()} au {dt.datetime.utcfromtimestamp(t1).date()} ===")
        sp = {s: D[s]['spread'] / np.nanmedian(D[s]['atr']) for s in D}
        print("  frais moyens (spread / ATR median) : %.3f ATR (min %.3f, max %.3f)" % (np.mean(list(sp.values())), min(sp.values()), max(sp.values())))
    res = {}
    for name in D[SYMS[0]]['setups']:
        ev = []
        for s in D:
            ev += events(D[s], tf, name, spacing)
        res[name] = ev
    return D, res


if __name__ == "__main__":
    for tf in ("D1", "H4"):
        D, res = run(tf, 100)
        kmain = TF[tf][1]
        for k in TF[tf][2]:
            print(f"\n-- {tf} : resultat net apres {k} bougies" + ("  <== HORIZON PRINCIPAL" if k == kmain else ""))
            for name, ev in res.items():
                summarize(ev, k, name)
        # robustesse (hors reglage principal, a titre d'information)
        print(f"\n-- {tf} : sensibilite a la fenetre (squeeze/ressort complets, horizon {kmain})")
        for N in (60, 150):
            _, r2 = run(tf, N, verbose=False)
            for name in ("S2 SQUEEZE complet", "R1 RESSORT complet"):
                summarize(r2[name], kmain, f"N={N} {name}")
        # par sens (achat/vente) pour les configurations completes
        print(f"\n-- {tf} : achats / ventes separes (horizon {kmain})")
        for name in ("S2 SQUEEZE complet", "R1 RESSORT complet"):
            for sens, lab in ((1, "achats"), (-1, "ventes")):
                summarize([e for e in res[name] if e[2] == sens], kmain, f"{name[:2]} {lab}")
        # par instrument (top / flop) pour voir si ca se concentre
        print(f"\n-- {tf} : concentration par instrument (squeeze complet, horizon {kmain})")
        per = {}
        for s in D:
            e = events(D[s], tf, "S2 SQUEEZE complet", TF[tf][1])
            if len(e) >= 8:
                per[s] = (len(e), np.mean([x[1][kmain] for x in e]))
        for s, (nn, m) in sorted(per.items(), key=lambda x: -x[1][1])[:3] + sorted(per.items(), key=lambda x: -x[1][1])[-3:]:
            print(f"    {s:8s} n={nn:3d} net {m:+.3f} ATR")
        print(f"    instruments avec >= 8 cas : {len(per)} ; positifs : {sum(1 for v in per.values() if v[1] > 0)}")
    mt5.shutdown()
