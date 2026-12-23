"""Challenge FTMO 510359516 da 74.992: EA come ora (K115) contro set RIT (x0,5 di K115), orizzonte 5 e 10 giorni di borsa.
Criteri: report/SIM_10GIORNI_CRITERI_2026-12-23.md. Uso: python3 -I sim_10giorni_challenge.py <scratchpad> <out_csv>"""
import sys, numpy as np, pandas as pd, os
src=open('/home/user/GITHUB/backtest_runner/simulatore/montecarlo_tick.py').read()
head=src.split("rng=np.random.default_rng")[0]
sys.argv=[sys.argv[0],sys.argv[1],'/dev/null']
exec(head,globals())
OUT=sys.argv_out if hasattr(sys,'argv_out') else None
START=74992.81; FLOOR=72000.0; GUARD_T=72400.0; GD=3760.0
rng=np.random.default_rng(20261223); NP=20000
legs=build('tick')
res=[]
DRIFT=-233.0   # reale 03-21/12: -3.031 su 13 giorni di borsa (K115 circa): stress
for x in (0.36,0.78,1.0):
    W,per=weekly(legs,x)           # (NW,7) profitti a x slippage; lotti = base (K~1)
    flat=W.flatten()
    nz=(np.abs(flat)>0)
    for scen,m,drift in (('A_EA_come_ora(K115)',1.15,0.0),('B_set_RIT(x0,575)',0.575,0.0),
                         ('A_stress_deriva_reale',1.15,DRIFT),('B_stress_deriva_reale',0.575,DRIFT*0.5)):
        for H in (5,10):
            # giorni di borsa: prendo solo giorni lun-ven della serie flat (indice giorno calendario)
            days=[i for i in range(len(flat)) if ((pd.Timestamp('2025-01-01')+pd.Timedelta(days=i)).weekday()<5)]
            D=flat[days]*m
            nd=len(D); nb=3                                  # blocchi da 3 giorni
            outs=[]
            for k in range(NP):
                bal=START; flag=0; mn=START; stop=False
                path=[]
                while len(path)<H:
                    s=rng.integers(0,nd-nb); path.extend(D[s:s+nb]+drift/ (1 if drift==0 else 1))
                path=path[:H]
                for p in path:
                    if stop: break
                    p=max(p,-GD)
                    bal+=p; mn=min(mn,bal)
                    if bal<=GUARD_T: stop=True
                outs.append((bal,mn,bal<=GUARD_T,mn<=FLOOR,bal>=76000,bal>=77452))
            o=np.array(outs,dtype=float)
            res.append(dict(slip_x=x,scenario=scen,giorni=H,
               p_guardiano_totale=100*o[:,2].mean(),p_sotto_floor_72000=100*o[:,3].mean(),
               p_fine_sopra_76000=100*o[:,4].mean(),p_fine_sopra_77452=100*o[:,5].mean(),
               mediana=float(np.median(o[:,0])),p10=float(np.percentile(o[:,0],10)),p90=float(np.percentile(o[:,0],90))))
df=pd.DataFrame(res).round(1); df.to_csv(sys.argv[2] if sys.argv[2]!='/dev/null' else '/tmp/sim10.csv',index=False)
pd.set_option('display.width',250); print(df.to_string(index=False)); print(per)
