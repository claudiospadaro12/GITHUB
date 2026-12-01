"""Rieseguie la griglia 5 EA tracciando peggior giorno e DD dal picco. REGOLA scritta prima: 0 fallite, peggior giorno <= 3,5% (margine sul 5%), poi mediana minima."""
import sys,itertools; sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import challenge_5ea as C, pandas as pd, numpy as np
def one(rz,ra,rg,kd,kj):
    tot=[];fail=0;inc=0;mx=0;md=0
    for st in C.starts:
        o1,d1,m1,dd1=C.phase(str(st.date()),0.10,rz,ra,rg,kd,kj); mx=max(mx,m1); md=max(md,dd1)
        if o1 in('daily','total'): fail+=1; continue
        if o1!='pass': inc+=1; continue
        d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
        o2,d2,m2,dd2=C.phase(str(d1n.date()),0.05,rz,ra,rg,kd,kj); mx=max(mx,m2); md=max(md,dd2)
        if o2 in('daily','total'): fail+=1; continue
        if o2!='pass': inc+=1; continue
        tot.append((pd.Timestamp(d2)-st).days)
    return dict(zoe=rz,artu=ra,gbp=rg,dow_lotti=round(kd*0.1,2),jack_lotti=round(kj*0.1,2),ok=len(tot),fail=fail,inc=inc,n=len(C.starts),med=float(np.median(tot)) if tot else np.nan,p75=float(np.percentile(tot,75)) if tot else np.nan,worst_day=mx*100,dd_picco=md*100)
if __name__=='__main__':
    res=[one(*a) for a in itertools.product((0.5,0.9,1.3),(0,0.5,0.9),(0,0.9),(0,15.5,31.0),(0,4.0,9.0,13.0))]
    pd.DataFrame(res).to_csv('/home/user/GITHUB/report/CHALLENGE_5EA_80K_2026-12-01.csv',index=False)
