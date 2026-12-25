#!/usr/bin/env python3
"""Triage laterale Tesla VOL_D1ATR: python3 -I tsla_vold1_laterale.py <trades_N.csv> <cartella_csv_dukascopy> [out.txt]
Criteri e previsioni: report/TSLA_VOLD1_TRIAGE_LATERALE_CRITERI_2026-12-25.md"""
import sys,glob,datetime as D
import numpy as np,pandas as pd
T,DUKA=sys.argv[1:3]
d=pd.read_csv(T,parse_dates=['ts_open','ts_close']); d['y']=d.ts_close.dt.year
F=[]
for f in sorted(glob.glob(DUKA+'/*.csv')):
    x=pd.read_csv(f); x['t']=pd.to_datetime(x.timestamp,unit='ms'); F.append(x[['t','close']])
m=pd.concat(F).sort_values('t'); m['dd']=m.t.dt.date
fac=m.dd.map(lambda z: 15.0 if z<D.date(2020,8,31) else (3.0 if z<D.date(2022,8,25) else 1.0)); m['c']=m.close/fac
c=m.groupby('dd').c.last(); c.index=pd.to_datetime(c.index)
er=((c-c.shift(20)).abs()/c.diff().abs().rolling(20).sum()).shift(1)
sma=c.rolling(50).mean(); dev=((c/sma-1).abs()).shift(1)
rng=((c.rolling(20).max()-c.rolling(20).min())/c).shift(1)
q_er=er.dropna().quantile(1/3); md_dev=dev.dropna().median(); md_rng=rng.dropna().median()
def at(s,ts):
    day=pd.Timestamp(ts.date()); return s.reindex([day]).iloc[0] if day in s.index else s[:day].iloc[-1]
d['er']=d.ts_open.map(lambda t: at(er,t)); d['dev']=d.ts_open.map(lambda t: at(dev,t)); d['rng']=d.ts_open.map(lambda t: at(rng,t))
d['R']=d.R_gross-d.cost_R
def pf(x):
    g=x[x>0].sum(); l=-x[x<0].sum(); return g/l if l>0 else float('inf')
cut=pd.Timestamp('2022-07-21'); IS=d[d.ts_open<cut]; OOS=d[d.ts_open>=cut]
print('baseline PF tutte %.2f (n %d) IS %.2f (n %d) OOS %.2f (n %d)'%(pf(d.R),len(d),pf(IS.R),len(IS),pf(OOS.R),len(OOS)))
y18=d[d.y==2018]; print('2018: n %d PF %.2f netto %.1f R'%(len(y18),pf(y18.R),y18.R.sum()))
# D1 bootstrap
rest=d[d.y!=2018].R.values; rng_=np.random.default_rng(20261225); n=len(y18)
b=np.array([pf(pd.Series(rng_.choice(rest,n))) for _ in range(20000)])
print('D1 bootstrap: P(PF<=%.2f) = %.1f%%  | PF mediano %.2f, 5-95%% %.2f-%.2f'%(pf(y18.R),100*(b<=pf(y18.R)).mean(),np.median(b),np.percentile(b,5),np.percentile(b,95)))
# anche tutti gli anni del 2017-19 vs resto
print('PF per anno:',{int(y):round(pf(g.R),2) for y,g in d.groupby('y')})
# D3
print('\nD3 2018 per lato:'); print(y18.assign(win=y18.R>0).groupby('side').agg(n=('R','size'),PF=('R',pf),netto=('R','sum'),win=('win','mean')).round(2).to_string())
y18=y18.assign(h=y18.ts_open.dt.hour); print('2018 per ora d\'ingresso (server):',{int(h):(len(g),round(g.R.sum(),1)) for h,g in y18.groupby('h')})
y18=y18.assign(t=pd.cut(y18.er,[-1,q_er,0.304,2],labels=['basso','medio','alto'])); print('2018 per terzile ER20:',{str(k):(len(g),round(pf(g.R),2),round(g.R.sum(),1)) for k,g in y18.groupby('t',observed=True)})
perd=y18[y18.R<0]; print('2018 perdenti %d: short %d long %d'%(len(perd),(perd.side=='short').sum(),(perd.side=='long').sum()))
# D2 leve
L={'L1 salta ER20<=terzile basso (%.3f)'%q_er:(d.er>q_er),'L2 salta |close/SMA50-1|<mediana (%.3f)'%md_dev:(d.dev>=md_dev),'L3 salta compressione 20g<mediana (%.3f)'%md_rng:(d.rng>=md_rng)}
print('\nD2 leve (tengo se True)')
res=[]
for k,mask in L.items():
    mask=mask.fillna(True); a=d[mask]; i=a[a.ts_open<cut]; o=a[a.ts_open>=cut]; yy=a[a.y==2018]
    res.append((k,pf(i.R),len(i),pf(o.R),len(o),len(yy),pf(yy.R) if len(yy) else float('nan'),1-len(a)/len(d)))
    print(' %-48s IS PF %.2f (n %3d) | OOS PF %.2f (n %3d) | 2018 n %2d PF %.2f | tolte %.0f%%'%(k,pf(i.R),len(i),pf(o.R),len(o),len(yy),pf(yy.R) if len(yy) else float('nan'),100*(1-len(a)/len(d))))
ok=[r for r in res if r[2]>=60]; best=max(ok,key=lambda r:r[1]); print('scelta sull\'IS:',best[0])
base_oos=pf(OOS.R); r=best
print('  -> OOS PF %.2f contro baseline %.2f (delta %+.2f), n OOS %d (>=100: %s), PF OOS>=1.05: %s, delta>=0.05: %s, 2018 n %d PF %.2f, tolte %.0f%%'%(r[3],base_oos,r[3]-base_oos,r[4],r[4]>=100,r[3]>=1.05,r[3]-base_oos>=0.05,r[5],r[6],100*r[7]))
risolto=r[4]>=100 and r[3]>=1.05 and r[3]-base_oos>=0.05 and r[5]>=15 and r[6]>=1.10 and r[7]<=0.30
print('LATERALE RISOLTO (leva scelta):',risolto)
print('qualsiasi leva "risolto" (informativo, non scelta):',[r[0][:2] for r in res if r[4]>=100 and r[3]>=1.05 and r[3]-base_oos>=0.05 and r[5]>=15 and r[6]>=1.10 and r[7]<=0.30])
