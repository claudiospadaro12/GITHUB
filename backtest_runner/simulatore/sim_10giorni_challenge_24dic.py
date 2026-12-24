"""[24/12: stato attuale, saldo 72.827,77] Challenge FTMO 510359516 da 74.992: EA come ora (K115) contro set RIT (x0,5 di K115), orizzonte 5 e 10 giorni di borsa.
Criteri: report/SIM_10GIORNI_CRITERI_2026-12-23.md. Uso: python3 -I sim_10giorni_challenge.py <scratchpad> <out_csv>"""
import sys, numpy as np, pandas as pd, os
src=open('/home/user/GITHUB/backtest_runner/simulatore/montecarlo_tick.py').read()
head=src.split("rng=np.random.default_rng")[0]
sys.argv=[sys.argv[0],sys.argv[1],'/dev/null']
exec(head,globals())
OUT=sys.argv_out if hasattr(sys,'argv_out') else None
START=72827.77; FLOOR=72000.0; GUARD_T=72400.0; GD=3760.0
rng=np.random.default_rng(20261224); NP=20000
legs=build('tick')
legsC=[l for l in legs if l[0] not in ('GoldenEmily','StefyGold')]
res=[]
DRIFT=-233.0   # reale 03-21/12: -3.031 su 13 giorni di borsa (K115 circa): stress
for x in (0.36,0.78,1.0):
    W,per=weekly(legs,x)
    WC,_=weekly(legsC,x)
    flatA=W.flatten(); flatC=WC.flatten()
    for scen,m,drift,flat in (('A_EA_come_ora(K115)',1.15,0.0,flatA),('B_set_RIT(x0,575)',0.575,0.0,flatA),
                         ('A_stress_deriva_reale',1.15,DRIFT,flatA),('B_stress_deriva_reale',0.575,DRIFT*0.5,flatA),
                         ('C_senza_Emily_Stefy(K115)',1.15,0.0,flatC),('C_stress_deriva',1.15,DRIFT*0.5,flatC)):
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
                outs.append((bal,mn,bal<=GUARD_T,mn<=FLOOR,bal>=74000,bal>=76000))
            o=np.array(outs,dtype=float)
            res.append(dict(slip_x=x,scenario=scen,giorni=H,
               p_guardiano_totale=100*o[:,2].mean(),p_sotto_floor_72000=100*o[:,3].mean(),
               p_fine_sopra_74000=100*o[:,4].mean(),p_fine_sopra_76000=100*o[:,5].mean(),
               mediana=float(np.median(o[:,0])),p10=float(np.percentile(o[:,0],10)),p90=float(np.percentile(o[:,0],90))))
df=pd.DataFrame(res).round(1); df.to_csv(sys.argv[2] if sys.argv[2]!='/dev/null' else '/tmp/sim10.csv',index=False)
pd.set_option('display.width',250); print(df.to_string(index=False)); print(per)
