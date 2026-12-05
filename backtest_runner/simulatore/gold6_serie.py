#!/usr/bin/env python3
"""Serie giornaliere (con flottante dall'oro FTMO) dei 6 set Golden, da R24 (V2, weekend) e R25 (V3 _F, venerdi-safe). Salva /tmp/claude-0/gold6_series.pkl"""
import sys,glob,re,pickle,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import validator as V, fastsim as F
from universal_scalper_all import load_m1
d=load_m1(['/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_202*.csv'],';'); idx=d.index; L=d.low.values; H=d.high.values; C=d.close.values; O=d.open.values
def off(ts): return int(pd.Timestamp(ts.normalize()+pd.Timedelta(hours=12)).tz_localize('Europe/Rome').utcoffset().total_seconds()//3600)
NM={'K035':'GoldenCla','K033':'GoldenMax','K064':'GoldenTommy','K030':'GoldenLory','K015':'GoldenNiky','K014':'GoldenEmily'}
out={}
for ds,base,jobs in (('weekend','/tmp/claude-0/r24','/home/user/GITHUB/report/UBS_NOTTE/JOBS_R24.csv'),('safe','/tmp/claude-0/r25','/home/user/GITHUB/report/UBS_NOTTE/JOBS_R25.csv')):
    J=pd.read_csv(jobs,sep=';')
    for _,r in J.iterrows():
        f=r.file; 
        if ds=='weekend' and 'MEDIO' not in f: continue
        if ds=='safe' and not f.endswith('_F.set') and '_F' not in f: continue
        k=re.search(r'K0\d\d',f)
        key=NM.get(k.group(0)) if k else None
        if key is None:
            for v in NM.values():
                if v in f: key=v
        if key is None: continue
        h=glob.glob(f'{base}/**/*UBSR2{4 if ds=="weekend" else 5}_{r.job}_*.htm',recursive=True)
        if not h: print('manca',ds,r.job,f); continue
        t=V.trades(h[0]); win=r.job[-1]
        lc=((t.lordo/((t.px_out-t.px_in)*np.where(t.lato=='long',1,-1)*t.vol)).where(lambda x:np.isfinite(x))).median(); cs=lc if lc==lc and lc>0 else 100.0
        rows=[]
        for x in t.itertuples():
            sg=1 if x.lato=='long' else -1; fa=x.apre+pd.Timedelta(hours=off(x.apre)); fc=x.chiude+pd.Timedelta(hours=off(x.chiude))
            e=idx.searchsorted(fa.floor('min')); j=min(idx.searchsorted(fc.floor('min')),len(idx)-1)
            if e>=len(idx) or j<e:
                rows.append(dict(open=fa,close=fc,days=np.array([np.datetime64(fc.normalize(),'ns')]),fmin=np.array([min(float(x.netto),0.0)]),fend=np.array([float(x.netto)]),net=float(x.netto))); continue
            seg=pd.DataFrame({'lo':L[e:j+1],'hi':H[e:j+1],'cl':C[e:j+1]},index=idx[e:j+1]); seg['dd']=seg.index.normalize(); g=seg.groupby('dd')
            adv=(g.lo.min().values-x.px_in) if sg>0 else (x.px_in-g.hi.max().values)
            fm=np.minimum(adv*x.vol*cs,0.0); fe=((g.cl.last().values-x.px_in)*sg)*x.vol*cs
            rows.append(dict(open=fa,close=fc,days=g.lo.min().index.values,fmin=np.minimum(fm,x.netto),fend=fe,net=float(x.netto)))
        out[(ds,key,win)]=rows; print(ds,key,win,len(rows),'net %.0f'%sum(r['net'] for r in rows),flush=True)
pickle.dump(out,open('/tmp/claude-0/gold6_series.pkl','wb'))
