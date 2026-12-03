"""Grand test : distance de l'entrée LIMIT (0 à 1,5 ATR du prix du lundi), 28 paires + or, H1, 2015 -> 27/11/2026.
Chaque semaine : P0 = ouverture du lundi ; ATR14 D1 de la veille ; ordre valable jusqu'au vendredi 21h00 serveur (sortie au prix si ni stop ni objectif).
Deux façons de placer stop/objectif :
  STRUCTURE (comme nos plans) : stop fixe à P0 -/+ 1,9 ATR, objectif fixe à P0 +/- 0,55 ATR (entrée plus proche = risque plus grand).
  RELATIF : stop à entrée -/+ 1,0 ATR, objectif entrée +/- 1,45 ATR (forme moyenne de nos plans de novembre).
Sens : TENDANCE (MM20 D1 > MM50 D1 -> achat, sinon vente) et LES DEUX SENS (achat ET vente chaque semaine).
Conservateur : stop et objectif dans la même bougie -> stop ; objectif pas compté dans la bougie d'entrée. Coût = spread médian. Swap ignoré.
Lecture seule MT5."""
import MetaTrader5 as mt5, numpy as np, datetime as dt, collections
mt5.initialize(path=r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe")
C=["EUR","GBP","AUD","NZD","USD","CAD","CHF","JPY"]
SYMS=[a+b for i,a in enumerate(C) for b in C[i+1:]]+["XAUUSD"]
KS=[0,0.25,0.5,0.75,1.0,1.25,1.5]
U=dt.timezone.utc; T0=dt.datetime(2015,1,1,tzinfo=U); T1=dt.datetime(2026,11,28,tzinfo=U)
R=collections.defaultdict(list)   # (design,dirmode,k,period) -> list of (filled, Rres)
nweeks=0
for s in SYMS:
    if mt5.symbol_info(s) is None: print('absent',s); continue
    h=mt5.copy_rates_from_pos(s,mt5.TIMEFRAME_H1,0,80000); d=mt5.copy_rates_from_pos(s,mt5.TIMEFRAME_D1,0,4000)
    if h is not None: h=h[(h['time']>=T0.timestamp())&(h['time']<T1.timestamp())]
    if d is not None: d=d[d['time']<T1.timestamp()]
    if h is None or d is None or len(h)<1000: print('pas de données',s); continue
    pt=mt5.symbol_info(s).point; sp=np.median(h['spread'])*pt
    dc=d['close']; tr=np.r_[np.nan,np.maximum(d['high'][1:],dc[:-1])-np.minimum(d['low'][1:],dc[:-1])]
    atr=np.convolve(np.nan_to_num(tr),np.ones(14)/14,'full')[:len(tr)]
    mm20=np.convolve(dc,np.ones(20)/20,'full')[:len(dc)]; mm50=np.convolve(dc,np.ones(50)/50,'full')[:len(dc)]
    days=d['time']//86400
    ht=h['time']; wk=(ht//86400+3)//7   # semaines lundi->dimanche (epoch = jeudi)
    starts=np.r_[0,np.nonzero(np.diff(wk))[0]+1]; ends=np.r_[starts[1:],len(h)]
    for a,b in zip(starts,ends):
        tt=ht[a:b]; dow=((tt//86400)+3)%7   # 0 = lundi
        keep=(dow<4)|((dow==4)&((tt%86400)<21*3600))
        if dow[0]!=0 or keep.sum()<60: continue
        lo=h['low'][a:b][keep]; hi=h['high'][a:b][keep]; cl=h['close'][a:b][keep]; P0=h['open'][a]
        j=np.searchsorted(days,tt[0]//86400)-1   # dernière D1 clôturée avant lundi
        if j<60: continue
        A=atr[j]; 
        if not A>0: continue
        per='2015-2020' if tt[0]<dt.datetime(2021,1,1,tzinfo=U).timestamp() else '2021-2026'
        nweeks+=1
        trend=1 if mm20[j]>mm50[j] else -1
        for sg in (1,-1):   # 1 achat, -1 vente
            modes=['deux_sens']+(['tendance'] if sg==trend else [])
            L=lo if sg==1 else -hi; H=hi if sg==1 else -lo; CL=cl*sg; p0=P0*sg  # repère "achat"
            for k in KS:
                e=p0-k*A
                fill=np.nonzero(L<=e)[0] if k>0 else np.array([0])
                for design in ('STRUCTURE','RELATIF'):
                    if design=='STRUCTURE': sl=p0-1.9*A; tp=p0+0.55*A
                    else: sl=e-1.0*A; tp=e+1.45*A
                    risk=e-sl
                    if not len(fill): out=(0,0.0)
                    else:
                        i=fill[0]
                        if L[i]<=sl: out=(1,-1-sp/risk)
                        else:
                            Ls=L[i+1:];Hs=H[i+1:]
                            isl=np.argmax(Ls<=sl) if (Ls<=sl).any() else 10**9
                            itp=np.argmax(Hs>=tp) if (Hs>=tp).any() else 10**9
                            if isl==10**9 and itp==10**9: r=(CL[-1]-e)/risk
                            elif isl<=itp: r=-1
                            else: r=(tp-e)/risk
                            out=(1,r-sp/risk)
                    for m in modes:
                        R[(design,m,k,per)].append(out); R[(design,m,k,'tout')].append(out)
    print(s,'ok',flush=True)
print('semaines x symboles :',nweeks)
def line(key):
    a=np.array(R[key]); n=len(a); f=a[:,0].sum(); r=a[:,1]
    win=((a[:,0]==1)&(r>0)).sum()
    se=r.std(ddof=1)/np.sqrt(n)
    return f"{100*f/n:.0f} %",f"{100*win/max(f,1):.0f} %",f"{r.mean():+.3f}",f"± {1.96*se:.3f}",f"{(r[a[:,0]==1].mean() if f else 0):+.3f}"
for design in ('STRUCTURE','RELATIF'):
  for m in ('tendance','deux_sens'):
    print(f"\n### {design} | {m}  (n = {len(R[(design,m,0,'tout')])} semaines-paires)")
    print("| Entrée (ATR du prix) | Servis | Gagnants parmi servis | R moyen par semaine | marge 95 % | R moyen par ordre servi | 2015-2020 | 2021-2026 |")
    print("|---|---|---|---|---|---|---|---|")
    for k in KS:
        a,b,c,dd,e=line((design,m,k,'tout'))
        p1=np.mean([x[1] for x in R[(design,m,k,'2015-2020')]]); p2=np.mean([x[1] for x in R[(design,m,k,'2021-2026')]])
        print(f"| {k} | {a} | {b} | {c} | {dd} | {e} | {p1:+.3f} | {p2:+.3f} |")
mt5.shutdown()
