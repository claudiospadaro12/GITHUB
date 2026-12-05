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
NM={'K035':'GoldenCla','K033':'GoldenMax','K064':'GoldenTommy','K030':'GoldenLory','K015':'GoldenNiky','K014':'GoldenEmily'}
out={}
for ds,base,jobs in (('weekend','/tmp/claude-0/r24','/home/user/GITHUB/report/UBS_NOTTE/JOBS_R24.csv'),('safe','/tmp/claude-0/r25','/home/user/GITHUB/report/UBS_NOTTE/JOBS_R25.csv')):
    J=pd.read_csv(jobs,sep=';')
    for _,r in J.iterrows():
        f=r.file
        if r.job[-1]!=WIN: continue
        if ds=='weekend' and not any(q in f for q in ('PROP','MEDIO','ALTO')): continue
        if ds=='safe' and '_F.set' not in f: continue
        key=None
        k=re.search(r'K0\d\d',f)
        if k: key=NM.get(k.group(0))
        for v in NM.values():
            if v in f: key=v
        if key is None: continue
        h=glob.glob(f'{base}/**/*UBSR2{4 if ds=="weekend" else 5}_{r.job}_*.htm',recursive=True)
        t=V.trades(h[0])
        lc=((t.lordo/((t.px_out-t.px_in)*np.where(t.lato=='long',1,-1)*t.vol)).where(lambda x:np.isfinite(x))).median(); cs=lc if lc==lc and lc>0 else 100.0
        fmin=np.zeros(len(idx)); fcl=np.zeros(len(idx)); real=np.zeros(len(idx)); openm=np.zeros(len(idx),bool)
        for x in t.itertuples():
            sg=1 if x.lato=='long' else -1; fa=x.apre+pd.Timedelta(hours=off(x.apre)); fc=x.chiude+pd.Timedelta(hours=off(x.chiude))
            e=idx.searchsorted(fa.floor('min')); j=idx.searchsorted(fc.floor('min'))
            if e>=len(idx): continue
            j=min(j,len(idx)-1)
            if j>e:
                ex_=(L[e:j] if sg>0 else H[e:j]); fmin[e:j]+=(ex_-x.px_in)*sg*x.vol*cs; fcl[e:j]+=(C[e:j]-x.px_in)*sg*x.vol*cs; openm[e:j]=True
            fmin[j]+=min(float(x.netto),0.0)*0; real[j]+=float(x.netto)
        cr=pd.Series(real).groupby(inv).cumsum().values
        E=cr+fmin; D=pd.DataFrame({'E':E,'fc':fcl,'real':real,'op':openm,'g':inv})
        g=D.groupby('g'); emin=g.E.min().values; fend=g.fc.last().values; rl=g.real.sum().values; op=g.op.last().values
        dd={}
        for i,u in enumerate(udays):
            if abs(rl[i])>0 or abs(fend[i])>1e-9 or emin[i]<-1e-9: dd[np.datetime64(u,'D')]=(float(min(emin[i],0.0) if rl[i]==0 else emin[i]),float(fend[i]),float(rl[i]),bool(op[i]))
        prof=next((q for q in ('PROP','MEDIO','ALTO') if q in f),'MEDIO')
        out[(ds,key,prof)]=dd; print(ds,key,len(dd),'net %.0f'%sum(v[2] for v in dd.values()),'peggior emin %.0f'%min(v[0] for v in dd.values()),flush=True)
# profili PROP/ALTO per 'safe': MEDIO_F scalato col rapporto dei netti R24 (linearita dei lotti verificata in R24)
for key in list(NM.values()):
    base=sum(v[2] for v in out[('weekend',key,'MEDIO')].values())
    for prof in ('PROP','ALTO'):
        fct=sum(v[2] for v in out[('weekend',key,prof)].values())/base
        out[('safe',key,prof)]={d:(v[0]*fct,v[1]*fct,v[2]*fct,v[3]) for d,v in out[('safe',key,'MEDIO')].items()}
        print('scala safe',key,prof,round(fct,3))
pickle.dump(out,open('/tmp/claude-0/gold6_series3%s.pkl'%('' if WIN=='B' else '_'+WIN),'wb'))
