import json,MetaTrader5 as mt5,numpy as np,datetime as dt,os
det=json.load(open('detail_nos_plans.json'))
mt5.initialize(path=r"C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe")
import glob
J=os.path.abspath('../..')
idx={}
for f in glob.glob(os.path.join(J,'*','suivi','plan*.json')):
    d=json.load(open(f,encoding='utf-8'))
    for p in d.get('plans',[]):
        if p.get('type')=='limit': idx[(d['pair'],p['side'],p['entry'])]=(p['sl'],p['tp'][0] if isinstance(p['tp'],list) else p['tp'])
A=[];B=[];C=[]
for row in det:
    pair,side,day,E,P0=row[:5]
    sl,tp=idx[(pair,side,E)]
    t=dt.datetime(2026,int(day[3:]),int(day[:2]),tzinfo=dt.timezone.utc)
    r=mt5.copy_rates_from(pair,mt5.TIMEFRAME_D1,t,16)
    tr=np.maximum(r['high'][1:],r['close'][:-1])-np.minimum(r['low'][1:],r['close'][:-1]); atr=tr[-14:].mean()
    A.append(abs(P0-E)/atr);B.append(abs(E-sl)/atr);C.append(abs(tp-E)/atr)
for n,x in [('entrée sous/sur le prix',A),('stop depuis entrée',B),('objectif depuis entrée',C)]:
    print(n,'médiane %.2f ATR, moyenne %.2f'%(np.median(x),np.mean(x)))
