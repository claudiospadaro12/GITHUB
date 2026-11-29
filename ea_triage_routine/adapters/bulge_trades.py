#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: Pine/EA Bulge (H1, 10 cross 2005-26), uscita SL 3 ATR + target 1,5R, senza BE/trailing (la migliore su IS di bulge_sala.py).
Esporta il log normalizzato: ts_open, ts_close, symbol, side, R_gross, cost_R (modello A: spread + 0,2 pip). Uso: bulge_trades.py <out.csv>"""
import sys; sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import numpy as np,pandas as pd
import bulge_sala as B
SL,TP,T=3.0,1.5,40
def sim_exit(P,t,d):
    O,H,L,C,basis,atr,sig,wa=P; ent=O[t+1]; a=atr[t]; sl=(L[t]-SL*a) if d==1 else (H[t]+SL*a); risk=abs(ent-sl)
    if risk<=0 or np.isnan(risk): return None
    tpx=ent+d*TP*risk; stop=sl; ex=None; j=t+1
    for j in range(t+1,min(t+1+T,len(C))):
        if d==1:
            if L[j]<=stop: ex=min(O[j],stop); break
            if H[j]>=tpx: ex=max(O[j],tpx) if O[j]>tpx else tpx; break
        else:
            if H[j]>=stop: ex=max(O[j],stop); break
            if L[j]<=tpx: ex=min(O[j],tpx) if O[j]<tpx else tpx; break
    if ex is None: ex=C[j]
    return d*(ex-ent)/risk,j,risk
rows=[]
for s,d in B.load().items():
    P=B.prep(d); idx=d.index; pip=0.01 if 'JPY' in s else 0.0001; sg=P[6]
    for t in np.nonzero(sg)[0]:
        r=sim_exit(P,t,int(sg[t]))
        if r is None: continue
        R,j,risk=r; rows.append((idx[t+1],idx[min(j,len(idx)-1)],s,'long' if sg[t]==1 else 'short',R,(B.SPR[s]+0.2)*pip/risk))
df=pd.DataFrame(rows,columns=['ts_open','ts_close','symbol','side','R_gross','cost_R']).sort_values('ts_open')
df.to_csv(sys.argv[1],index=False); print('trade',len(df),'PF netto',round(B.pf(df.R_gross-df.cost_R),3))
