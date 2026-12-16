"""Alerte DUREE DES TRADES (ajoutee le 2026-12-15 apres le test « arret par le temps »).

LECTURE SEULE MT5 : n'envoie jamais d'ordre, ne ferme rien. Ce n'est PAS une regle de trading :
c'est un signal « a relire » pour les trades ouverts depuis longtemps sans avoir avance.

Alerte = position ouverte depuis au moins 5 clotures D1 (jours de bourse : lundi a vendredi, jour d'ouverture
compris) ET gain latent < +0,5 R (R = risque jusqu'au SL INITIAL de l'ordre d'ouverture ; gain latent = profit + swap).
Origine : test D1 28 paires 2005-2026 (dossier Test Arret Par Le Temps) : une sortie au 5e jour gagnait en
moyenne +0,02 R par trade (petit, plan type sans avantage), rien au-dela de 20 jours. Nos cibles reelles sont
posees sur la structure : aucune fermeture automatique, la decision reste a l'utilisatrice.

Usage :
  PYTHONIOENCODING=utf-8 python -u duree_trades.py [--md chemin_note.md]     point du jour + journal
  PYTHONIOENCODING=utf-8 python -u duree_trades.py --bilan                   ce qui s'est passe apres les alertes
Journal : ..\\_surveillance\\alerte_duree.csv (une ligne par trade alerte, a conserver 8 a 12 semaines).
"""
import csv, sys, datetime as dt, pathlib
import MetaTrader5 as mt5

TERMINAL = r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe"
ROOT = pathlib.Path(__file__).resolve().parents[1]          # .../journal
LOG = ROOT / "_surveillance" / "alerte_duree.csv"
SEUIL_JOURS = 5          # clotures D1 (lundi-vendredi), jour d'ouverture compris
SEUIL_R = 0.5
QUI = {20260801: "robot structure-bot", 20260827: "robot HORIIZON", 20260828: "robot Gold Watch", 20260829: "scanner HA-Ichimoku",
       20260900: "Magic Panel", 20260910: "robot exécutant", 0: "manuel"}
CHAMPS = ["date_alerte", "ticket", "symbole", "sens", "lot", "prix_ouverture", "sl", "ouvert_le", "jours", "R_alerte", "risque_usd", "qui"]


def sl_initial(p):
    """SL de l'ordre d'ouverture (le SL actuel peut avoir ete deplace : R serait alors fausse). Repli : SL actuel."""
    try:
        h = sorted(mt5.history_orders_get(position=p.ticket) or [], key=lambda o: o.time_setup)
        for o in h:
            if o.sl:
                return o.sl
    except Exception:
        pass
    return p.sl


def risque_usd(p):
    sl = sl_initial(p)
    if not sl:
        return None
    t = mt5.ORDER_TYPE_BUY if p.type == 0 else mt5.ORDER_TYPE_SELL
    x = mt5.order_calc_profit(t, p.symbol, p.volume, p.price_open, sl)
    return None if x is None else abs(x)


def jours_bourse(symbole, ouvert_le):
    """Nombre de clotures D1 du lundi au vendredi depuis le jour d'ouverture compris (bougie du jour non fermee exclue)."""
    d0 = dt.datetime(ouvert_le.year, ouvert_le.month, ouvert_le.day)
    r = mt5.copy_rates_range(symbole, mt5.TIMEFRAME_D1, d0 - dt.timedelta(days=1), dt.datetime.utcnow() + dt.timedelta(days=2))
    if r is None or len(r) < 2:
        return None
    n = 0
    for bar in r[:-1]:                       # la derniere bougie D1 est celle du jour, non fermee
        d = dt.datetime.utcfromtimestamp(int(bar["time"]))
        if d >= d0 and d.weekday() < 5:
            n += 1
    return n


def lire_positions():
    out = []
    for p in mt5.positions_get() or []:
        if p.type not in (0, 1):
            continue
        ouvert = dt.datetime.utcfromtimestamp(p.time)
        risque = risque_usd(p)
        latent = p.profit + p.swap
        r = None if not risque else latent / risque
        n = jours_bourse(p.symbol, ouvert)
        alerte = n is not None and n >= SEUIL_JOURS and (r is None or r < SEUIL_R)
        out.append(dict(ticket=p.ticket, symbole=p.symbol, sens="achat" if p.type == 0 else "vente", lot=p.volume, prix_ouverture=p.price_open,
                        sl=p.sl, ouvert_le=ouvert.strftime("%Y-%m-%d %H:%M"), jours=n, R=r, risque_usd=risque, latent=latent,
                        qui=QUI.get(p.magic, f"magic {p.magic}"), alerte=alerte))
    return out


def deja_logue():
    if not LOG.exists():
        return set()
    with open(LOG, encoding="utf-8", newline="") as f:
        return {row["ticket"] for row in csv.DictReader(f)}


def ecrire_log(lignes, aujourdhui):
    vus = deja_logue(); nouveaux = [l for l in lignes if l["alerte"] and str(l["ticket"]) not in vus]
    if not nouveaux:
        return 0
    LOG.parent.mkdir(parents=True, exist_ok=True)
    neuf = not LOG.exists()
    with open(LOG, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CHAMPS)
        if neuf:
            w.writeheader()
        for l in nouveaux:
            w.writerow(dict(date_alerte=aujourdhui, ticket=l["ticket"], symbole=l["symbole"], sens=l["sens"], lot=l["lot"],
                            prix_ouverture=l["prix_ouverture"], sl=l["sl"], ouvert_le=l["ouvert_le"], jours=l["jours"],
                            R_alerte="" if l["R"] is None else round(l["R"], 2), risque_usd="" if l["risque_usd"] is None else round(l["risque_usd"], 2), qui=l["qui"]))
    return len(nouveaux)


def fmt_r(r):
    return "SL absent" if r is None else f"{r:+.2f} R"


def point_du_jour(md):
    lignes = lire_positions(); today = dt.date.today().isoformat()
    txt = ["## Alerte durée des trades (carte de contexte, pas une règle)", ""]
    if not lignes:
        txt.append("Aucune position ouverte : rien à relire.")
    else:
        txt += ["| Position | Qui | Ouverte le | Jours de bourse | Gain latent | Alerte |", "|---|---|---|---|---|---|"]
        for l in lignes:
            tag = "**À RELIRE** (≥ 5 clôtures, moins de +0,5 R)" if l["alerte"] else "ok"
            txt.append(f"| {l['symbole']} {l['sens']} {l['lot']} lot | {l['qui']} | {l['ouvert_le']} | {l['jours']} | {fmt_r(l['R'])} ({l['latent']:+.0f} $) | {tag} |")
    n = ecrire_log(lignes, today)
    a = [l for l in lignes if l["alerte"]]
    txt += ["", f"{len(a)} trade(s) à relire." if a else "Aucun trade à relire.",
            "À relire = se demander si le scénario de la structure est toujours là et si la cible reste réaliste ; "
            "aucune fermeture automatique, aucune règle changée, rien n'est conseillé dans l'heure après une annonce forte."
            + (f" ({n} nouvelle(s) ligne(s) ajoutée(s) au journal alerte_duree.csv.)" if n else "")]
    out = "\n".join(txt)
    print(out)
    if md:
        p = pathlib.Path(md)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "a", encoding="utf-8") as f:
            f.write("\n\n" + out + "\n")


def bilan():
    if not LOG.exists():
        print("Journal vide : aucune alerte enregistrée pour l'instant."); return
    with open(LOG, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    ouverts = {p.ticket for p in mt5.positions_get() or []}
    since = dt.datetime(2026, 12, 1); fin = dt.datetime.utcnow() + dt.timedelta(days=2)
    deals = mt5.history_deals_get(since, fin) or []
    par_pos = {}
    for d in deals:
        par_pos.setdefault(d.position_id, []).append(d)
    res = []
    print("| Ticket | Paire | Alerte le | R à l'alerte | État | R final | Après l'alerte |\n|---|---|---|---|---|---|---|")
    for r in rows:
        t = int(r["ticket"]); ra = float(r["R_alerte"]) if r["R_alerte"] != "" else None
        risque = float(r["risque_usd"]) if r["risque_usd"] != "" else None
        if t in ouverts:
            print(f"| {t} | {r['symbole']} | {r['date_alerte']} | {fmt_r(ra)} | encore ouverte | — | — |"); continue
        ds = par_pos.get(t, [])
        sortie = [d for d in ds if d.entry == mt5.DEAL_ENTRY_OUT]
        if not sortie or not risque:
            print(f"| {t} | {r['symbole']} | {r['date_alerte']} | {fmt_r(ra)} | fermée (détail introuvable) | — | — |"); continue
        net = sum(d.profit + d.swap + d.commission for d in ds)
        rf = net / risque
        diff = None if ra is None else rf - ra
        res.append(diff)
        print(f"| {t} | {r['symbole']} | {r['date_alerte']} | {fmt_r(ra)} | fermée | {rf:+.2f} R | {'—' if diff is None else f'{diff:+.2f} R'} |")
    ok = [x for x in res if x is not None]
    print(f"\nTrades alertés puis fermés : {len(ok)}." + (f" Moyenne (R final − R à l'alerte) = {sum(ok)/len(ok):+.2f} R" if ok else ""))
    print("Lecture : positif = garder après l'alerte a rapporté ; négatif = couper à l'alerte aurait été mieux. "
          "Attendre 8 à 12 semaines (idéalement 20 cas) avant d'en conclure quoi que ce soit ; ce n'est pas une règle.")


if __name__ == "__main__":
    md = sys.argv[sys.argv.index("--md") + 1] if "--md" in sys.argv else None
    if not mt5.initialize(path=TERMINAL):
        print("MT5 ne répond pas :", mt5.last_error()); sys.exit(1)
    try:
        bilan() if "--bilan" in sys.argv else point_du_jour(md)
    finally:
        mt5.shutdown()
