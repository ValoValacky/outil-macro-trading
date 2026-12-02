"""Test du DELTA (acheteurs agressifs - vendeurs agressifs) du futures EUR/USD 6E (CME, Databento) : 1 an, 2025-12-01 -> 2026-11-30.

REGLES FIGEES AVANT DE REGARDER LES RESULTATS (02/12/2026). Aucun reglage apres coup.
Donnees : data/cme_6e_delta_1min.csv (HORIIZON), minute : buy, sell, prix. Prix de resultat = prix du 6E lui-meme
(proche d'EURUSD) ; frais fixes = 1,0 pip aller-retour. Jours 'degraded' de Databento exclus. Heures en UTC.

T1 FLUX HORAIRE (continuation) : a chaque fin d'heure de 08h a 20h UTC, desequilibre I = (B-S)/(B+S) sur les 60 dernieres
   minutes ; z = (I - moyenne) / ecart-type sur les 500 heures PRECEDENTES. Si |z| >= 1,5 : position dans le sens de I
   pendant 1 h puis (autre test) 4 h. Pas de chevauchement (on saute les heures tant qu'une position est ouverte).
   Controle C1 : meme chose mais avec le rendement de l'heure (prix) au lieu du delta : le delta apporte-t-il quelque chose
   en plus du simple mouvement du prix ?
T2 JOURNEE (continuation) : delta de 06h a 20h UTC ; z vs 20 jours precedents ; si |z| >= 1,0 : position dans le sens du
   delta de 20h UTC a 20h UTC le lendemain.
T3 DIVERGENCE (retournement) : le prix bouge de 06h a 20h d'au moins la moyenne des 20 jours precedents de |mouvement| ET
   le delta a le sens contraire avec |I| >= mediane des 20 jours precedents -> position CONTRE le mouvement de prix, de 20h
   a 20h le lendemain.
Verification : resultats separes sur les 6 premiers mois (dec-mai) et les 6 derniers (juin-nov). Un signal n'est retenu que
s'il est positif net dans les DEUX moities.
"""
import numpy as np, pandas as pd, sys
from pathlib import Path

ROOT = Path(r"C:\Users\Tina\Desktop\VENTE CHAINE YOU TUBE AUTOMATIQUE AVEC CLAUDE CODE\HORIIZON\data\cme_6e_delta_1min.csv")
BAD = {"2026-01-31", "2026-03-15", "2026-03-16", "2026-03-21", "2026-04-10", "2026-05-24", "2026-11-01", "2026-11-08", "2026-11-15", "2026-11-22"}
COST = 1.0  # pips aller-retour
PIP = 1e-4

m = pd.read_csv(ROOT, parse_dates=["minute"], index_col="minute")
m = m[~m.index.strftime("%Y-%m-%d").isin(BAD)]
m = m[m.index.dayofweek < 5]
print("minutes :", len(m), "du", m.index[0], "au", m.index[-1])
# prix = dernier cours connu de la minute (avance en cas de trou court)
full = m.index
px = m["close"]

# ---------- heures
h = m.resample("1h").agg(buy=("buy", "sum"), sell=("sell", "sum"), close=("close", "last"), n=("n", "sum"))
h = h[h["n"] >= 200]  # heures avec assez de transactions
h["I"] = (h.buy - h.sell) / (h.buy + h.sell)
h["ret"] = h["close"].diff() / PIP
# z-score sur 500 heures PRECEDENTES (shift pour ne pas voir l'heure courante)
for col in ("I", "ret"):
    mu = h[col].shift(1).rolling(500, min_periods=300).mean(); sd = h[col].shift(1).rolling(500, min_periods=300).std()
    h["z_" + col] = (h[col] - mu) / sd
# l'heure indexee t couvre [t, t+1h) : la decision est prise a t+1h, au cours h.close
h["t_end"] = h.index + pd.Timedelta(hours=1)
hc = h["close"]


def price_at(ts):
    """dernier cours connu jusqu'a ts (inclus)"""
    i = px.index.searchsorted(ts, side="right") - 1
    return px.iloc[i] if i >= 0 and (ts - px.index[i]) <= pd.Timedelta(minutes=30) else np.nan


def run_hourly(col, horizon_h, thr=1.5):
    res = []
    busy_until = pd.Timestamp("1970-01-01", tz="UTC")
    for t, r in h.iterrows():
        te = r["t_end"]
        if te < busy_until or not (8 <= te.hour <= 20) or np.isnan(r["z_" + col]) or abs(r["z_" + col]) < thr:
            continue
        sens = 1 if r["z_" + col] > 0 else -1
        p0 = price_at(te); p1 = price_at(te + pd.Timedelta(hours=horizon_h))
        if np.isnan(p0) or np.isnan(p1):
            continue
        res.append((te, sens * (p1 - p0) / PIP - COST))
        busy_until = te + pd.Timedelta(hours=horizon_h)
    return pd.DataFrame(res, columns=["t", "net"]).set_index("t")


def show(df, label):
    if len(df) == 0:
        print(f"  {label:44s} 0 cas"); return
    v = df["net"].values
    mid = pd.Timestamp("2026-06-01", tz="UTC")
    a, b = df[df.index < mid]["net"], df[df.index >= mid]["net"]
    t = v.mean() / (v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 2 and v.std() > 0 else float("nan")
    print(f"  {label:44s} n={len(v):4d} | net {v.mean():+6.2f} pips | gagnants {100*(v>0).mean():4.1f} % | t {t:+.2f} | dec-mai {a.mean():+6.2f} (n={len(a)}) | juin-nov {b.mean():+6.2f} (n={len(b)})")


print("\n=== T1 flux horaire (continuation, |z|>=1,5), resultat net en pips apres 1 pip de frais ===")
for hz in (1, 4):
    show(run_hourly("I", hz), f"T1 delta -> {hz} h")
    show(run_hourly("ret", hz), f"C1 prix seul (controle) -> {hz} h")
print("  (si le signe est inverse, retournement = l'oppose du net, avant frais)")

# ---------- jours
def day_stats():
    rows = []
    for d, g in m.groupby(m.index.date):
        w = g.between_time("06:00", "19:59")
        if len(w) < 400:
            continue
        B, S = w.buy.sum(), w.sell.sum()
        rows.append(dict(date=pd.Timestamp(d, tz="UTC"), I=(B - S) / (B + S), move=(w.close.iloc[-1] - w.open.iloc[0]) / PIP))
    return pd.DataFrame(rows).set_index("date")


D = day_stats()
D["absmove_avg"] = D["move"].abs().shift(1).rolling(20, min_periods=15).mean()
D["absI_med"] = D["I"].abs().shift(1).rolling(20, min_periods=15).median()
mu = D["I"].shift(1).rolling(20, min_periods=15).mean(); sd = D["I"].shift(1).rolling(20, min_periods=15).std()
D["zI"] = (D["I"] - mu) / sd
dates = list(D.index)


def next_day_out(d, sens):
    i = dates.index(d)
    if i + 1 >= len(dates):
        return None
    t0 = d + pd.Timedelta(hours=20); t1 = dates[i + 1] + pd.Timedelta(hours=20)
    if (dates[i + 1] - d).days > 4:
        return None
    p0, p1 = price_at(t0), price_at(t1)
    if np.isnan(p0) or np.isnan(p1):
        return None
    return sens * (p1 - p0) / PIP - COST


print("\n=== T2 / T3 : journee, de 20h UTC a 20h UTC le lendemain ===")
r2, r3 = [], []
for d, r in D.iterrows():
    if not np.isnan(r["zI"]) and abs(r["zI"]) >= 1.0:
        v = next_day_out(d, 1 if r["zI"] > 0 else -1)
        if v is not None: r2.append((d, v))
    if not np.isnan(r["absmove_avg"]) and abs(r["move"]) >= r["absmove_avg"] and abs(r["I"]) >= r["absI_med"] and np.sign(r["I"]) == -np.sign(r["move"]):
        v = next_day_out(d, -int(np.sign(r["move"])))
        if v is not None: r3.append((d, v))
show(pd.DataFrame(r2, columns=["t", "net"]).set_index("t"), "T2 delta du jour -> lendemain (continuation)")
show(pd.DataFrame(r3, columns=["t", "net"]).set_index("t"), "T3 divergence prix/delta -> retournement")
print("  jours analyses :", len(D))
