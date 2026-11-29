import sys,numpy as np,pandas as pd
sys.path.insert(0,"/home/user/GITHUB/backtest_runner/simulatore")
from motore_breakout_d1_v2 import cell,pf
R=pd.read_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_GRIGLIA_2026-11-29.csv')
R['pass']=(R.pfI>=1.3)&(R.pfO>=1.2)&(R.nI>=100)&(R.nO>=100)&(R.anni>=0.6)
adj={'N10':['N20'],'N20':['N10'],'P2':['P3'],'P3':['P2']}
def key(r): return (r.kind,r.filt,r.k,r.m,r.be)
idx={key(r):r for r in R.itertuples()}
def nb(r):
    o=[]
    o+= [(r.kind,r.filt,2*0.5 if r.k==0.5 else 0.5,r.m,r.be)]
    o+= [(r.kind,r.filt,r.k,5-r.m,r.be)]
    o+= [(r.kind,r.filt,r.k,r.m,1-r.be)]
    o+= [(a,r.filt,r.k,r.m,r.be) for a in adj[r.kind]]
    return [idx[x] for x in o if x in idx]
pl=[]
for r in R.itertuples():
    v=nb(r); pl.append(np.mean([x.pfI>=1.10 for x in v]))
R['plateau']=pl
S=R[R['pass']&(R.plateau>=0.7)].copy()
print('passano IS+OOS',int(R['pass'].sum()),'| con plateau>=70%:',len(S))
print('per filtro:',S.groupby('filt').size().to_dict(),'per livello:',S.groupby('kind').size().to_dict())
# controllo casuale sulle celle con plateau
rng=np.random.default_rng(12345); rk=[]
for r in S.itertuples():
    reals=pf(cell(r.kind,r.filt,r.k,r.m,r.be).query('y<=2014').R)
    nl=[]
    for _ in range(100):
        c=cell(r.kind,r.filt,r.k,r.m,r.be,null=rng); nl.append(pf(c.query('y<=2014').R))
    rk.append((np.array(nl)<reals).mean()*100)
S['rango']=rk
S.to_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_PLATEAU_NULL_2026-11-29.csv',index=False)
print(S.sort_values('rango',ascending=False)[['kind','filt','k','m','be','nI','pfI','pfO','plateau','rango']].round(2).to_string())
