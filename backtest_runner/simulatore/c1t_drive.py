import numpy as np,pandas as pd,itertools,ctypes,sys,time,os
from multiprocessing import Pool
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'; TAG=os.environ['TAG']; WIN=os.environ['WIN']  # WIN=bear|rally
if WIN=='bear':
    Z=np.load(H+'bear2_%s.npz'%TAG); ownf=lambda nm:H+'ownbear_%s_%s.csv'%(nm,TAG)
else:
    sfx='' if TAG=='A' else '_'+TAG
    Z=np.load(H+'legs%s.npz'%sfx); ownf=lambda nm:H+'own_%s%s.csv'%(nm,sfx)
days=Z['days']; inv=Z['inv']
LEGS=['Lory','Nas','DowCla','DowMax','Tommy','Emily','YenZoe','Stefy','Jack','Artu']
F={k:Z[k] for k in Z.files if '|' in k}
nD=len(days); ends=np.r_[np.flatnonzero(np.diff(inv)),len(inv)-1]; sidx=np.r_[0,ends[:-1]+1]
dayn=days.astype('int64').astype(np.int32); dts=pd.to_datetime(days)
def own(nm):
    r=pd.read_csv(ownf(nm),index_col=0,parse_dates=True); pnl=np.zeros(nD); mr=np.zeros(nD)
    pos=np.searchsorted(days,r.index.values.astype('datetime64[D]'))
    for p,(a,b) in zip(pos,zip(r.pnl.values,r.minrel.values)):
        if p<nD: pnl[p]+=a; mr[p]+=b
    return pnl,mr
OZ=own('Zoe05'); OA=own('Artu09')
if WIN=='bear':
    st=np.array([i for i,d in enumerate(dts) if d.weekday()==0 and pd.Timestamp('2021-10-04')<=d<=pd.Timestamp('2022-06-27')],dtype=np.int32); valid=np.ones(len(st),bool)
else:
    st=np.array([i for i,d in enumerate(dts) if d.weekday()==0 and d>=pd.Timestamp('2024-09-30')],dtype=np.int32); valid=(dts[st]<=pd.Timestamp('2025-10-31'))
lib=ctypes.CDLL(H+'c1t.so'); P=ctypes.POINTER; D_=ctypes.c_double; I=ctypes.c_int
lib.run.argtypes=[I,P(D_),P(D_),P(I),I,P(I),I,I,I]+[D_]*5+[P(I)]*4
dp=lambda a:a.ctypes.data_as(P(D_)); ip=lambda a:a.ctypes.data_as(P(I))
B0=80000.0; ns=len(st)
MODES=(('S',0,0,0),('Sgap',1,0,0),('Snog',2,0,0),('T',0,1,0),('C',0,0,1),('TC',0,1,1),('TCgap',1,1,1),('TCnog',2,1,1))
def sim(pnl,mr,mode,tr,co):
    a=np.zeros(ns,np.int32); b=np.zeros(ns,np.int32); c=np.zeros(ns,np.int32); t=np.zeros(ns,np.int32)
    lib.run(nD,dp(pnl),dp(mr),ip(dayn),ns,ip(st),mode,tr,co,B0,0.03*B0,0.028*B0,0.10*B0,0.005*B0,ip(a),ip(b),ip(c),ip(t)); return a,b,c,t
OWN=[(z,a) for z in (0,0.5,0.9,1.3) for a in (0,0.5,0.9) if z or a]
def evalcombo(spec):
    if spec:
        S=sum(F['%s|%s'%x] for x in spec); cl=S[ends]; mn=np.minimum.reduceat(S,sidx); prev=np.r_[0.0,cl[:-1]]; pnl0=cl-prev; mr0=mn-prev
    else: pnl0=np.zeros(nD); mr0=np.zeros(nD)
    res=[]
    for z,a in OWN:
        pnl=np.ascontiguousarray(pnl0+OZ[0]*(z/0.5)+OA[0]*(a/0.9)); mr=np.ascontiguousarray(mr0+OZ[1]*(z/0.5)+OA[1]*(a/0.9))
        r={'ubs':'+'.join('%s:%s'%x for x in spec),'zoe':z,'artu':a,'worst_loss':float(-mr.min())}
        cum=np.cumsum(pnl); r['maxdd_close']=float((np.maximum.accumulate(np.r_[0.0,cum])[1:]-cum).max())
        for tag,mode,tr,co in MODES:
            s,d,g,t=sim(pnl,mr,mode,tr,co); sv=s[valid]
            r[tag+'_pass']=int((sv==1).sum()); r[tag+'_fail']=int((sv<0).sum()); r[tag+'_open']=int((sv==0).sum()); r[tag+'_n']=int(valid.sum())
            r[tag+'_stuck']=int(((t[valid]>=0)&(sv==0)).sum())
            pd_=d[valid][sv==1]; r[tag+'_med']=float(np.median(pd_)) if len(pd_) else np.nan; r[tag+'_p90']=float(np.percentile(pd_,90)) if len(pd_) else np.nan
            if tag=='TC': r['gs_med']=float(np.median(g[valid]))
        res.append(r)
    return res
def gen():
    if WIN=='bear':
        seen=set()
        for k in range(0,5):
            for sub in itertools.combinations(LEGS,k):
                for pr in itertools.product(('PROP','MEDIO','ALTO'),repeat=k):
                    t=tuple(zip(sub,pr)); seen.add(t); yield t
        EX=[(('Lory','PROP'),('DowCla','PROP'),('DowMax','MEDIO'),('Tommy','ALTO')),(('Lory','PROP'),('DowCla','PROP'),('Tommy','ALTO'),('Jack','PROP')),
            (('Lory','PROP'),('DowCla','PROP'),('Tommy','MEDIO'),('Jack','MEDIO'),('Artu','PROP')),(('Lory','PROP'),('DowCla','PROP'),('Tommy','MEDIO'),('Jack','MEDIO'))]
        for e in list(EX):
            for old,new in (('Lory','Nas'),('Lory','YenZoe')): EX.append(tuple((new if n==old else n,p) for n,p in e))
            EX.append(tuple(list(e)+[('Nas','PROP')]))
        for e in EX:
            if e not in seen: seen.add(e); yield e
    else:
        for k in range(0,7):
            for sub in itertools.combinations(LEGS,k):
                profs=('PROP','MEDIO','ALTO') if k<=4 else ('PROP','MEDIO')
                for pr in itertools.product(profs,repeat=k): yield tuple(zip(sub,pr))
def work(ch):
    o=[]
    for sp in ch: o+=evalcombo(sp)
    return o
if __name__=='__main__':
    t0=time.time(); allc=list(gen()); print('combos',len(allc),'partenze',ns,flush=True)
    if len(sys.argv)>1: allc=allc[:int(sys.argv[1])]
    ch=[allc[i::200] for i in range(200)]; R=[]
    with Pool(4) as p:
        for i,o in enumerate(p.imap_unordered(work,ch)):
            R+=o
            if i%40==0: print(i,len(R),round(time.time()-t0),flush=True)
    pd.DataFrame(R).to_csv(H+'c1t_%s_%s%s.csv'%(WIN,TAG,'_test' if len(sys.argv)>1 else ''),index=False); print('done',len(R),time.time()-t0)
