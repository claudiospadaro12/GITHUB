import numpy as np,pandas as pd,itertools,ctypes,sys,time,os
from multiprocessing import Pool
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'; TAG=os.environ['TAG']; WIN=os.environ['WIN']
if WIN=='rally':
    Z=np.load(H+'legs_%s.npz'%TAG); ownf=lambda nm:H+'own_%s_%s.csv'%(nm,TAG)
    smin,smax='2024-10-01','2025-10-31'
else:
    Z=np.load(H+'bear_%s.npz'%TAG); ownf=lambda nm:H+'ownbear_%s_%s.csv'%(nm,TAG)
    smin,smax='2021-10-01','2022-03-31'
days=Z['days']; inv=Z['inv']
LEGS=['Lory','Nas','DowCla','DowMax','Tommy','Emily','YenZoe','Stefy'] if WIN=='rally' else ['DowCla','DowMax','Tommy','Emily','YenZoe','Stefy']
F={k:Z[k] for k in Z.files if '|' in k}
nD=len(days); ends=np.r_[np.flatnonzero(np.diff(inv)),len(inv)-1]; sidx=np.r_[0,ends[:-1]+1]
dayn=days.astype('int64').astype(np.int32); dts=pd.to_datetime(days)
mo=np.array([d.month for d in dts]); me=np.zeros(nD,np.int8)
for i in range(nD):
    if i==nD-1 or mo[i+1]!=mo[i]: me[i]=1
def own(nm):
    r=pd.read_csv(ownf(nm),index_col=0,parse_dates=True); pnl=np.zeros(nD); mr=np.zeros(nD)
    pos=np.searchsorted(days,r.index.values.astype('datetime64[D]'))
    for p,(a,b) in zip(pos,zip(r.pnl.values,r.minrel.values)):
        if p<nD: pnl[p]+=a; mr[p]+=b
    return pnl,mr
OZ=own('Zoe05'); OA=own('Artu09')
# partenze: primo giorno di dati di ogni mese nel range
st=[]; seen=set()
for i,d in enumerate(dts):
    if pd.Timestamp(smin)<=d<=pd.Timestamp(smax) and (d.year,d.month) not in seen: seen.add((d.year,d.month)); st.append(i)
st=np.array(st,np.int32); ns=len(st)
lib=ctypes.CDLL(H+'sim_ft.so')
P=ctypes.POINTER; dbl=ctypes.c_double
lib.run.argtypes=[ctypes.c_int,P(dbl),P(dbl),P(ctypes.c_int),ctypes.c_char_p,ctypes.c_int,P(ctypes.c_int),dbl,dbl,ctypes.c_int,P(ctypes.c_int),P(ctypes.c_int),P(ctypes.c_int),P(dbl)]
dp=lambda a:a.ctypes.data_as(P(dbl)); ip=lambda a:a.ctypes.data_as(P(ctypes.c_int))
B0=80000.0; DDS=(0.06,0.07,0.08,0.10); KS=(0.5,0.75,1.0,1.5,2.0,3.0)
OWN=[(z,a) for z in (0,0.5,0.9,1.3) for a in (0,0.5,0.9) if z or a]
meb=me.tobytes()
def one(pnl,mr,k):
    ph=np.zeros(ns,np.int32); br=np.zeros(ns,np.int32); fi=np.zeros(ns,np.int32); pay=np.zeros(ns)
    lib.run(nD,dp(pnl),dp(mr),ip(dayn),meb,ns,ip(st),B0,k,365,ip(ph),ip(br),ip(fi),dp(pay)); return ph,br,fi,pay
def evalcombo(spec):
    if spec:
        S=sum(F['%s|%s'%x] for x in spec); cl=S[ends]; mn=np.minimum.reduceat(S,sidx); prev=np.r_[0.0,cl[:-1]]; pnl0=cl-prev; mr0=mn-prev
    else: pnl0=np.zeros(nD); mr0=np.zeros(nD)
    res=[]
    for z,a in OWN:
        pnl=np.ascontiguousarray(pnl0+OZ[0]*(z/0.5)+OA[0]*(a/0.9)); mr=np.ascontiguousarray(mr0+OZ[1]*(z/0.5)+OA[1]*(a/0.9))
        r={'ubs':'+'.join('%s:%s'%x for x in spec),'zoe':z,'artu':a}
        for k in KS:
            ph,br,fi,pay=one(pnl,mr,k); key=str(k)
            r['ftbr_'+key]=float(br.mean()); r['ftfund_'+key]=float((ph==2).mean()); r['ftpay_'+key]=float(np.median(pay)/B0*100); r['ftpaym_'+key]=float(pay.mean()/B0*100)
            f=fi[(fi>=0)]; r['ftfirst_'+key]=float(np.median(f)) if len(f) else np.nan
        res.append(r)
    return res
def gen():
    for kk in range(0,7):
        for sub in itertools.combinations(LEGS,kk):
            profs=('PROP','MEDIO','ALTO') if kk<=4 else ('PROP','MEDIO')
            for pr in itertools.product(profs,repeat=kk): yield tuple(zip(sub,pr))
def work(ch):
    o=[]
    for sp in ch: o+=evalcombo(sp)
    return o
if __name__=='__main__':
    t0=time.time(); allc=list(gen()); print('combos',len(allc),'partenze',ns,flush=True)
    ch=[allc[i::200] for i in range(200)]; R=[]
    with Pool(4) as p:
        for i,o in enumerate(p.imap_unordered(work,ch)):
            R+=o
            if i%40==0: print(i,len(R),round(time.time()-t0),flush=True)
    pd.DataFrame(R).to_csv(H+'ft_%s_%s.csv'%(WIN,TAG),index=False); print('done',len(R),time.time()-t0)
