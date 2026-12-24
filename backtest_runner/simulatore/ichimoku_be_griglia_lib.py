#!/usr/bin/env python3
"""GoldichiClau: break-even e trailing dopo +kR (criteri: report/ICHIMOKU_BE_CRITERI_2026-12-24.md). Uso: ichimoku_be.py <out_csv>"""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, gold_ichimoku_tk as G
def pf(r):
    g=r[r>0].sum(); p=-r[r<0].sum(); return g/p if p>0 else float('nan')
def simula(d,S,be_k=None,be_o=0.0,tr_k=None,tr_m=None,cost=0.35,swap_long=0.055,slip=0.0):
    idx=d.index;O=d.open.values;H=d.high.values;L=d.low.values;A=S.atr.values
    UP=(S.up&S.ku).values;XD=S.dw.values;n=len(d);rows=[];i=60;free=0
    while i<n-2:
        if not UP[i] or i<free or not A[i]>0: i+=1; continue
        e=i+1;ent=O[e];dist=1.5*A[i];sl=ent-dist;j=e;ex=None;mfe=0.0;stopexit=False;armed=False;ext=ent
        while j<n:
            if O[j]<=sl: ex=O[j];stopexit=True;break
            if L[j]<=sl: ex=sl;stopexit=True;break
            mfe=max(mfe,(H[j]-ent)/dist)
            # regole attive dalla barra successiva
            if be_k is not None and H[j]>=ent+be_k*dist: sl=max(sl,ent+be_o*dist)
            if tr_k is not None:
                if H[j]>=ent+tr_k*dist: armed=True
                if armed:
                    ext=max(ext,H[j]); sl=max(sl,ext-tr_m*A[j-1]) if j>e else sl
            if XD[j] and j+1<n: ex=O[j+1];j+=1;break
            j+=1
        if ex is None: break
        nights=(idx[j].normalize()-idx[e].normalize()).days; sw=swap_long*ent*nights/365.0
        c=(cost+sw+(slip if stopexit else 0.0))/dist
        rows.append((idx[e],idx[j],(ex-ent)/dist,c,mfe)); free=j; i=max(i+1,j)
    t=pd.DataFrame(rows,columns=['ts_open','ts_close','R_gross','cost_R','mfe']);t['Rn']=t.R_gross-t.cost_R;t['y']=t.ts_open.dt.year;return t
def ddR(t):
    c=t.sort_values('ts_close').Rn.cumsum().values; return (np.maximum.accumulate(c)-c).max()
def riga(nome,t,base):
    r=dict(variante=nome,n=len(t),n_vs_base=len(t)/len(base),R_tot=t.Rn.sum(),R_vs_base=t.Rn.sum()/base.Rn.sum(),dd_R=ddR(t),win=(t.Rn>0).mean())
    for lab,a,b in (('IS',2004,2014),('OOS',2015,2022),('HO',2023,2026)):
        x=t[(t.y>=a)&(t.y<=b)]; r['pf_'+lab]=pf(x.Rn); r['n_'+lab]=len(x)
    r['anni_pos']=(t.groupby('y').Rn.sum()>0).mean(); return r
