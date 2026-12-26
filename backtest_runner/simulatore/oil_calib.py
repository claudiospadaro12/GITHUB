#!/usr/bin/env python3
"""Calibrazione di TrailTP e unita del trailing sui blocchi a-c; validazione su d-k.
Uso: python3 -I oil_calib.py <oil_m1.pkl> <R111.csv.pkl> <oil_sim2.so> <out_prefix>"""
import sys,ctypes,pickle,itertools,numpy as np,pandas as pd
M1P,PKL,SO,OUT=sys.argv[1:5]
d=pd.read_pickle(M1P); P=pickle.load(open(PKL,'rb')); lib=ctypes.CDLL(SO)
dp=ctypes.POINTER(ctypes.c_double); ip=ctypes.POINTER(ctypes.c_int64); i32=ctypes.POINTER(ctypes.c_int32)
lib.simula2.argtypes=[ctypes.c_int64,dp,dp,dp,ctypes.c_int64,ip,i32,dp]+[dp]*6+[ctypes.c_double,ctypes.c_int64,dp,ip]
op=np.ascontiguousarray(d.open.values); hi=np.ascontiguousarray(d.high.values); lo=np.ascontiguousarray(d.low.values); N=len(op); idx=d.index.values
day=d.index.normalize(); uniq,daynum=np.unique(day.values,return_inverse=True); daynum=daynum.astype(np.int64)
D1=d.resample('1D').agg({'high':'max','low':'min'}).dropna(); rg=D1.high-D1.low
SP=0.049
# per, stop, limit, tsStart, tsSize, tpStart, tpSize
PAR={'P19':(190,100,30,10,45,140,35),'P20':(139,85,190,10,10,120,155),'P21':(160,190,105,25,45,180,60),'P24':(30,90,140,25,45,180,60),'P35':(30,180,120,160,145,180,80),'X2':(30,250,263,30,25,142.5,92.4)}
def pf(v):
    g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else np.inf
def A(x): return np.ascontiguousarray(x,dtype=np.float64)
def sim(st,sg,px,stp,lim,tsa,tza,tpa,tpz):
    n=len(st); out=np.zeros(n); dur=np.zeros(n,dtype=np.int64)
    lib.simula2(N,op.ctypes.data_as(dp),hi.ctypes.data_as(dp),lo.ctypes.data_as(dp),n,np.ascontiguousarray(st,dtype=np.int64).ctypes.data_as(ip),np.ascontiguousarray(sg,dtype=np.int32).ctypes.data_as(i32),A(px).ctypes.data_as(dp),
        A(stp).ctypes.data_as(dp),A(lim).ctypes.data_as(dp),A(tsa).ctypes.data_as(dp),A(tza).ctypes.data_as(dp),A(tpa).ctypes.data_as(dp),A(tpz).ctypes.data_as(dp),SP,40000,out.ctypes.data_as(dp),dur.ctypes.data_as(ip))
    return out*10.0,dur
def distanze(par,a,U,T):
    per,stop,lim,tss,tsz,tps,tpz=par
    stp=stop/100.*a; lm=lim/100.*a
    conv={'U1':lambda v:v/100.*a,'U2':lambda v:np.full_like(a,v*0.01),'U3':lambda v:np.full_like(a,v*0.001),'U4':lambda v:v/100.*stp}
    tsa=conv[U](tss); tza=conv[U](tsz)
    if T=='T0': tpa=np.zeros_like(a); tpzz=np.zeros_like(a)
    elif T=='T1': tpa=conv[U](tps); tpzz=conv[U](tpz)
    else: tpa=conv['U2'](tps); tpzz=conv['U2'](tpz)
    return stp,lm,tsa,tza,tpa,tpzz
data={}
for s,par in PAR.items():
    atr_bar=rg.rolling(par[0]).mean().shift(1).reindex(uniq).values[daynum]
    for blk in 'abcdk':
        T=P[s+blk]['pos']
        if not T: continue
        ent=np.array([np.datetime64(x['ent'].replace(second=0)) for x in T]); sg=np.array([1 if x['side']=='buy' else -1 for x in T]); px=np.array([x['px'] for x in T]); real=np.array([x['pnl'] for x in T])/10.0
        st=np.searchsorted(idx,ent,side='left'); ok=(st<N); ok[ok]&=~np.isnan(atr_bar[st[ok]])
        data[(s,blk)]=(st[ok],sg[ok],px[ok],real[ok],atr_bar[st[ok]])
def valuta(U,T,blocks):
    res={}
    for s,par in PAR.items():
        parts=[data[(s,b)] for b in blocks if (s,b) in data]
        st=np.concatenate([p[0] for p in parts]); sg=np.concatenate([p[1] for p in parts]); px=np.concatenate([p[2] for p in parts]); real=np.concatenate([p[3] for p in parts]); a=np.concatenate([p[4] for p in parts])
        m,du=sim(st,sg,px,*distanze(par,a,U,T)); c=np.corrcoef(m,real)[0,1]
        res[s]=dict(corr=c,pf_m=pf(m),pf_t=pf(real),dur=float(np.median(du)),n=len(m))
    return res
rows=[]
for U in ('U1','U2','U3','U4'):
    for T in ('T0','T1','T2'):
        r=valuta(U,T,'abc'); cm=np.mean([x['corr'] for x in r.values()])
        rows.append(dict(U=U,T=T,corr_media_abc=round(cm,4),**{s+'_corr':round(x['corr'],3) for s,x in r.items()},**{s+'_dur':x['dur'] for s,x in r.items()}))
        print(U,T,'corr media a-c %.4f'%cm,{s:round(x['corr'],2) for s,x in r.items()},flush=True)
R=pd.DataFrame(rows).sort_values('corr_media_abc',ascending=False); R.to_csv(OUT+'_CALIB.csv',sep=';',index=False)
best=R.iloc[0]; print('\nMIGLIORE in calibrazione (a-c):',best.U,best['T'],best.corr_media_abc)
rv=valuta(best.U,best['T'],'dk')
print('\nVALIDAZIONE d+k con',best.U,best['T'])
for s,x in rv.items(): print(s,'n',x['n'],'PF tester %.2f PF modello %.2f corr %.3f durata mediana modello %.0f min'%(x['pf_t'],x['pf_m'],x['corr'],x['dur']),'FD','SI' if (abs(x['pf_m']-x['pf_t'])<=0.30 and x['corr']>=0.50) else 'NO')
# anche validazione di tutte le combinazioni (solo informativo)
pd.DataFrame([dict(U=U,T=T,set=s,**x) for U in ('U1','U2','U3','U4') for T in ('T0','T1','T2') for s,x in valuta(U,T,'dk').items()]).to_csv(OUT+'_VALID_TUTTE.csv',sep=';',index=False)
