#!/usr/bin/env python3
"""Peggior giornata insieme NasLory + DowCla (equity congiunta al minuto, orologio FTMO). Uso: worstday_nas_dow.py <R33 estratta>/ <R29 estratta>/ <out.csv>"""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
B33,B29,OUT=sys.argv[1:4]; BAL=80000.0
def usdst(d):
    y=d.year; m2=pd.Timestamp(y,3,8); m2+=pd.Timedelta(days=(6-m2.weekday())%7); n1=pd.Timestamp(y,11,1); n1+=pd.Timedelta(days=(6-n1.weekday())%7); return m2<=d.normalize()<n1
off=lambda d:2 if usdst(d) else 1
def leg(M,B,pat,end=None):
    idx=M.index; L=M['low'].values; H=M['high'].values; C=M['close'].values; inv=np.unique(idx.normalize().values,return_inverse=True)[1]; res={}
    for prof in ('PROP','MEDIO','ALTO'):
        t=V.trades(glob.glob(B+pat%prof+'/**/*.htm',recursive=True)[0]).reset_index(drop=True)
        sgn=np.where(t.lato=='long',1,-1); fx=(t.px_out-t.px_in)*sgn*t.vol; rr=(t.lordo/fx).replace([np.inf,-np.inf],np.nan); mk=rr.median()
        KF={i:(float(r) if (r==r and abs(f)>200) else float(mk)) for i,r,f in zip(t.index,rr,fx)}
        fmin=np.zeros(len(idx)); real=np.zeros(len(idx))
        for x in t.itertuples():
            sg=1 if x.lato=='long' else -1; fa=x.apre+pd.Timedelta(hours=off(x.apre)); fc=x.chiude+pd.Timedelta(hours=off(x.chiude))
            if end is not None and fc>end: continue
            e=idx.searchsorted(fa.floor('min')); j=idx.searchsorted(fc.floor('min'))
            if e>=len(idx): continue
            j=min(j,len(idx)-1); k=KF[x.Index]
            if j>e: fmin[e:j]+=k*((L[e:j] if sg>0 else H[e:j])-x.px_in)*sg*x.vol
            real[j]+=float(x.netto)
        res[prof]=pd.Series(pd.Series(real).groupby(inv).cumsum().values+fmin,index=idx)
    return res
Mn=pd.concat([pd.read_csv(f) for y in (2024,2025,2026) for f in glob.glob('/tmp/idx/NASUSD_M1_%d/NASUSD_M1_%d.csv'%(y,y))]); Mn['t']=pd.to_datetime(Mn.Time,format='%Y.%m.%d %H:%M')+pd.Timedelta(hours=7)
Mn=Mn.drop_duplicates('t').set_index('t').sort_index(); Mn.columns=[c.lower() for c in Mn.columns]
Md=pd.concat([pd.read_csv(f,sep=';') for f in sorted(glob.glob('/tmp/claude-0/us30/ABTG_M1_US30.cash_202*.csv'))]); Md['t']=pd.to_datetime(Md.time,format='%Y.%m.%d %H:%M'); Md=Md.set_index('t').sort_index(); Md=Md[~Md.index.duplicated()]
N=leg(Mn,B33,'UBSR33_%sFW_M1_80000_2024',pd.Timestamp('2026-07-31 23:59')); D=leg(Md,B29,'UBSR29_%sF60_M1_80000_2020')
W0,W1=pd.Timestamp('2024-09-26'),pd.Timestamp('2026-07-31 23:59')
rows=[]; dayN={}; dayD={}
def dmin(s): return s.groupby(s.index.normalize()).min().clip(upper=0)
for p in ('PROP','MEDIO','ALTO'):
    dayN[p]=dmin(N[p][W0:W1]); dayD[p]=dmin(D[p][W0:W1])
print('NasLory peggior giorno singolo %:',{p:round(dayN[p].min()/BAL*100,2) for p in dayN}); print('DowCla peggior giorno (finestra comune) %:',{p:round(dayD[p].min()/BAL*100,2) for p in dayD})
Dall={p:dmin(D[p]) for p in D}; print('DowCla peggior giorno 2020-26 %:',{p:(round(Dall[p].min()/BAL*100,2),str(Dall[p].idxmin().date())) for p in Dall})
rng=np.random.default_rng(20261209)
for pn in ('PROP','MEDIO','ALTO'):
    for pd_ in ('PROP','MEDIO','ALTO'):
        u=N[pn][W0:W1].index.union(D[pd_][W0:W1].index); g=u.normalize()
        a=N[pn].reindex(u).groupby(g).ffill().fillna(0); b=D[pd_].reindex(u).groupby(g).ffill().fillna(0); J=a+b
        jm=J.groupby(g).min().clip(upper=0); wd=jm.idxmin(); wj=jm.min()
        sm=(dayN[pn].reindex(jm.index).fillna(0)+dayD[pd_].reindex(jm.index).fillna(0)).min()
        both=int(((dayN[pn].reindex(jm.index).fillna(0)<-0.0005*BAL)&(dayD[pd_].reindex(jm.index).fillna(0)<-0.0005*BAL)).sum())
        force=Dall[pd_].min()+dayN[pn].min()
        n_=dayN[pn].reindex(jm.index).fillna(0).values; d_=dayD[pd_].reindex(jm.index).fillna(0).values; best=[]
        for _ in range(2000):
            best.append((n_[rng.permutation(len(n_))]+d_).min())
        p99=np.percentile(best,1)
        rows.append(dict(NasLory=pn,DowCla=pd_,peggior_giorno=str(wd.date()),congiunto_pct=round(wj/BAL*100,2),somma_minimi_pct=round(sm/BAL*100,2),nas_quel_giorno_pct=round(dayN[pn].get(wd,0)/BAL*100,2),dow_quel_giorno_pct=round(dayD[pd_].get(wd,0)/BAL*100,2),giorni_perdono_entrambi=both,coincidenza_forzata_pct=round(force/BAL*100,2),shuffle_p99_pct=round(p99/BAL*100,2),giorni=len(jm)))
R=pd.DataFrame(rows); R.to_csv(OUT,index=False); pd.set_option('display.width',250); print(R.to_string(index=False))
