"""Test des entrées en retracement de Fibonacci / zone premium-discount (03/12/2026). Règles FIGÉES avant de lancer.
Chaque lundi, sur chaque marché (28 paires + or, H1 2015 -> 27/11/2026) :
- Jambe = les N dernières bougies D1 clôturées (N = 10 ou 20) : haut H et bas B. Si le haut est venu APRÈS le bas -> jambe haussière -> on ACHÈTE un retracement ; sinon on VEND (symétrique).
- Niveau de retracement r (depuis l'extrême le plus récent) : entrée = H - r*(H-B) pour un achat.
  Fibonacci : 0,382 0,5 0,618 0,705 (OTE) 0,786 ; témoins non Fibo : 0,45 0,55 0,67.
  r < 0,5 = zone premium (cher pour un acheteur) ; r > 0,5 = zone discount (bon marché).
- Ordre LIMIT seulement si le prix du lundi est encore du bon côté (au-dessus de l'entrée pour un achat) ; valable jusqu'au vendredi 21h serveur.
- Stop : au-delà de l'autre extrême B, plus 0,1 ATR (règle « jamais collé »). Deux objectifs testés : retour au haut H, et 2 R fixe.
- Position gardée 10 jours ouvrés maximum, puis fermée au prix. Coût = spread médian ; swap ignoré.
- Conservateur : stop et objectif dans la même bougie H1 -> stop ; objectif pas compté dans la bougie d'entrée.
MT5 lecture seule."""
import MetaTrader5 as mt5, numpy as np, datetime as dt, collections
mt5.initialize(path=r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe")
C=["EUR","GBP","AUD","NZD","USD","CAD","CHF","JPY"]
SYMS=[a+b for i,a in enumerate(C) for b in C[i+1:]]+["XAUUSD"]
LV=[0.382,0.45,0.5,0.55,0.618,0.67,0.705,0.786]
FIB={0.382,0.5,0.618,0.705,0.786}
U=dt.timezone.utc; T0=dt.datetime(2015,1,1,tzinfo=U).timestamp(); T1=dt.datetime(2026,11,28,tzinfo=U).timestamp(); TMID=dt.datetime(2021,1,1,tzinfo=U).timestamp()
R=collections.defaultdict(list)
for s in SYMS:
    h=mt5.copy_rates_from_pos(s,mt5.TIMEFRAME_H1,0,80000); d=mt5.copy_rates_from_pos(s,mt5.TIMEFRAME_D1,0,4000)
    if h is None or d is None: print('pas de données',s); continue
    h=h[(h['time']>=T0)]; d=d[d['time']<T1]
    sp=np.median(h['spread'])*mt5.symbol_info(s).point
    dc=d['close']; tr=np.r_[np.nan,np.maximum(d['high'][1:],dc[:-1])-np.minimum(d['low'][1:],dc[:-1])]
    atr=np.convolve(np.nan_to_num(tr),np.ones(14)/14,'full')[:len(tr)]
    days=d['time']//86400
    ht=h['time']; wk=(ht//86400+3)//7
    starts=np.r_[0,np.nonzero(np.diff(wk))[0]+1]
    for a in starts:
        t0=ht[a]
        if t0>=T1 or ((t0//86400)+3)%7!=0: continue
        j=np.searchsorted(days,t0//86400)-1
        if j<30: continue
        A=atr[j]
        if not A>0: continue
        b_ord=np.searchsorted(ht,t0+4*86400+21*3600)   # vendredi 21h
        b_end=np.searchsorted(ht,t0+18*86400)           # marge pour 10 jours ouvrés après le remplissage
        if b_end-a<100: continue
        per='2015-2020' if t0<TMID else '2021-2026'
        P0=h['open'][a]
        for N in (10,20):
            hi=d['high'][j-N+1:j+1]; lo=d['low'][j-N+1:j+1]
            iH=hi.argmax(); iB=lo.argmin(); H=hi[iH]; B=lo[iB]
            if H-B<=0: continue
            sg=1 if iH>iB else -1
            # repère "achat" : on retourne les prix pour une vente
            if sg==1: top,bot=H,B; L=h['low'][a:b_end]; HH=h['high'][a:b_end]; CL=h['close'][a:b_end]; p0=P0
            else: top,bot=-B,-H; L=-h['high'][a:b_end]; HH=-h['low'][a:b_end]; CL=-h['close'][a:b_end]; p0=-P0
            tt=ht[a:b_end]; nord=b_ord-a
            sl=bot-0.1*A
            for r in LV:
                e=top-r*(top-bot)
                if not (p0>e): continue          # prix déjà sous le niveau : ordre impossible
                risk=e-sl
                f=np.nonzero(L[:nord]<=e)[0]
                for tpmode in ('haut','2R'):
                    tp=top if tpmode=='haut' else e+2*risk
                    key=(N,r,tpmode)
                    if not len(f): R[key+('tout',)].append((0,0.0)); R[key+(per,)].append((0,0.0)); continue
                    i=f[0]
                    if L[i]<=sl: out=-1-sp/risk
                    else:
                        lim=np.searchsorted(tt,tt[i]+14*86400)   # 10 jours ouvrés ≈ 14 jours calendaires
                        Ls=L[i+1:lim]; Hs=HH[i+1:lim]
                        isl=np.argmax(Ls<=sl) if (Ls<=sl).any() else 10**9
                        itp=np.argmax(Hs>=tp) if (Hs>=tp).any() else 10**9
                        if isl==10**9 and itp==10**9: rr=(CL[min(lim,len(CL))-1]-e)/risk
                        elif isl<=itp: rr=-1
                        else: rr=(tp-e)/risk
                        out=rr-sp/risk
                    R[key+('tout',)].append((1,out)); R[key+(per,)].append((1,out))
    print(s,'ok',flush=True)
for N in (10,20):
  for tpmode in ('haut','2R'):
    n0=len(R[(N,0.382,tpmode,'tout')])
    print(f"\n### Jambe de {N} jours D1 | objectif = {'retour au haut/bas de la jambe' if tpmode=='haut' else '2 R'}")
    print("| Niveau | Zone | Ordres posables | Servis | Gagnants parmi servis | R moyen par ordre posé | marge 95 % | R moyen par ordre servi | 2015-2020 | 2021-2026 |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for r in LV:
        a=np.array(R[(N,r,tpmode,'tout')]); n=len(a); f=a[:,0].sum(); x=a[:,1]
        w=((a[:,0]==1)&(x>0)).sum(); m=1.96*x.std(ddof=1)/np.sqrt(n)
        p1=np.mean([v[1] for v in R[(N,r,tpmode,'2015-2020')]]); p2=np.mean([v[1] for v in R[(N,r,tpmode,'2021-2026')]])
        zone='premium' if r<0.5 else ('milieu' if r==0.5 else 'discount')
        nom=(f"**{r*100:.1f} %**" if r in FIB else f"{r*100:.0f} % (témoin)")
        print(f"| {nom} | {zone} | {n} | {100*f/n:.0f} % | {100*w/max(f,1):.0f} % | {x.mean():+.3f} | ± {m:.3f} | {(x[a[:,0]==1].mean() if f else 0):+.3f} | {p1:+.3f} | {p2:+.3f} |")
mt5.shutdown()
