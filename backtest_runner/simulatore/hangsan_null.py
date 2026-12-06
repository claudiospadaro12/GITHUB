"""Controllo con ingressi casuali per hangsan_JPYc (USDJPY D1, set community 9637059) - APPROSSIMATO (H1 BCM, non M1; uscite del set replicate a mano).
Passo 1 (fedelta): le ENTRATE REALI del tester (S04.csv, 262 operazioni 2013-26) simulate con le uscite approssimate su barre H1 -> si confronta con il PF reale 1,99.
Passo 2 (null): se la fedelta e' accettabile, ingressi casuali (stessa frequenza, orari dalla distribuzione reale, lato casuale) con le stesse uscite."""
import sys,numpy as np,pandas as pd
SL,TP,TS,TZ,COST=1.2,1.8,0.6,0.75,0.02   # yen: Exit_stop 1200, Exit_limit 1800, TrailSL_Start 600, TrailSL_size 750 (punti 0,001)
d=pd.read_csv('/tmp/claude-0/fxh1/ABTG_H1_USDJPY.csv',sep=';'); d['t']=pd.to_datetime(d.date,format='%Y.%m.%d %H:%M'); d=d.set_index('t').sort_index()
d=d[d.index>='2013-01-01']; O=d.open.values; H=d.high.values; L=d.low.values; idx=d.index
def run(i0,side,trail=True,maxbars=24*17):
    e=O[i0]; sl=e-side*SL; tp=e+side*TP
    for j in range(i0,min(i0+maxbars,len(O))):
        hi,lo=H[j],L[j]
        if side==1:
            if lo<=sl: return sl-e
            if hi>=tp: return TP
            if trail and hi-e>=TS: sl=max(sl,hi-TZ)
        else:
            if hi>=sl: return e-sl
            if lo<=tp: return TP
            if trail and e-lo>=TS: sl=min(sl,lo+TZ)
    return side*(O[min(i0+maxbars,len(O)-1)]-e)
def pf(x): x=np.array(x)-COST; w=x[x>0].sum(); l=-x[x<0].sum(); return w/l if l>0 else np.nan
s=pd.read_csv('/home/user/GITHUB/ea_triage_routine/IN_ANALISI/R22_20261205/S04.csv'); s['to']=pd.to_datetime(s.ts_open)
pos=idx.searchsorted(s.to.dt.floor('h')); ok=pos<len(idx)
for trail in (True,False):
    r=[run(int(p),1 if sd=='long' else -1,trail) for p,sd in zip(pos[ok],s.side[ok])]
    print('FEDELTA entrate reali, trail=%s: n=%d PF %.2f netto %.1f yen (tester reale: PF 1,99; lato opposto:'%(trail,len(r),pf(r),np.sum(r)-COST*len(r)),end=' ')
    r2=[run(int(p),-1 if sd=='long' else 1,trail) for p,sd in zip(pos[ok],s.side[ok])]; print('PF %.2f)'%pf(r2))
# ---- passo 2: null con ingressi casuali
rng=np.random.default_rng(20261206); NDR=2000
hrs=s.to.dt.hour.values; pl=(s.side=='long').mean(); wd=(idx.dayofweek<5)&(idx.hour>=0)
cand={h:np.where((idx.hour==h)&(idx.dayofweek<5)&(idx<'2026-10-25'))[0] for h in range(24)}
def null(trail,flip_share=pl):
    out=[]
    for _ in range(NDR):
        x=[]
        for h in rng.choice(hrs,len(hrs)):
            c=cand[h]; i=int(c[rng.integers(len(c))]); sd=1 if rng.random()<flip_share else -1; x.append(run(i,sd,trail))
        out.append(pf(x))
    return np.array(out)
res={}
for trail in (False,True):
    r=[run(int(p),1 if sd=='long' else -1,trail) for p,sd in zip(pos[ok],s.side[ok])]; real=pf(r)
    nl=null(trail); res[trail]=(real,nl)
    print('NULL trail=%s: PF casuali mediana %.2f p5 %.2f p95 %.2f p99 %.2f max %.2f | PF entrate reali sim %.2f -> rango %.1f%% (casuali sotto) ; PF tester 1,99 -> rango %.1f%%'%(trail,np.median(nl),np.percentile(nl,5),np.percentile(nl,95),np.percentile(nl,99),nl.max(),real,100*(nl<real).mean(),100*(nl<1.99).mean()))
# null con lato 50/50 (senza il vantaggio del drift long)
nl5=null(False,0.5); print('NULL lato 50/50 trail=False: mediana %.2f p95 %.2f max %.2f'%(np.median(nl5),np.percentile(nl5,95),nl5.max()))
# per sotto-periodi: PF reale simulato e null su 2013-19 e 2020-26 (n e uscite uguali)
