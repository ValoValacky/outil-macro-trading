"""Tests des règles du robot exécutant (sans MT5). Lancer : python -m pytest -q test_robot_executant.py"""
import datetime as dt
import robot_executant as r

T = dt.datetime


def test_cote_limit_et_stop():
    # BUY LIMIT : le prix doit être AU-DESSUS de l'entrée
    assert r.cote_ok("buy", "limit", 1.0, 1.0010, 1.0011)[0]
    assert not r.cote_ok("buy", "limit", 1.0, 0.9990, 0.9991)[0]
    # SELL LIMIT : le prix doit être SOUS l'entrée (cas EURUSD A : entrée 1,1100, prix 1,0974)
    assert r.cote_ok("sell", "limit", 1.1100, 1.0974, 1.0975)[0]
    # SELL STOP : le prix doit être AU-DESSUS (cas EURUSD B : entrée 1,0975, prix 1,0974 -> pas posable)
    assert not r.cote_ok("sell", "stop", 1.0975, 1.0974, 1.0975)[0]
    # BUY STOP : le prix doit être SOUS l'entrée (cas GBPAUD B : entrée 1,9535, prix 1,9601 -> pas posable)
    assert not r.cote_ok("buy", "stop", 1.9535, 1.9600, 1.9602)[0]


def test_tp_deja_passe():
    assert r.tp_deja_passe("sell", 1.09698, 1.09640, 1.09645)      # ordre HORIIZON du 18/11
    assert not r.tp_deja_passe("buy", 2.4150, 2.3987, 2.3989)             # GBPNZD A : TP encore au-dessus
    assert r.tp_deja_passe("buy", 2.3900, 2.3987, 2.3989)


def test_lot_arrondi_vers_le_bas():
    # 250 $ de risque, 161 pip x 5,50 $ = 885,5 $ par lot -> 0,28 lot (jamais 0,29)
    assert r.lot_pour_risque(250, 885.5, 0.01, 0.01, 50) == 0.28
    assert r.lot_pour_risque(1, 885.5, 0.01, 0.01, 50) == 0.0          # trop petit
    assert r.lot_pour_risque(250, 0, 0.01, 0.01, 50) == 0.0            # SL invalide


def test_correspondance_ordre():
    assert r.correspond("GBPNZD", "buy", "limit", 2.3811, "GBPNZD", 2, 2.38110)
    assert not r.correspond("GBPNZD", "buy", "limit", 2.3811, "GBPNZD", 3, 2.38110)    # mauvais sens
    assert not r.correspond("EURUSD", "sell", "limit", 1.1100, "EURUSD", 3, 1.10071)   # ordre HORIIZON != plan A


def test_condition_sur_clotures():
    d1 = [(T(2026, 11, 16), 1.09971, 100, 120.0), (T(2026, 11, 17), 1.09995, 90, 120.0)]
    ok, txt, b = r.condition({"type": "d1_close_below", "level": 1.099}, d1, [])
    assert ok is False
    ok, txt, b = r.condition({"type": "d1_close_below", "level": 1.0998}, d1, [])
    assert ok and b[0] == T(2026, 11, 16)
    assert r.condition({"type": "none"}, [], [])[0] is True
    assert r.condition({"type": "no_position", "magic": 1}, [], [])[0] is None   # laissé à l'humain


def test_volume_faible_seulement_sur_la_derniere_cloture():
    b1 = (T(2026, 11, 16), 1.0, 80, 100.0)
    b2 = (T(2026, 11, 17), 1.0, 150, 100.0)
    assert r.volume_faible(b1, b1)          # arme ce soir avec volume faible -> attendre
    assert not r.volume_faible(b1, b2)      # une clôture de plus est passée -> OK
    assert not r.volume_faible(b2, b2)      # volume normal


def test_annonce_dans_l_heure():
    now = dt.datetime(2026, 11, 18, 18, 30, tzinfo=dt.timezone.utc)
    ev = [{"title": "FOMC Minutes", "country": "USD", "impact": "High", "when_utc": "2026-11-18T19:00:00+00:00"},
          {"title": "Lagarde", "country": "EUR", "impact": "Medium", "when_utc": "2026-11-18T18:45:00+00:00"}]
    assert r.annonce_proche({"EUR", "USD"}, now, ev)
    assert r.annonce_proche({"EUR", "GBP"}, now, ev) is None           # Medium ignoré, USD absent
    assert r.annonce_proche({"USD"}, now - dt.timedelta(hours=2), ev) is None


# ---------------------------------------------------------------- phase 2 (19/11/2026)
def test_exclusifs_lus_dans_le_texte():
    p = {"id": "B", "lot_texte": "SELL STOP 0,29 lot = 0,25 %; jamais en même temps que A"}
    assert r.exclusifs(p) == {"A"}
    assert r.exclusifs({"id": "A", "condition_texte": "POSABLE. Jamais en même temps que B."}) == {"B"}
    assert r.exclusifs({"id": "A", "exclusif_avec": ["C"]}) == {"C"}
    assert r.exclusifs({"id": "A"}) == set()


def test_stop_minuscule_refuse():
    # structure-bot 13/11 : stop 1,5 pip avec ATR D1 ~ 70 pip -> refus
    assert r.juge_sl(0.00015, 0.0070)[0] == "refus"
    # GBPAUD A : 150 pip, ATR 127 -> 1,18 ATR -> à vérifier
    assert r.juge_sl(0.0150, 0.0127)[0] == "court"
    assert r.juge_sl(0.0085, 0.0070)[0] == "ok"
    assert r.juge_sl(0.01, None)[0] == "ok"


def test_reposer_cas_gbpnzd():
    # ordre 0,39 lot, SL 2,3650 alors que le plan veut 0,28 lot -> reposer
    e, rep = r.ecarts_ordre(0.39, 0.28, 0.01, 2.3650, 2.3650, 2.4150, 2.4150, 0.0002)
    assert rep and "risque trop gros" in e[0]
    # SL déplacé sur l'ordre -> reposer
    assert r.ecarts_ordre(0.28, 0.28, 0.01, 2.3700, 2.3650, 2.4150, 2.4150, 0.0002)[1]
    # lot un peu plus petit (GBPAUD 0,23 au lieu de 0,24) -> pas d'écart (tolérance d'un pas)
    assert r.ecarts_ordre(0.23, 0.24, 0.01, 1.911, 1.911, 1.9495, 1.9495, 0.0002) == ([], False)
    # lot nettement plus petit -> signalé, pas reposé
    e, rep = r.ecarts_ordre(0.10, 0.28, 0.01, 1.0, 1.0, 1.1, 1.1, 0.0002)
    assert e and not rep


def test_tp2_du_plan_accepte():
    # bilan du 11/12 : AUDCAD posé au TP2 0,9265 (plan TP1 0,9325 / TP2 0,9265) -> conforme
    assert r.ecarts_ordre(0.71, 0.71, 0.01, 0.9505, 0.9505, 0.9265, [0.9325, 0.9265], 0.0002) == ([], False)
    # CADJPY TP2 113,95
    assert r.ecarts_ordre(0.44, 0.44, 0.01, 111.75, 111.75, 113.95, [113.60, 113.95], 0.02) == ([], False)
    # TP hors de la liste -> toujours un écart à reposer
    e, rep = r.ecarts_ordre(0.44, 0.44, 0.01, 111.75, 111.75, 114.50, [113.60, 113.95], 0.02)
    assert rep and "113.6 ou 113.95" in e[0]
    # BTCUSD : SL 54 500 au lieu de 55 400 -> toujours signalé (vrai écart utile)
    assert r.ecarts_ordre(0.04, 0.04, 0.01, 54500, 55400, 41100, [42700, 41100], 2.0)[1]


def test_ordre_recent():
    import datetime as dt
    from types import SimpleNamespace as NS
    now = dt.datetime(2026, 12, 9, 12, 47)
    pose = int((now - dt.timedelta(minutes=10) - dt.datetime(1970, 1, 1)).total_seconds())
    vieux = int((now - dt.timedelta(minutes=90) - dt.datetime(1970, 1, 1)).total_seconds())
    assert r.ordre_recent(NS(time_setup=pose), now)          # EURCHF 09/12 : posé 10 min avant -> pas d'alerte
    assert not r.ordre_recent(NS(time_setup=vieux), now)     # NZDJPY / CADJPY : toujours signalés après 1 h
    assert not r.ordre_recent(NS(time_setup=0), now)


def test_garde_jour():
    assert r.garde_jour(0) == "ok"
    assert r.garde_jour(1199) == "ok"
    assert r.garde_jour(1200) == "bloque"
    assert r.garde_jour(3000) == "stop"
    assert r.garde_jour(None) == "bloque"


def test_envoi_verrouille(tmp_path):
    assert not r.envoi_autorise(tmp_path)[0]
    (tmp_path / "autorisation.json").write_text('{"envoi_reel": false}', encoding="utf-8")
    assert not r.envoi_autorise(tmp_path)[0]
    (tmp_path / "autorisation.json").write_text('{"envoi_reel": true, "valide_par": "utilisatrice"}', encoding="utf-8")
    assert r.envoi_autorise(tmp_path)[0]


# ---------------------------------------------------------------- corrections du 02/12/2026
def test_position_du_plan_declenche():
    # AUDJPY A du 27/11 : SELL LIMIT 106,50 déclenché -> position VENTE ouverte à 106,50
    assert r.position_du_plan("AUDJPY", "sell", 106.5, "AUDJPY", 1, 106.50)
    assert r.position_du_plan("AUDJPY", "sell", 106.5, "AUDJPY", 1, 106.49)           # petit glissement
    assert not r.position_du_plan("AUDJPY", "sell", 106.5, "AUDJPY", 0, 106.50)       # sens contraire
    assert not r.position_du_plan("AUDJPY", "sell", 106.5, "AUDJPY", 1, 108.00)       # autre niveau = autre pari
    assert not r.position_du_plan("AUDJPY", "sell", 106.5, "EURJPY", 1, 106.50)       # autre paire


def test_plan_declenche_pas_de_fausse_alerte_regle_2():
    from types import SimpleNamespace as NS
    class FauxMT5:
        TIMEFRAME_D1, TIMEFRAME_H4 = 16408, 16388
        def symbol_info(self, s): return NS(point=0.001, volume_step=0.01, volume_min=0.01, volume_max=50, digits=3)
        def symbol_info_tick(self, s): return NS(bid=106.528, ask=106.540)
    plan = {"pair": "AUDJPY", "valid_until": "2099-01-01", "created": "2026-11-23 01:00", "created_server_date": "2026-11-23"}
    p = {"id": "A", "side": "sell", "type": "limit", "entry": 106.5, "sl": 107.85, "tp": [104.85], "statut": "en_attente", "condition": {"type": "none"}}
    pos = NS(ticket=596000001, symbol="AUDJPY", type=1, price_open=106.50)
    ctx = {"symboles": {}, "ordres": [], "ordres_rattaches": set(), "positions": [pos], "srv_now": dt.datetime(2026, 11, 27, 11, 32)}
    d = r.decider(FauxMT5(), None, plan, p, ctx)
    assert d["action"] == "RIEN" and "déjà déclenché" in d["raison"] and d["ticket"] == 596000001


def test_deconnecte_une_seule_ligne(tmp_path, monkeypatch):
    """MT5 lancé mais pas connecté au compte (24/11 : 21 lignes « symbole introuvable ») -> UNE ligne, état d'avant conservé."""
    import sys, types, json
    from types import SimpleNamespace as NS
    faux = types.ModuleType("MetaTrader5")
    faux.initialize = lambda **k: True
    faux.account_info = lambda: None
    faux.terminal_info = lambda: NS(connected=False)
    faux.symbol_info_tick = lambda s: None
    faux.shutdown = lambda: None
    monkeypatch.setitem(sys.modules, "MetaTrader5", faux)
    monkeypatch.setattr(r, "OUT", tmp_path)
    (tmp_path / "etat.json").write_text(json.dumps({"AUDCAD|A|1": "RIEN|ordre déjà posé"}), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["robot_executant.py"])
    r.main()
    etat = json.loads((tmp_path / "etat.json").read_text(encoding="utf-8"))
    assert etat["AUDCAD|A|1"] == "RIEN|ordre déjà posé"                     # l'état d'avant est gardé
    lignes = [json.loads(l) for f in tmp_path.glob("decisions_*.jsonl") for l in open(f, encoding="utf-8")]
    assert len(lignes) == 1 and lignes[0]["paire"] == "MT5" and "non connecté" in lignes[0]["raison"]
    r.main()                                                                # 2e passage déconnecté : plus rien d'écrit
    assert sum(1 for f in tmp_path.glob("decisions_*.jsonl") for _ in open(f, encoding="utf-8")) == 1


# ---------------------------------------------------------------- audit du 02/12/2026 (défauts A, B, C)
def _faux_mt5(profit=-100.0, check_retcode=0):
    from types import SimpleNamespace as NS

    class F:
        TIMEFRAME_D1, TIMEFRAME_H4 = 16408, 16388
        ORDER_TYPE_BUY, ORDER_TYPE_SELL = 0, 1
        ORDER_TYPE_BUY_LIMIT, ORDER_TYPE_SELL_LIMIT, ORDER_TYPE_BUY_STOP, ORDER_TYPE_SELL_STOP = 2, 3, 4, 5
        TRADE_ACTION_REMOVE, TRADE_ACTION_PENDING, ORDER_TIME_GTC, TRADE_RETCODE_DONE = 8, 5, 0, 10009

        def __init__(self):
            self.envois = []

        def symbol_info(self, s): return NS(point=0.00001, volume_step=0.01, volume_min=0.01, volume_max=50, digits=5)
        def symbol_info_tick(self, s): return NS(bid=1.0900, ask=1.0901)
        def copy_rates_from_pos(self, *a): return None
        def order_calc_profit(self, *a): return profit
        def order_check(self, rq): return NS(retcode=check_retcode, comment="faux", margin=1.0)
        def order_send(self, rq): self.envois.append(rq); return NS(retcode=10009, comment="done")
        def last_error(self): return (0, "")
    return F()


def _plan_vente():
    plan = {"pair": "EURUSD", "valid_until": "2099-01-01", "created": "2026-11-23 01:00", "created_server_date": "2026-11-23"}
    p = {"id": "A", "side": "sell", "type": "limit", "entry": 1.1000, "sl": 1.1100, "tp": [1.0800], "statut": "en_attente",
         "condition": {"type": "none"}}
    return plan, p


def test_ordre_pose_et_lot_incalculable_ne_repose_pas_a_zero():
    from types import SimpleNamespace as NS
    plan, p = _plan_vente()
    ordre = NS(ticket=1, symbol="EURUSD", type=3, price_open=1.1000, volume_current=0.29, sl=1.11, tp=1.08)
    ctx = {"symboles": {}, "ordres": [ordre], "ordres_rattaches": set(), "positions": [], "equite": 100000,
           "srv_now": dt.datetime(2026, 12, 2, 12, 0), "garde": "ok", "garde_txt": "", "occupes": {}, "cal_dispo": True,
           "evenements": [], "table": {}, "total": 0}
    d = r.decider(_faux_mt5(profit=None), None, plan, p, ctx)        # calcul de profit indisponible -> lot 0
    assert d["action"] == "SIGNALER" and "incalculable" in d["raison"]


def test_vendredi_soir_une_seule_raison_meme_si_garde_inconnu():
    plan, p = _plan_vente()
    ctx = {"symboles": {}, "ordres": [], "ordres_rattaches": set(), "positions": [], "equite": 100000,
           "srv_now": dt.datetime(2026, 11, 27, 21, 0), "garde": "bloque", "garde_txt": "référence du jour inconnue",
           "occupes": {}, "cal_dispo": True, "evenements": [], "table": {}, "total": 0}
    d = r.decider(_faux_mt5(), None, plan, p, ctx)
    assert d["action"] == "ATTENDRE" and "vendredi" in d["raison"]
    ctx["garde"] = "ok"
    assert "vendredi" in r.decider(_faux_mt5(), None, plan, p, ctx)["raison"]     # même raison : plus d'alternance


def test_reposer_reel_garde_l_ancien_ordre_si_la_nouvelle_pose_est_refusee():
    import logging
    m = _faux_mt5(check_retcode=10013)                                   # requête invalide
    d = {"action": "REPOSER", "paire": "EURUSD", "plan": "A", "type": "SELL LIMIT", "entree": 1.1, "sl": 1.11, "tp": 1.08,
         "lot": 0.3, "ticket_a_retirer": 99, "symbole": "EURUSD"}
    txt = r.executer(m, d, True, logging.getLogger("t"))
    assert "GARDÉ" in txt and m.envois == []                            # rien envoyé : l'ancien ordre n'est pas retiré


# ---------------------------------------------------------------- 29/12/2026 : un pari coupé en 2 ordres = 1 pari
def _o(ticket, vol, tp, sl=0.5579, prix=0.5625, magic=20260900, typ=2, sym="AUDCHF"):
    from types import SimpleNamespace as NS
    return NS(ticket=ticket, symbol=sym, type=typ, volume_current=vol, price_open=prix, sl=sl, tp=tp, magic=magic, time_setup=0)


def _l(sym, achat, prix, risque=122.0, qui="Magic Panel", statut="ordre en attente"):
    return dict(sym=sym, achat=achat, prix=prix, risque=risque, qui=qui, statut=statut)


def test_controle_pari_coupe_compte_une_fois():
    import controle_devises as cd
    deux = [_l("AUDCHF", True, 0.5625), _l("AUDCHF", True, 0.5625)]
    t = cd.tableau([_l("CADCHF", True, 0.601, 245.0)] + deux)
    assert t["CHF"]["vente"] == 2 and t["CHF"]["r_vente"] == 489.0 and t["AUD"]["achat"] == 1
    assert cd.etat("CHF", t["CHF"]).startswith("OK")
    # un vrai 3e pari reste refusé, et le risque des moitiés compte toujours pour les plafonds
    assert cd.verdict_nouveau("EURCHF", True, 100, t, 1000).startswith("INTERDIT règle 2")
    t3 = cd.tableau([_l("AUDCHF", True, 0.5625, 400.0), _l("AUDCHF", True, 0.5625, 400.0)])
    assert cd.etat("CHF", t3["CHF"]).startswith("TROP règle 3")
    # une moitié déclenchée avec un léger glissement, l'autre encore en attente : toujours 1 pari
    assert len(cd.paris([_l("AUDCHF", True, 0.56251, statut="position"), deux[0]])) == 1


def test_controle_paris_differents_restent_separes():
    import controle_devises as cd
    a = _l("AUDCHF", True, 0.5625)
    assert len(cd.paris([a, _l("AUDCHF", True, 0.5600)])) == 2                     # autre niveau
    assert len(cd.paris([a, _l("AUDCHF", False, 0.5625)])) == 2                    # sens contraire
    assert len(cd.paris([a, _l("AUDCHF", True, 0.5625, qui="robot HORIIZON")])) == 2   # autre auteur
    assert cd.etat("AUD", cd.tableau([a, _l("AUDCHF", False, 0.5625)])["AUD"]).startswith("CONFLIT règle 1")


def test_robot_lots_additionnes():
    tps = [0.5660, 0.5690]
    deux = [_o(1, 0.23, 0.5690), _o(2, 0.23, 0.5660)]
    assert r.parts_du_pari(deux) == deux
    assert r.ecarts_pari(deux, 0.46, 0.01, 0.5579, tps, 0.0002) == ([], False)
    # posé deux fois au lot entier -> risque doublé, toujours signalé
    e, rep = r.ecarts_pari([_o(1, 0.46, 0.5690), _o(2, 0.46, 0.5660)], 0.46, 0.01, 0.5579, tps, 0.0002)
    assert rep and "0.92" in e[0]
    # SL ou TP faux sur la 2e moitié seulement -> signalé avec son numéro
    e, rep = r.ecarts_pari([deux[0], _o(2, 0.23, 0.5660, sl=0.5550)], 0.46, 0.01, 0.5579, tps, 0.0002)
    assert rep and "#2 SL" in e[0]
    assert r.ecarts_pari([deux[0], _o(2, 0.23, 0.5800)], 0.46, 0.01, 0.5579, tps, 0.0002)[1]
    # autre auteur ou autre prix -> pas le même pari
    assert len(r.parts_du_pari([deux[0], _o(3, 0.23, 0.5660, magic=0)])) == 1
    assert len(r.parts_du_pari([deux[0], _o(3, 0.23, 0.5660, prix=0.5600)])) == 1


def test_robot_decision_complete_pari_coupe():
    from types import SimpleNamespace as NS
    class FauxMT5:
        TIMEFRAME_D1, TIMEFRAME_H4, ORDER_TYPE_BUY, ORDER_TYPE_SELL = 16408, 16388, 0, 1
        def symbol_info(self, s): return NS(point=0.00001, volume_step=0.01, volume_min=0.01, volume_max=50, digits=5)
        def symbol_info_tick(self, s): return NS(bid=0.5639, ask=0.5640)
        def order_calc_profit(self, t, s, v, a, b): return (b - a) * v * 115600
        def copy_rates_from_pos(self, *a): return []
        def copy_rates_range(self, *a): return []
    p = {"id": "A", "side": "buy", "type": "limit", "entry": 0.5625, "sl": 0.5579, "tp": [0.5660, 0.5690], "risque_pct": 0.25,
         "statut": "en_attente", "condition": {"type": "none"}}
    def passe(ordres, fin="2099-01-01"):
        ctx = {"symboles": {}, "ordres": ordres, "ordres_rattaches": set(), "positions": [], "equite": 99000.0,
               "srv_now": dt.datetime(2026, 12, 29, 15, 0), "garde": "ok"}
        plan = {"pair": "AUDCHF", "valid_until": fin, "created": "2026-12-29 12:15", "created_server_date": "2026-12-29"}
        return r.decider(FauxMT5(), None, plan, p, ctx), ctx
    d, ctx = passe([_o(1, 0.23, 0.5690), _o(2, 0.23, 0.5660)])
    assert d["action"] == "RIEN" and "1 pari en 2 ordres" in d["raison"] and ctx["ordres_rattaches"] == {1, 2}
    d, _ = passe([_o(1, 0.46, 0.5690), _o(2, 0.46, 0.5660)])
    assert d["action"] == "SIGNALER" and "risque trop gros" in d["raison"]        # jamais REPOSER sur un pari coupé
    d, _ = passe([_o(1, 0.23, 0.5690), _o(2, 0.23, 0.5660)], fin="2026-12-28")
    assert d["action"] == "RETIRER" and "#1 et #2" in d["raison"]
    d, _ = passe([_o(1, 0.92, 0.5690)])
    assert d["action"] == "REPOSER"                                              # un seul ordre : comportement inchangé
