#!/usr/bin/env python3
"""Serie GIORNALIERE per set (6 Golden, finestra B 2020-26) con equity intragiornaliera a livello di MINUTO (somma dei trade aperti insieme). weekend=R24 MEDIO V2, safe=R25 MEDIO_F. Salva /tmp/claude-0/gold6_series2.pkl: {(ds,set): {day: (emin_rel,fend,realized,open_end)}}"""
import sys,glob,re,pickle,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import os
import validator as V
WIN=os.environ.get('WIN','B')
from universal_scalper_all import load_m1
d=load_m1(['/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_202*.csv'] if WIN=='B' else ['/tmp/claude-0/dati_ftmo_D/ABTG_M1_XAUUSD_201[345].csv'],';'); idx=d.index; L=d.low.values; H=d.high.values; C=d.close.values
day_id=idx.normalize(); udays,inv=np.unique(day_id.values,return_inverse=True)
def off(ts): return int(pd.Timestamp(ts.normalize()+pd.Timedelta(hours=12)).tz_localize('Europe/Rome').utcoffset().total_seconds()//3600)

NMAP={'S3':'StefyGold','S6':'ClauOro'}
J=pd.read_csv('/home/user/GITHUB/report/UBS_NOTTE/JOBS_R37.csv',sep=';')
out={}
for _,r in J.iterrows():
    j=r.job
    if j[:2] not in NMAP or not j.endswith('B') or 'TEST_' in r.file or j.startswith(tuple()) : continue
    if r.tf=='' : pass
    prof=next((q for q in ('PROP','MEDIO','ALTO') if q in r.file),None)
    if prof is None or j[2] not in 'PMA': continue
    key=NMAP[j[:2]]
    h=glob.glob(f'/tmp/r37x/UBSR37_{j}_M*/**/report/*.htm',recursive=True)
    if not h: print('manca',j); continue
    t=V.trades(h[0])
    lc=((t.lordo/((t.px_out-t.px_in)*np.where(t.lato=='long',1,-1)*t.vol)).where(lambda x:np.isfinite(x))).median(); cs=lc if lc==lc and lc>0 else 100.0
    fmin=np.zeros(len(idx)); fcl=np.zeros(len(idx)); real=np.zeros(len(idx)); openm=np.zeros(len(idx),bool)
    for x in t.itertuples():
        sg=1 if x.lato=='long' else -1; fa=x.apre+pd.Timedelta(hours=off(x.apre)); fc=x.chiude+pd.Timedelta(hours=off(x.chiude))
        e=idx.searchsorted(fa.floor('min')); jj=idx.searchsorted(fc.floor('min'))
        if e>=len(idx): continue
        jj=min(jj,len(idx)-1)
        if jj>e:
            ex_=(L[e:jj] if sg>0 else H[e:jj]); fmin[e:jj]+=(ex_-x.px_in)*sg*x.vol*cs; fcl[e:jj]+=(C[e:jj]-x.px_in)*sg*x.vol*cs; openm[e:jj]=True
        real[jj]+=float(x.netto)
    cr=pd.Series(real).groupby(inv).cumsum().values
    E=cr+fmin; D=pd.DataFrame({'E':E,'fc':fcl,'real':real,'op':openm,'g':inv})
    g=D.groupby('g'); emin=g.E.min().values; fend=g.fc.last().values; rl=g.real.sum().values; op=g.op.last().values
    dd={}
    for i,u in enumerate(udays):
        if abs(rl[i])>0 or abs(fend[i])>1e-9 or emin[i]<-1e-9: dd[np.datetime64(u,'D')]=(float(min(emin[i],0.0) if rl[i]==0 else emin[i]),float(fend[i]),float(rl[i]),bool(op[i]))
    out[('safe',key,prof)]=dd; print(key,prof,len(t),'op; giorni',len(dd),'net %.0f'%sum(v[2] for v in dd.values()),'peggior emin %.0f'%min(v[0] for v in dd.values()),flush=True)
pickle.dump(out,open('/tmp/claude-0/r37_stefy_clauoro_series.pkl','wb'))
