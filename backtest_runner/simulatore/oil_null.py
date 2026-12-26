#!/usr/bin/env python3
"""Controllo con ingressi casuali sui 6 set petrolio (modello approssimato delle uscite). Criteri: report/PETROLIO_NULL_CRITERI_2026-12-26.md
Uso: python3 -I oil_null.py <oil_m1.pkl> <R111.csv.pkl> <oil_sim.so> <out_prefix> [draws]"""
import sys,ctypes,pickle,numpy as np,pandas as pd
M1P,PKL,SO,OUT=sys.argv[1:5]; DRAWS=int(sys.argv[5]) if len(sys.argv)>5 else 300
d=pd.read_pickle(M1P); P=pickle.load(open(PKL,'rb'))
lib=ctypes.CDLL(SO)
dp=ctypes.POINTER(ctypes.c_double); ip=ctypes.POINTER(ctypes.c_int64); i32=ctypes.POINTER(ctypes.c_int32)
lib.simula.argtypes=[ctypes.c_int64,dp,dp,dp,ctypes.c_int64,ip,i32,dp,dp,ctypes.c_double,ctypes.c_double,ctypes.c_double,ctypes.c_double,ctypes.c_double,ctypes.c_int64,dp,ip]
op=np.ascontiguousarray(d.open.values); hi=np.ascontiguousarray(d.high.values); lo=np.ascontiguousarray(d.low.values)
N=len(op); idx=d.index.values
day=d.index.normalize(); uniq,daynum=np.unique(day.values,return_inverse=True); daynum=daynum.astype(np.int64)
mod=(d.index.hour*60+d.index.minute).values.astype(np.int64); keys=daynum*1440+mod
D1=d.resample('1D').agg({'high':'max','low':'min'}).dropna(); rng_=(D1.high-D1.low)
SP=0.049
PAR={'P19':(190,100,30,10,45),'P20':(139,85,190,10,10),'P21':(160,190,105,25,45),'P24':(30,90,140,25,45),'P35':(30,180,120,160,145),'X2':(30,250,263,30,25)}
def pf(v):
    g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else np.inf
def run(start,dirs,entry,atr,par):
    n=len(start); out=np.zeros(n); dur=np.zeros(n,dtype=np.int64)
    start=np.ascontiguousarray(start,dtype=np.int64); dirs=np.ascontiguousarray(dirs,dtype=np.int32); entry=np.ascontiguousarray(entry); atr=np.ascontiguousarray(atr)
    _,stop,lim,ts,tz=par
    lib.simula(N,op.ctypes.data_as(dp),hi.ctypes.data_as(dp),lo.ctypes.data_as(dp),n,start.ctypes.data_as(ip),dirs.ctypes.data_as(i32),entry.ctypes.data_as(dp),atr.ctypes.data_as(dp),stop/100.,lim/100.,ts/100.,tz/100.,SP,40000,out.ctypes.data_as(dp),dur.ctypes.data_as(ip))
    return out*10.0,dur
rs=np.random.default_rng(20261226); rows=[]
for s,par in PAR.items():
    per=par[0]; atr_day=rng_.rolling(per).mean().shift(1); atr_bar=atr_day.reindex(uniq).values[daynum]   # ATR di ogni barra (giorno server)
    T=[x for b in 'abcdk' for x in P[s+b]['pos']]
    ent=np.array([np.datetime64(x['ent'].replace(second=0)) for x in T]); side=np.array([1 if x['side']=='buy' else -1 for x in T]); px=np.array([x['px'] for x in T]); real=np.array([x['pnl'] for x in T])
    st=np.searchsorted(idx,ent,side='left'); ok=(st<N)&~np.isnan(atr_bar[np.minimum(st,N-1)])
    st,side,px,real,ent=st[ok],side[ok],px[ok],real[ok],ent[ok]; n=len(st); a=atr_bar[st]
    # modello sugli ingressi reali
    m,dur=run(st,side,px,a,par)
    pf_real=pf(m); pf_test=pf(real); cor=np.corrcoef(m,real/10.0)[0,1]
    # N2: stesso istante, verso casuale (ingresso all'apertura del minuto)
    ent_o=np.where(True,op[st],0)
    yrs=pd.DatetimeIndex(ent).year.values; days_by_year={y:np.where((pd.DatetimeIndex(uniq).year==y))[0] for y in np.unique(yrs)}
    cnt=np.bincount(daynum,minlength=len(uniq)); good=cnt>600
    pf1=[];pf2=[]
    for _ in range(DRAWS):
        dr=rs.choice([-1,1],size=n)
        e2=np.where(dr>0,op[st]+SP,op[st])
        m2,_=run(st,dr,e2,a,par); pf2.append(pf(m2))
        # N1: giorno casuale stesso anno, stesso minuto del giorno
        tgt=np.zeros(n,dtype=np.int64); idx1=np.full(n,-1,dtype=np.int64); pend=np.arange(n)
        for _try in range(12):
            if len(pend)==0: break
            for y in np.unique(yrs[pend]):
                sel=pend[yrs[pend]==y]; cand=days_by_year[y]; cand=cand[good[cand]]
                tgt[sel]=rs.choice(cand,size=len(sel))
            key=tgt[pend]*1440+mod[st[pend]]
            j=np.searchsorted(keys,key); j=np.minimum(j,N-1)
            okk=(daynum[j]==tgt[pend])&(keys[j]-key<=30)&~np.isnan(atr_bar[j])
            idx1[pend[okk]]=j[okk]; pend=pend[~okk]
        v=idx1>=0; s1=idx1[v]; dr1=dr[v]; e1=np.where(dr1>0,op[s1]+SP,op[s1])
        m1,_=run(s1,dr1,e1,atr_bar[s1],par); pf1.append(pf(m1))
    pf1=np.array(pf1); pf2=np.array(pf2)
    r1=100*np.mean(pf1<pf_real); r2=100*np.mean(pf2<pf_real)
    fd=(abs(pf_real-pf_test)<=0.30) and cor>=0.50
    rows.append(dict(set=s,n=n,pf_tester=round(pf_test,3),pf_modello=round(pf_real,3),corr=round(cor,3),FD=fd,N1_media=round(pf1.mean(),3),N1_p5=round(np.percentile(pf1,5),3),N1_p95=round(np.percentile(pf1,95),3),rango_N1=r1,N2_media=round(pf2.mean(),3),N2_p95=round(np.percentile(pf2,95),3),rango_N2=r2,dur_med_min=float(np.median(dur)),mean_real_model=round(m.mean(),4),mean_N1=round(0,0)))
    print(rows[-1],flush=True)
R=pd.DataFrame(rows); R.to_csv(OUT+'.csv',sep=';',index=False); print(R.drop(columns=['mean_N1']).to_string())
