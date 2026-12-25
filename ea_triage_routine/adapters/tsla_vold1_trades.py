#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: Tesla BK_TSLA_VOL_D1ATR (R108, report tester 1 minuto, TSLAS83_T).
Uso: tsla_vold1_trades.py <cartella_R108_estratta> <cartella_csv_dukascopy> <N|SI> <out.csv>
N = versione come consegnata (job V?N), SI = chiusura giornaliera (S in ora legale USA, I altrimenti, per data d'ingresso).
Unita' R = perdita media dei trade in perdita; cost_R = -(commissione+swap)/unita'. tag = regime ER20 D1 (terzile, CAUSALE: calcolato con le chiusure D1 PRIMA del giorno d'ingresso);
i terzili sono presi su tutti i giorni 2017-26 (solo distribuzione, dichiarato). Prezzi D1 corretti per gli split come duka_tsla_build.py."""
import sys,glob,re,csv,datetime as D
import numpy as np, pandas as pd
R108,DUKA,MODE,OUT=sys.argv[1:5]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>(\d+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta((6-d.weekday())%7); return d+D.timedelta(7*(n-1))
def us_dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def deals(f):
    t=open(f,'rb').read().decode('utf-16','ignore'); op=[]; out=[]
    for m in row.finditer(t):
        ts,did,sy,ty,io,vol,od,cm,sw,pr,bal,cmt=m.groups(); ts=pd.Timestamp(ts.replace('.','-',2))
        if io=='in': op.append((ts,ty,num(cm)))
        else:
            a=op.pop(0) if op else (ts,'?',0.0)
            out.append((a[0],ts,'TSLA','long' if a[1]=='buy' else 'short',num(pr),-(a[2]+num(cm)+num(sw))))
    return out
def rep(job):
    g=glob.glob(f'{R108}/UBSR108_{job}_*/**/report/*.htm',recursive=True); return deals(g[0])
rows=[]
for w in 'PAB':
    if MODE=='N': rows+=rep('V'+w+'N')
    else:
        rows+=[r for r in rep('V'+w+'S') if us_dst(r[0].date())]+[r for r in rep('V'+w+'I') if not us_dst(r[0].date())]
df=pd.DataFrame(rows,columns=['ts_open','ts_close','symbol','side','profit','cost']).sort_values('ts_open').reset_index(drop=True)
# D1 da M1 (UTC), split-adjusted
F=[]
for f in sorted(glob.glob(DUKA+'/*.csv')):
    x=pd.read_csv(f); x['t']=pd.to_datetime(x.timestamp,unit='ms'); F.append(x[['t','close']])
m=pd.concat(F).sort_values('t'); m['d']=m.t.dt.date
fac=m.d.map(lambda d: 15.0 if d<D.date(2020,8,31) else (3.0 if d<D.date(2022,8,25) else 1.0))
m['c']=m.close/fac
d1=m.groupby('d').c.last(); d1.index=pd.to_datetime(d1.index)
dif=d1.diff().abs(); er=(d1-d1.shift(20)).abs()/dif.rolling(20).sum(); er=er.shift(1)   # causale: fino alla chiusura del giorno prima
q=er.dropna().quantile([1/3,2/3]).values
def tag(ts):
    day=pd.Timestamp(ts.date()); v=er.reindex([day]).iloc[0] if day in er.index else er[:day].iloc[-1]
    return 'ER_basso' if v<q[0] else ('ER_medio' if v<q[1] else 'ER_alto')
df['tag']=df.ts_open.map(tag)
unit=-df.profit[df.profit<0].mean(); df['R_gross']=df.profit/unit; df['cost_R']=df.cost/unit
df[['ts_open','ts_close','symbol','side','R_gross','cost_R','tag']].to_csv(OUT,index=False)
w=df.profit[df.profit>0].sum(); l=-df.profit[df.profit<0].sum()
print(MODE,'trade',len(df),'| unita R %.2f USD | PF lordo %.2f | costo medio %.3fR | terzili ER20 %.3f/%.3f'%(unit,w/l,df.cost_R.mean(),*q))
print(df.groupby('tag').apply(lambda g: pd.Series(dict(n=len(g),PF=g.R_gross[g.R_gross>0].sum()/max(1e-9,-g.R_gross[g.R_gross<0].sum())))).round(2))
print(df.assign(a=df.ts_close.dt.year).groupby(['a','tag']).size().unstack(fill_value=0))
