import os,sys,numpy as np,pandas as pd
sys.path.insert(0,'/tmp/claude-0/stubs'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); sys.path.insert(0,'/home/user/GITHUB/ea_factory')
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_artu_dd_flottante.py').read().split("out=['# DD")[0]
exec(src)
res={}
for nm,(rg,ra) in {'Zoe05':(0.5,0.0),'Artu09':(0.0,0.9)}.items():
    s,r=sim('2024-09-26',rg,ra)
    r=r.set_index('d'); r.index=pd.to_datetime(r.index)
    r=r[r.index<pd.Timestamp('2026-11-01')]
    r['minrel']=-r.loss
    r[['pnl','minrel']].to_csv('own_%s.csv'%nm); print(nm,s,len(r),float(r.pnl.sum()))
