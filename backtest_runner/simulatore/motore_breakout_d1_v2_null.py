import sys,numpy as np,pandas as pd
sys.path.insert(0,"/home/user/GITHUB/backtest_runner/simulatore")
from multiprocessing import Pool
from motore_breakout_d1_v2 import cell,pf
S=pd.read_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_PLATEAU_NULL_2026-11-29.csv')
def job(a):
    i,(kind,filt,k,m,be)=a; rng=np.random.default_rng(1000+i)
    reals=pf(cell(kind,filt,k,m,be).query('y<=2014').R)
    nl=[pf(cell(kind,filt,k,m,be,null=rng).query('y<=2014').R) for _ in range(100)]
    return i,(np.array(nl)<reals).mean()*100,np.nanmedian(nl),np.nanpercentile(nl,95)
if __name__=='__main__':
    with Pool(4) as p: out=p.map(job,list(enumerate(zip(S.kind,S.filt,S.k,S.m,S.be))))
    S['rango2']=[o[1] for o in sorted(out)];S['null_med']=[o[2] for o in sorted(out)];S['null_p95']=[o[3] for o in sorted(out)]
    S.to_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_PLATEAU_NULL_2026-11-29.csv',index=False)
    print(S.sort_values('rango2',ascending=False)[['kind','filt','k','m','be','nI','pfI','pfO','rango2','null_med','null_p95']].head(12).round(2).to_string())
    print('rango>=95:',int((S.rango2>=95).sum()),'di',len(S),'| null mediano medio %.2f'%S.null_med.mean())
