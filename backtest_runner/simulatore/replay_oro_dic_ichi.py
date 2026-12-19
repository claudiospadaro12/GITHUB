import sys, pandas as pd, numpy as np, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); sys.path.insert(0,'/home/user/GITHUB/ea_factory')
import gold_ichimoku_tk as G
m1=pd.read_pickle('oro_2026_m1.pkl')
h1=m1.resample('1h').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
S=G.segnali(h1)
t=G.simula(h1,S,cost=0.0,swap_long=0.0)
t=t[t.ts_open>='2026-11-25']
t['ent']=t.entry; t['dist']=1.5*t.atr_entry; t['exit_px']=t.entry+t.R_gross*t.dist
print(t[['ts_open','ts_close','entry','dist','R_gross','exit_px','exit_kind','bars']].to_string())
