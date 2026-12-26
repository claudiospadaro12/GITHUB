#!/usr/bin/env python3
"""Controllo con ingressi casuali, modello M3 dal manuale UBS (pip scalati da ATR o prezzo, TrailSL, TrailTP).
Criteri: report/PETROLIO_NULL_CRITERI_2026-12-26.md (ADDENDUM 2). Uso: python3 -I oil_null3.py <oil_m1.pkl> <R111.csv.pkl> <oil_sim2.so> <out_prefix> [draws]"""
import sys,ctypes,pickle,numpy as np,pandas as pd
M1P,PKL,SO,OUT=sys.argv[1:5]; DRAWS=int(sys.argv[5]) if len(sys.argv)>5 else 300
d=pd.read_pickle(M1P); P=pickle.load(open(PKL,'rb')); lib=ctypes.CDLL(SO)
dp=ctypes.POINTER(ctypes.c_double); ip=ctypes.POINTER(ctypes.c_int64); i32=ctypes.POINTER(ctypes.c_int32)
lib.simula2.argtypes=[ctypes.c_int64,dp,dp,dp,ctypes.c_int64,ip,i32,dp]+[dp]*6+[ctypes.c_double,ctypes.c_int64,dp,ip]
op=np.ascontiguousarray(d.open.values); hi=np.ascontiguousarray(d.high.values); lo=np.ascontiguousarray(d.low.values); N=len(op); idx=d.index.values
day=d.index.normalize(); uniq,daynum=np.unique(day.values,return_inverse=True); daynum=daynum.astype(np.int64)
mod=(d.index.hour*60+d.index.minute).values.astype(np.int64); keys=daynum*1440+mod
D1=d.resample('1D').agg({'high':'max','low':'min'}).dropna(); rg=D1.high-D1.low
SP=0.049; PIP=0.01
# modo, periodo ATR, riferimento (ATRDefault o DefaultValue), stop, limit, tsStart, tsSize, tpStart, tpSize
PAR={'P19':('price',190,60,100,30,10,45,140,35),'P20':('atr',139,2.9,85,190,10,10,120,155),'P21':('atr',160,5,190,105,25,45,180,60),
     'P24':('price',30,60,90,140,25,45,180,60),'P35':('price',30,60,180,120,160,145,180,80),'X2':('atr',30,4,250,263,30,25,142.5,92.4)}
def pf(v):
    g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else np.inf
def A(x): return np.ascontiguousarray(x,dtype=np.float64)
def sim(st,sg,px,dist):
    n=len(st); out=np.zeros(n); dur=np.zeros(n,dtype=np.int64)
    lib.simula2(N,op.ctypes.data_as(dp),hi.ctypes.data_as(dp),lo.ctypes.data_as(dp),n,np.ascontiguousarray(st,dtype=np.int64).ctypes.data_as(ip),np.ascontiguousarray(sg,dtype=np.int32).ctypes.data_as(i32),A(px).ctypes.data_as(dp),
        *[A(x).ctypes.data_as(dp) for x in dist],SP,40000,out.ctypes.data_as(dp),dur.ctypes.data_as(ip))
    return out*10.0,dur
def dist(par,price,atr):
    mode,per,ref,stop,lim,tss,tsz,tps,tpz=par
    f=(price/ref) if mode=='price' else (atr/ref)
    k=PIP*f
    return stop*k,lim*k,tss*k,tsz*k,tps*k,tpz*k
rs=np.random.default_rng(20261227); rows=[]
for s,par in PAR.items():
    atr_bar=rg.rolling(par[1]).mean().shift(1).reindex(uniq).values[daynum]
    T=[x for b in 'abcdk' for x in P[s+b]['pos']]
    ent=np.array([np.datetime64(x['ent'].replace(second=0)) for x in T]); side=np.array([1 if x['side']=='buy' else -1 for x in T]); px=np.array([x['px'] for x in T]); real=np.array([x['pnl'] for x in T])/10.0
    st=np.searchsorted(idx,ent,side='left'); ok=(st<N); ok[ok]&=~np.isnan(atr_bar[st[ok]])
    st,side,px,real,ent=st[ok],side[ok],px[ok],real[ok],ent[ok]; n=len(st)
    dd=dist(par,px,atr_bar[st]); m,dur=sim(st,side,px,dd)
    # S1: perdita massima reale / distanza di stop modello
    loss=-real; sel=real<-0.2*dd[0]
    s1=(loss[sel]/dd[0][sel]) if sel.sum() else np.array([np.nan])
    pf_real=pf(m); pf_test=pf(real*10); cor=np.corrcoef(m,real*10)[0,1]
    yrs=pd.DatetimeIndex(ent).year.values; days_by_year={y:np.where(pd.DatetimeIndex(uniq).year==y)[0] for y in np.unique(yrs)}
    cnt=np.bincount(daynum,minlength=len(uniq)); good=cnt>600
    pf1=[];pf2=[]
    for _ in range(DRAWS):
        dr=rs.choice([-1,1],size=n); o2=op[st]; e2=np.where(dr>0,o2+SP,o2)
        m2,_=sim(st,dr,e2,dist(par,o2,atr_bar[st])); pf2.append(pf(m2))
        tgt=np.zeros(n,dtype=np.int64); idx1=np.full(n,-1,dtype=np.int64); pend=np.arange(n)
        for _t in range(12):
            if len(pend)==0: break
            for y in np.unique(yrs[pend]):
                sl_=pend[yrs[pend]==y]; cand=days_by_year[y]; cand=cand[good[cand]]; tgt[sl_]=rs.choice(cand,size=len(sl_))
            key=tgt[pend]*1440+mod[st[pend]]; j=np.minimum(np.searchsorted(keys,key),N-1)
            okk=(daynum[j]==tgt[pend])&(keys[j]-key<=30)&~np.isnan(atr_bar[j]); idx1[pend[okk]]=j[okk]; pend=pend[~okk]
        v=idx1>=0; s1i=idx1[v]; dr1=dr[v]; o1=op[s1i]; e1=np.where(dr1>0,o1+SP,o1)
        m1,_=sim(s1i,dr1,e1,dist(par,o1,atr_bar[s1i])); pf1.append(pf(m1))
    pf1=np.array(pf1); pf2=np.array(pf2); r1=100*np.mean(pf1<pf_real); r2=100*np.mean(pf2<pf_real)
    fd=(abs(pf_real-pf_test)<=0.30) and cor>=0.50
    rows.append(dict(set=s,n=n,pf_tester=round(pf_test,3),pf_modello=round(pf_real,3),corr=round(cor,3),FD=bool(fd),S1_max_loss_su_stop=round(float(np.nanmax(s1)),2),S1_p95=round(float(np.nanpercentile(s1,95)),2),
        N1_media=round(pf1.mean(),3),N1_p95=round(np.percentile(pf1,95),3),rango_N1=round(r1,1),N2_media=round(pf2.mean(),3),N2_p95=round(np.percentile(pf2,95),3),rango_N2=round(r2,1),dur_med_min_modello=float(np.median(dur)),dur_med_min_reale=float(np.median([(x['ext']-x['ent']).total_seconds()/60 for x in T])) ))
    print(rows[-1],flush=True)
R=pd.DataFrame(rows); R.to_csv(OUT+'.csv',sep=';',index=False); print(R.to_string())
