import numpy as np,pandas as pd,itertools,ctypes,sys,time,os
from multiprocessing import Pool
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'; TAG=os.environ['TAG']; WIN=os.environ['WIN']; LIM=int(os.environ.get('LIM','0'))
if WIN=='rally':
    Z=np.load(H+'legs_%s.npz'%TAG); ownf=lambda nm:H+'own_%s_%s.csv'%(nm,TAG); smin,smax='2024-10-01','2025-10-31'
else:
    Z=np.load(H+'bear_%s.npz'%TAG); ownf=lambda nm:H+'ownbear_%s_%s.csv'%(nm,TAG); smin,smax='2021-10-01','2022-03-31'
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
st=[]; seen=set()
for i,d in enumerate(dts):
    if pd.Timestamp(smin)<=d<=pd.Timestamp(smax) and (d.year,d.month) not in seen: seen.add((d.year,d.month)); st.append(i)
st=np.array(st,np.int32); ns=len(st)
lib=ctypes.CDLL(H+'sim_1s.so'); P=ctypes.POINTER; dbl=ctypes.c_double; I=ctypes.c_int
lib.run.argtypes=[I,P(dbl),P(dbl),P(I),ctypes.c_char_p,I,P(I),dbl,dbl,I,I,I,dbl,P(I),P(I),P(I),P(dbl),P(I),P(I)]
dp=lambda a:a.ctypes.data_as(P(dbl)); ip=lambda a:a.ctypes.data_as(P(I))
B0=80000.0; KS=(0.5,0.75,1.0,1.5,2.0,3.0); MODES=(('S0',0,0),('T',1,0),('C',0,1),('TC',1,1))
OWN=[(z,a) for z in (0,0.5,0.9,1.3) for a in (0,0.5,0.9) if z or a]
meb=me.tobytes()
def one(pnl,mr,k,tr,co):
    ph=np.zeros(ns,np.int32); br=np.zeros(ns,np.int32); fi=np.zeros(ns,np.int32); pay=np.zeros(ns); tg=np.zeros(ns,np.int32); pa=np.zeros(ns,np.int32)
    lib.run(nD,dp(pnl),dp(mr),ip(dayn),meb,ns,ip(st),B0,k,365,tr,co,0.9,ip(ph),ip(br),ip(fi),dp(pay),ip(tg),ip(pa)); return ph,br,fi,pay,tg,pa
def evalcombo(spec):
    if spec:
        S=sum(F['%s|%s'%x] for x in spec); cl=S[ends]; mn=np.minimum.reduceat(S,sidx); prev=np.r_[0.0,cl[:-1]]; pnl0=cl-prev; mr0=mn-prev
    else: pnl0=np.zeros(nD); mr0=np.zeros(nD)
    res=[]
    for z,a in OWN:
        pnl=np.ascontiguousarray(pnl0+OZ[0]*(z/0.5)+OA[0]*(a/0.9)); mr=np.ascontiguousarray(mr0+OZ[1]*(z/0.5)+OA[1]*(a/0.9))
        r={'ubs':'+'.join('%s:%s'%x for x in spec),'zoe':z,'artu':a}
        for k in KS:
            for tag,tr,co in MODES:
                ph,br,fi,pay,tg,pa=one(pnl,mr,k,tr,co); key='%s_%s'%(tag,k)
                r['br_'+key]=float(br.mean()); r['pay_'+key]=float(np.median(pay)/B0*100); r['paym_'+key]=float(pay.mean()/B0*100); r['fund_'+key]=float((ph==2).mean())
                if tag in ('S0','TC'):
                    f=fi[fi>=0]; r['first_'+key]=float(np.median(f)) if len(f) else np.nan
                    pp=pa[pa>=0]; r['pass_'+key]=float(np.median(pp)) if len(pp) else np.nan
                    ok=(tg>=0)&(pa>=0); r['delay_'+key]=float(np.median((pa-tg)[ok])) if ok.any() else np.nan
                    r['stuck_'+key]=float(((tg>=0)&(pa<0)).mean())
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
    if LIM: allc=allc[:LIM]
    ch=[allc[i::200] for i in range(200)]; R=[]
    with Pool(4) as p:
        for i,o in enumerate(p.imap_unordered(work,ch)):
            R+=o
            if i%40==0: print(i,len(R),round(time.time()-t0),flush=True)
    pd.DataFrame(R).to_csv(H+('ft1s_%s_%s%s.csv'%(WIN,TAG,'_test' if LIM else '')),index=False); print('done',len(R),time.time()-t0)
