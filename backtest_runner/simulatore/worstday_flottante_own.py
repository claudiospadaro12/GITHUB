import os,sys,numpy as np,pandas as pd
sys.path.insert(0,'/tmp/claude-0/stubs'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); sys.path.insert(0,'/home/user/GITHUB/ea_factory')
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_artu_dd_flottante.py').read().split("out=['# DD")[0]
exec(src)
res,r=sim('2021-01-01',0.5,0.9)
print(res)
r=r.set_index('d'); r['loss_pct']=r.loss/80000*100
r[['loss_pct','pnl']].to_csv('/tmp/claude-0/s/543974571352/scratchpad/own_zoe_artu_days.csv')
print(r.loss_pct.sort_values(ascending=False).head(8))
