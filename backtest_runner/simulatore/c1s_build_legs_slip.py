import sys,numpy as np,pandas as pd
SP='/tmp/claude-0/s/543974571352/scratchpad'
sys.argv=['x',SP,'/dev/null']
src=open('/home/user/GITHUB/backtest_runner/simulatore/worstday_flotta_fase3.py').read().split('COMBI=[')[0]
sys.path.insert(0,'/tmp/claude-0/stubs')
SL_B={'US100':(1.275,0.797),'US30':(0.0,1.198),'oro':(1.95,0.32),'TSLA':(0.03,0.01),'JPY':(0.03,0.002)}
SL_C={'US100':(2.605,2.492),'US30':(1.184,1.7),'oro':(4.286,0.745),'TSLA':(0.06,0.02),'JPY':(0.06,0.004)}
import os; TAG=os.environ['TAG']; SLM=SL_B if TAG=='B' else SL_C
CLS={'Lory':'US100','Nas':'US100','DowCla':'US30','DowMax':'US30','Tommy':'US30','Emily':'oro','Stefy':'oro','YenZoe':'JPY','Jack':'TSLA','Artu':'TSLA'}
src=src.replace("real[j]+=float(x.netto)","si_,so_=SLM[CLS[CURNM]]; cs=k*(si_+so_)*x.vol*((100000.0/C[e]) if kind=='jpy' else 1.0)*scale\n        real[j]+=float(x.netto)*scale-cs\n        if j>e: fl[e:j]-=cs")
src=src.replace("return pd.Series((np.cumsum(real)+fl)*scale,index=idx),ok,n","return pd.Series((np.cumsum(real)+fl),index=idx),ok,n")
src=src.replace("fl[e]+=f((C[e]","fl[e]+=scale*f((C[e]").replace("fl[e+1:j]+=f(","fl[e+1:j]+=scale*f(")
src=src.replace("E[nm],ok,n=leg(","global CURNM; CURNM=nm; E[nm],ok,n=leg(")
exec(src)
Ps={}
u=None
for p in ('PROP','MEDIO','ALTO'):
    E,G0=build(p); Ps[p]=E
    print(p,{k:'%d/%d'%v for k,v in G0.items()},flush=True)
    for nm in E: u=E[nm].index if u is None else u.union(E[nm].index)
# FTMO clock = BCM + 1h (winter) / +2h (US DST)
off=np.array([2 if usdst(x.date()) else 1 for x in u]); ft=u+pd.to_timedelta(off,unit='h')
lo=pd.Timestamp('2024-09-26'); hi=pd.Timestamp('2026-11-01')
m=(ft>=lo)&(ft<hi); u=u[m]; ft=ft[m]
day=ft.normalize(); di=np.unique(day,return_inverse=True)
days=di[0]; inv=di[1]
out={'days':days.astype('datetime64[D]'),'inv':inv}
for p in Ps:
    for nm,s in Ps[p].items():
        out['%s|%s'%(nm,p)]=s.reindex(u,method=None).ffill().fillna(0).values.astype('float64')
np.savez('/tmp/claude-0/s/543974571352/scratchpad/c3/legs_'+TAG+'.npz',**out)
print('ok',len(u),len(days))
