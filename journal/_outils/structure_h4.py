# -*- coding: utf-8 -*-
"""Structure H4 (et D1) + concordance avec le biais du rapport fondamental.

Demande de l'utilisatrice du 04/12/2026 : avant de fixer une entrée, vérifier que le
graphique H4 (celui où elle prend ses swings) fait bien des hauts et des creux
montants (ou descendants) et qu'il CASSE sa structure dans le sens du rapport.

Lecture seule MT5. Aucun ordre envoyé.
Usage :
    python -u structure_h4.py CADJPY=achat AUDCAD=vente XAUUSD
    python -u structure_h4.py CADJPY=achat --md ..\\_risques\\2026-12-07.md

Méthode (sans voir l'avenir) :
- bougies CLOTURÉES seulement (la bougie en cours est ignorée) ;
- sommets/creux = zigzag : un pivot n'est confirmé que lorsque le prix est reparti
  d'au moins SEUIL x ATR D1 dans l'autre sens (1 ATR D1 en H4 = swings de swing trading, 2 en D1) ;
- haut plus haut (HH) / haut plus bas (LH), creux plus haut (HL) / creux plus bas (LL) ;
- cassure (BOS) = clôture au-delà du dernier pivot confirmé, dans le sens de la tendance ;
  changement de caractère (CHoCH) = première clôture au-delà, CONTRE la tendance.
Rappel : carte de lecture, pas un signal. Le robot structure (BOS/CHoCH) audité le
19/11/2026 n'avait aucun avantage ; cet outil sert à vérifier la COHÉRENCE d'un plan
(sens, entrée, stop), pas à prédire.
"""
import sys
import argparse
import MetaTrader5 as mt5
import pandas as pd

TERMINAL = r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe"


def bars(sym, tf, n):
    r = mt5.copy_rates_from_pos(sym, tf, 0, n)
    if r is None or len(r) == 0:
        return None
    df = pd.DataFrame(r)
    df["t"] = pd.to_datetime(df.time, unit="s")
    df = df.set_index("t")
    # 20/12/2026 : le week-end (forex fermé), la dernière bougie de vendredi est TERMINÉE :
    # on la garde (avant, elle était jetée comme « en cours »). Crypto : toujours ignorée.
    if marche_ferme(sym):
        return df
    return df.iloc[:-1]  # bougie en cours ignorée


def marche_ferme(sym):
    """Vrai du vendredi 23h au dimanche 23h (heure de Paris) pour tout sauf la crypto."""
    import datetime as _dt
    if sym.upper().startswith(("BTC", "ETH")):
        return False
    n = _dt.datetime.now()
    return n.weekday() == 5 or (n.weekday() == 6 and n.hour < 23) or (n.weekday() == 4 and n.hour >= 23)


def atr_d1(sym):
    d = bars(sym, mt5.TIMEFRAME_D1, 40)
    tr = pd.concat([d.high - d.low, (d.high - d.close.shift()).abs(),
                    (d.low - d.close.shift()).abs()], axis=1).max(axis=1)
    return float(tr.rolling(14).mean().iloc[-1])


def zigzag(df, seuil):
    """Pivots confirmés : liste de (date, 'H'/'B', prix, date_confirmation)."""
    piv = []
    sens = 0  # 1 = on cherche un sommet, -1 = un creux
    ext_p, ext_t = df.high.iloc[0], df.index[0]
    low_p, low_t = df.low.iloc[0], df.index[0]
    for t, h, l in zip(df.index, df.high, df.low):
        if sens >= 0:
            if h >= ext_p:
                ext_p, ext_t = h, t
            if sens == 1 and ext_p - l >= seuil:
                piv.append((ext_t, "H", ext_p, t)); sens = -1; low_p, low_t = l, t
                continue
        if sens <= 0:
            if l <= low_p:
                low_p, low_t = l, t
            if sens == -1 and h - low_p >= seuil:
                piv.append((low_t, "B", low_p, t)); sens = 1; ext_p, ext_t = h, t
                continue
        if sens == 0:
            if ext_p - l >= seuil and ext_t < t:
                piv.append((ext_t, "H", ext_p, t)); sens = -1; low_p, low_t = l, t
            elif h - low_p >= seuil and low_t < t:
                piv.append((low_t, "B", low_p, t)); sens = 1; ext_p, ext_t = h, t
    return piv


def etiquettes(piv):
    out, dh, db = [], None, None
    for t, k, p, c in piv:
        if k == "H":
            lab = "H" if dh is None else ("HH" if p > dh else "LH"); dh = p
        else:
            lab = "B" if db is None else ("HL" if p > db else "LL"); db = p
        out.append((t, k, p, c, lab))
    return out


def evenements(df, piv):
    """BOS / CHoCH : bougie par bougie, en ne connaissant que les pivots déjà confirmés
    (un pivot confirmé à la clôture de la bougie c n'est utilisable qu'à partir de la suivante)."""
    ev, tendance, j = [], 0, 0
    haut = bas = None  # derniers pivots confirmés pas encore cassés
    for t, c in zip(df.index, df.close):
        while j < len(piv) and piv[j][3] < t:
            if piv[j][1] == "H":
                haut = piv[j][2]
            else:
                bas = piv[j][2]
            j += 1
        if haut is not None and c > haut:
            ev.append((t, "BOS haussier" if tendance >= 0 else "CHoCH haussier", haut)); tendance = 1; haut = None
        elif bas is not None and c < bas:
            ev.append((t, "BOS baissier" if tendance <= 0 else "CHoCH baissier", bas)); tendance = -1; bas = None
    return ev, tendance


def tendance_pivots(lab):
    hs = [x for x in lab if x[1] == "H"][-2:]
    bs = [x for x in lab if x[1] == "B"][-2:]
    if len(hs) < 2 or len(bs) < 2:
        return "indéterminée"
    hh, hl = hs[-1][2] > hs[-2][2], bs[-1][2] > bs[-2][2]
    if hh and hl:
        return "HAUSSIÈRE (hauts et creux montants)"
    if not hh and not hl:
        return "BAISSIÈRE (hauts et creux descendants)"
    return "MIXTE (range / transition)"


def fmt(p, digits):
    return f"{p:.{digits}f}".replace(".", ",")


def analyse(sym, biais, digits):
    a = atr_d1(sym)
    lignes = []
    res = {}
    for nom, tf, n, mult in (("H4", mt5.TIMEFRAME_H4, 500, 1.0), ("D1", mt5.TIMEFRAME_D1, 400, 2.0)):
        df = bars(sym, tf, n)
        piv = etiquettes(zigzag(df, mult * a))
        ev, sens_ev = evenements(df, piv)
        forme = tendance_pivots(piv)
        dernier = ev[-1] if ev else None
        if sens_ev > 0:
            tend = "HAUSSIÈRE (dernière cassure vers le haut)"
        elif sens_ev < 0:
            tend = "BAISSIÈRE (dernière cassure vers le bas)"
        else:
            tend = "indéterminée"
        res[nom] = [tend, dernier, piv, df, None, 0.0, None]
        fd = "%d/%m %Hh" if nom == "H4" else "%d/%m"
        derniers = " → ".join(f"{x[4]} {fmt(x[2], digits)} ({x[0]:{fd}})" for x in piv[-5:])
        lignes.append(f"  {nom} : structure {tend} | hauts/creux : {forme}")
        lignes.append(f"       pivots : {derniers}")
        if len(piv) >= 2:
            t0, k0, p0, prev = piv[-1][0], piv[-1][1], piv[-1][2], piv[-2][2]
            apres = df.loc[df.index > t0]
            if k0 == "H" and len(apres):
                ext = float(apres.low.min()); pct = (p0 - ext) / (p0 - prev) * 100
                res[nom][4:7] = ["correction" if sens_ev > 0 and pct < 100 else "impulsion", pct, ext]
                lignes.append(f"       jambe en cours (pas encore confirmée) : baisse depuis {fmt(p0, digits)}, plus bas {fmt(ext, digits)} = {pct:.0f} % de la jambe {fmt(prev, digits)} → {fmt(p0, digits)}")
            elif k0 == "B" and len(apres):
                ext = float(apres.high.max()); pct = (ext - p0) / (prev - p0) * 100
                res[nom][4:7] = ["correction" if sens_ev < 0 and pct < 100 else "impulsion", pct, ext]
                lignes.append(f"       jambe en cours (pas encore confirmée) : hausse depuis {fmt(p0, digits)}, plus haut {fmt(ext, digits)} = {pct:.0f} % de la jambe {fmt(prev, digits)} → {fmt(p0, digits)}")
        if dernier:
            lignes.append(f"       dernier événement : {dernier[1]} le {dernier[0]:%d/%m %Hh} (clôture au-delà de {fmt(dernier[2], digits)})")
    tend4, ev4, piv4, df4, _, jambe_pct, ext4 = res["H4"]
    prix = float(df4.close.iloc[-1])
    hs = [x for x in piv4 if x[1] == "H"]; bs = [x for x in piv4 if x[1] == "B"]
    der_h = hs[-1][2] if hs else None; der_b = bs[-1][2] if bs else None
    lignes.insert(0, f"{sym} : dernière clôture H4 {fmt(prix, digits)} | ATR D1 {fmt(a, digits)}")
    # zone d'entrée proche (règle du 03/12) + repère structurel
    # RÈGLE MT5 PRIORITAIRE (11/12/2026) : si H4 ET D1 cassent dans le même sens, contre le rapport
    # (ou rapport « à éviter »), on suit MT5 : SELL/BUY LIMIT possible à 0,25 % seulement.
    sens4 = 1 if tend4.startswith("HAUSS") else -1 if tend4.startswith("BAISS") else 0
    tend1 = res["D1"][0]
    sens1 = 1 if tend1.startswith("HAUSS") else -1 if tend1.startswith("BAISS") else 0
    aligne = sens4 != 0 and sens4 == sens1
    sens_rap = 1 if biais == "achat" else -1 if biais == "vente" else 0
    mt5_prio = biais in ("achat", "vente", "eviter") and aligne and sens4 != sens_rap
    biais_rap = biais
    if biais == "eviter" and not aligne:
        lignes.append("  Rapport « à éviter » et H4/D1 pas d'accord entre eux -> PAS DE TRADE (règle MT5 prioritaire non remplie)")
    if mt5_prio:
        biais = "achat" if sens4 > 0 else "vente"
    if biais in ("achat", "vente"):
        if biais == "achat":
            z1, z2 = prix - 0.5 * a, prix - 0.25 * a
            inval = der_b
            ok_t = tend4.startswith("HAUSS")
        else:
            z1, z2 = prix + 0.25 * a, prix + 0.5 * a
            inval = der_h
            ok_t = tend4.startswith("BAISS")
        jambe = res["H4"][4]
        if mt5_prio:
            rap = "« à éviter »" if biais_rap == "eviter" else biais_rap.upper()
            etat = (f"H4 en correction ({jambe_pct:.0f} % de la dernière jambe) : zone logique pour un ordre LIMIT" if jambe == "correction"
                    else "H4 en impulsion : entrée LIMIT proche seulement, pas au marché")
            verdict = (f"MT5 PRIORITAIRE ({biais.upper()}) : rapport {rap} mais H4 ET D1 cassés dans le même sens ({biais}) : "
                       f"{'BUY' if biais == 'achat' else 'SELL'} LIMIT possible, risque 0,25 % seulement, trade marqué « MT5 contre le rapport » ; {etat}")
        elif ok_t and jambe == "correction":
            verdict = f"CONCORDANT, EN CORRECTION : la structure H4 a cassé dans le sens du rapport et corrige ({jambe_pct:.0f} % de la dernière jambe) : zone logique pour un ordre LIMIT"
        elif ok_t:
            verdict = "CONCORDANT, EN IMPULSION : la structure H4 va dans le sens du rapport ; le prix est en plein mouvement : entrée LIMIT proche seulement, pas au marché"
        else:
            verdict = ("CONTRAIRE : la dernière cassure H4 va contre le rapport, mais le D1 ne confirme pas : pas de trade "
                       "(ni dans le sens du rapport ni contre) avant une cassure H4 dans le sens du rapport ou un D1 aligné sur le H4")
        lignes.append(f"  Biais du rapport : {(biais_rap or '').upper()} | structures H4 {['baisse','indéterminée','hausse'][sens4+1]} / D1 {['baisse','indéterminée','hausse'][sens1+1]} -> {verdict}")
        lignes.append(f"  Zone d'entrée proche (0,25-0,5 ATR D1) : {fmt(min(z1, z2), digits)} – {fmt(max(z1, z2), digits)}")
        if inval is not None:
            dist = abs(prix - inval) / a
            dans = min(z1, z2) <= inval <= max(z1, z2)
            cote = "sous" if biais == "achat" else "au-dessus de"
            lignes.append(f"  Invalidation structurelle H4 = dernier {'creux' if biais == 'achat' else 'sommet'} {fmt(inval, digits)} "
                          f"({dist:.2f} ATR D1 du prix){' — DANS la zone d’entrée' if dans else ''} : stop {cote} ce niveau (+0,1 ATR), et au moins 1,2 ATR")
            if dist > 2.5 and ext4 is not None:
                lignes.append(f"  Le creux/sommet structurel est loin ({dist:.1f} ATR) : stop possible derrière l'extrême de la correction en cours {fmt(ext4, digits)} (+0,1 ATR, au moins 1,2 ATR) ; s'il est cassé en clôture H4, la correction devient un retournement.")
            if biais == "achat" and inval >= min(z1, z2):
                lignes.append("  Attention : le dernier creux est dans/au-dessus de la zone : une entrée plus basse casserait déjà la structure haussière.")
            if biais == "vente" and inval <= max(z1, z2):
                lignes.append("  Attention : le dernier sommet est dans/sous la zone : une entrée plus haute casserait déjà la structure baissière.")
    lignes.append("  Carte de lecture, pas un signal (robot structure audité le 19/11 : aucun avantage).")
    return "\n".join(lignes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paires", nargs="+", help="PAIRE ou PAIRE=achat / PAIRE=vente / PAIRE=eviter (rapport « à éviter »)")
    ap.add_argument("--md", help="ajoute le résultat à ce fichier markdown")
    args = ap.parse_args()
    if not mt5.initialize(path=TERMINAL):
        print("MT5 ne répond pas"); sys.exit(1)
    blocs = []
    for x in args.paires:
        sym, _, b = x.partition("=")
        sym = sym.upper(); b = b.lower() or None
        if not mt5.symbol_select(sym, True):
            blocs.append(f"{sym} : symbole introuvable"); continue
        digits = mt5.symbol_info(sym).digits
        try:
            blocs.append(analyse(sym, b, digits))
        except Exception as e:  # une paire en panne n'arrête pas les autres
            blocs.append(f"{sym} : erreur {e}")
    txt = "\n\n".join(blocs)
    print(txt)
    if args.md:
        with open(args.md, "a", encoding="utf-8") as f:
            f.write("\n\n## Structure H4 et concordance avec le rapport (structure_h4.py)\n\n```\n" + txt + "\n```\n")
    mt5.shutdown()


if __name__ == "__main__":
    main()
