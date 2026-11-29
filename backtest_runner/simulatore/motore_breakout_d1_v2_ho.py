import sys,numpy as np,pandas as pd
sys.path.insert(0,"/home/user/GITHUB/backtest_runner/simulatore")
import motore_breakout_d1_v2 as M
S=pd.read_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_PLATEAU_NULL_2026-11-29.csv'); S=S[S.rango2>=95]
rows=[]
for r in S.itertuples():
    row=dict(kind=r.kind,filt=r.filt,k=r.k,m=r.m,be=r.be,pfI=r.pfI,pfO=r.pfO)
    for c in (0.35,1.0,2.0):
        M.COST=c; d=M.cell(r.kind,r.filt,r.k,r.m,r.be)
        row['IS_c%g'%c]=M.pf(d[d.y<=2014].R); row['OOS_c%g'%c]=M.pf(d[(d.y>=2015)&(d.y<=2022)].R)
        if c==0.35:
            h=d[d.y>=2023]; row['nH']=len(h); row['pfH']=M.pf(h.R); row['anniH+']=(h.groupby('y').R.sum()>0).mean()
            row['pfLong']=M.pf(d[d.side==1].R); row['pfShort']=M.pf(d[d.side==-1].R); row['nLong']=int((d.side==1).sum()); row['nShort']=int((d.side==-1).sum())
        else:
            h=d[d.y>=2023]; row['H_c%g'%c]=M.pf(h.R)
    rows.append(row)
M.COST=0.35
H=pd.DataFrame(rows); H.to_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_HOLDOUT_2026-11-29.csv',index=False)
pd.set_option('display.width',250)
print(H.sort_values('pfH',ascending=False).round(2).to_string())
print('hold-out PF>=1,20:',int((H.pfH>=1.2).sum()),'di',len(H),'| mediano %.2f'%H.pfH.median())
