import sys; sys.path.insert(0,'/home/user/GITHUB/ea_factory')
import numpy as np, pandas as pd, indici_famiglie as X, fastsim as F
import warnings; warnings.filterwarnings('ignore')
mk={n:X.carica(n) for n in X.PANIERE}; df=X.trades_family('D',mk,dict(X.DEF['D'])); y=df.t_in.dt.year
for a,b in ((2004,2008),(2009,2014),(2015,2019),(2020,2022),(2023,2026),(2020,2026)):
    s=df[(y>=a)&(y<=b)]; print(a,b,len(s),round(F.pf(s.R.values),2),{n:round(F.pf(g.R.values),2) for n,g in s.groupby('mkt')})
P=df[(y>=2004)&(y<=2022)]
for sl in (0.0,0.02,0.03,0.05,0.10): print('slip',sl,round(F.pf((P.R-sl).values),2),'HO',round(F.pf((df[y>=2023].R-sl).values),2))
