import sys; sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import numpy as np,pandas as pd
import motore_breakout_d1_v2 as M
M.GAPFIX=True
t0,t1=pd.Timestamp('2024-07-10'),pd.Timestamp('2026-11-01')
rows=[]
for i in range(70,M.nd-1):
    d=pd.Timestamp(M.UD[i])
    if d<t0 or d>t1 or M.wd[i]>=5 or np.isnan(M.atr[i-1]): continue
    ok=M.rng_[i-1]<0.8*M.atr[i-1]
    hh,ll=M.levels('P3',i)
    rows.append(dict(data=d.date(),atr=round(M.atr[i-1],3),range_ieri=round(M.rng_[i-1],3),rapporto=round(M.rng_[i-1]/M.atr[i-1],3),filtro=int(ok),hh=(round(hh,3) if not np.isnan(hh) else ''),ll=(round(ll,3) if not np.isnan(ll) else ''),chiusura_ieri=round(M.dc[i-1],3)))
D=pd.DataFrame(rows); D.to_csv('/home/user/GITHUB/report/BREAKOUT_COMP_ATTESO_GIORNI_2026-11-30.csv',index=False)
r=M.cell('P3',1,1.0,3,0); r['d']=pd.to_datetime(r.d); r=r[(r.d>=t0)&(r.d<=t1)]
r['data']=r.d.dt.date; r[['data','side','t','R']].round(3).to_csv('/home/user/GITHUB/report/BREAKOUT_COMP_ATTESO_TRADE_2026-11-30.csv',index=False)
print('giorni nel periodo %d, con filtro attivo %d, con almeno un livello %d'%(len(D),D.filtro.sum(),((D.filtro==1)&((D.hh!='')|(D.ll!=''))).sum()))
print('operazioni attese %d | PF %.2f | R tot %.1f | media %.3f | long %d short %d'%(len(r),M.pf(r.R),r.R.sum(),r.R.mean(),(r.side==1).sum(),(r.side==-1).sum()))
for y,g in r.groupby(r.d.dt.year): print(y,len(g),'PF %.2f'%M.pf(g.R),'R %.1f'%g.R.sum())
