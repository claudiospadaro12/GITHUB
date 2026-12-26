"""Caricamento prezzi M1 petrolio (OIL_M1_<anno>.csv, ts ms UTC) -> server BCM (UTC+1 fisso), barre H1/D1."""
import glob,os,numpy as np,pandas as pd
def carica(cartella):
    dfs=[]
    for f in sorted(glob.glob(os.path.join(cartella,'OIL_M1_*.csv'))):
        d=pd.read_csv(f,sep=';',dtype={'ts':np.int64}); dfs.append(d)
    d=pd.concat(dfs,ignore_index=True)
    d.index=pd.to_datetime(d.ts,unit='ms')+pd.Timedelta(hours=1)   # ora BCM
    d=d[['open','high','low','close']].astype(float); d=d[~d.index.duplicated()].sort_index()
    return d
def barre(d,rule):
    return d.resample(rule).agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
