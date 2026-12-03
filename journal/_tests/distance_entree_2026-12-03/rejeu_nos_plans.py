"""Rejeu de nos plans LIMIT (03/11 -> 01/12/2026) avec des entrées plus proches du prix.
f = part du chemin entre le prix à la création (P0) et notre entrée E : 0 = au marché, 1 = notre entrée.
Stop et objectif (TP1) inchangés. Résultat en R (R = distance entrée-stop de CHAQUE variante, risque en $ constant).
Conservateur : si stop et objectif dans la même bougie M15 -> stop ; objectif pas compté dans la bougie d'entrée.
Lecture seule MT5."""
import json,glob,os,datetime as dt,collections
import MetaTrader5 as mt5, numpy as np
J=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
mt5.initialize(path=r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe")
UTC=dt.timezone.utc
def P(s): return dt.datetime.strptime(s[:16],'%Y-%m-%d %H:%M').replace(tzinfo=UTC)
vers={}
for f in glob.glob(os.path.join(J,'*','suivi','plan*.json')):
    d=json.load(open(f,encoding='utf-8'))
    if not d.get('created'): continue
    for p in d.get('plans',[]):
        if p.get('type')!='limit' or p.get('entry') is None: continue
        tp=p['tp'][0] if isinstance(p['tp'],list) else p['tp']
        k=(d['pair'],p['side'],p['entry'],p['sl'])
        c=P(d['created']); vu=d.get('valid_until') or d['created'][:10]
        if k not in vers or c<vers[k]['c']: vers[k]=dict(pair=d['pair'],side=p['side'],E=p['entry'],SL=p['sl'],TP=tp,c=c,vu=vu)
# fin de vie = création de la version suivante (même paire, même sens) ou valid_until 21h30 serveur
by=collections.defaultdict(list)
for v in vers.values(): by[(v['pair'],v['side'])].append(v)
plans=[]
for k,L in by.items():
    L.sort(key=lambda v:v['c'])
    for i,v in enumerate(L):
        end=dt.datetime.strptime(v['vu'],'%Y-%m-%d').replace(hour=21,minute=30,tzinfo=UTC)
        if i+1<len(L): end=min(end,L[i+1]['c'])
        now=dt.datetime(2026,12,3,10,0,tzinfo=UTC)
        v['end']=min(end,now)
        if v['end']>v['c']: plans.append(v)
F=[0,0.25,0.5,0.75,1.0]
res={f:[] for f in F}; det=[]
for v in plans:
    r=mt5.copy_rates_range(v['pair'],mt5.TIMEFRAME_M15,v['c'],v['end'])
    if r is None or len(r)<2: continue
    sp=float(np.median(r['spread']))*mt5.symbol_info(v['pair']).point
    buy=v['side']=='buy'; P0=r['open'][0]
    if (buy and not (v['SL']<v['E']<=P0)) or ((not buy) and not (P0<=v['E']<v['SL'])):
        continue  # plan qui n'était pas un vrai "repli" au moment de la création
    line=[v['pair'],v['side'],v['c'].strftime('%d/%m'),v['E'],round(float(P0),5)]
    for f in F:
        e=P0+f*(v['E']-P0); risk=abs(e-v['SL'])
        if risk<=0 or (buy and v['TP']<=e) or ((not buy) and v['TP']>=e): res[f].append((0,0)); line.append('-'); continue
        filled=None; out=None
        for i in range(len(r)):
            lo,hi=r['low'][i],r['high'][i]
            if filled is None:
                if (buy and lo<=e) or ((not buy) and hi>=e) or (f==0 and i==0):
                    filled=i
                    if (buy and lo<=v['SL']) or ((not buy) and hi>=v['SL']): out=-1.0; break
                continue
            hitsl=(buy and lo<=v['SL']) or ((not buy) and hi>=v['SL'])
            hittp=(buy and hi>=v['TP']) or ((not buy) and lo<=v['TP'])
            if hitsl: out=-1.0; break
            if hittp: out=abs(v['TP']-e)/risk; break
        if filled is None: res[f].append((0,0)); line.append('pas servi'); continue
        if out is None: out=((r['close'][-1]-e) if buy else (e-r['close'][-1]))/risk
        out-=sp/risk
        res[f].append((1,out)); line.append(round(out,2))
    det.append(line)
print(f"{len(det)} plans rejoués (versions LIMIT 'repli' du {min(p['c'] for p in plans):%d/%m} au {max(p['c'] for p in plans):%d/%m})")
print("| Entrée | Servis | Gagnants | Résultat total (R) | Moyenne par plan (R) | Moyenne par ordre servi (R) |")
print("|---|---|---|---|---|---|")
for f in F:
    a=res[f]; n=len(a); s=sum(x[0] for x in a); g=sum(1 for x in a if x[0] and x[1]>0); tot=sum(x[1] for x in a)
    lab={0:'au marché (0 %)',1.0:'notre entrée (100 %)'}.get(f,f'{int(f*100)} % du chemin')
    print(f"| {lab} | {s}/{n} ({100*s/n:.0f} %) | {g} | {tot:+.1f} | {tot/n:+.2f} | {(tot/s if s else 0):+.2f} |")
json.dump(det,open(os.path.join(os.path.dirname(__file__),'detail_nos_plans.json'),'w'),default=str,indent=0)
mt5.shutdown()
