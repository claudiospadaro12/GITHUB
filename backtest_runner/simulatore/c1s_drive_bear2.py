import numpy as np,pandas as pd,itertools,ctypes,sys,time
from multiprocessing import Pool
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'; import os; TAG=os.environ['TAG']
Z=np.load(H+'bear2_%s.npz'%TAG); days=Z['days']; inv=Z['inv']
LEGS=['Lory','Nas','DowCla','DowMax','Tommy','Emily','YenZoe','Stefy','Jack','Artu']
F={k:Z[k] for k in Z.files if '|' in k}
nD=len(days); ends=np.r_[np.flatnonzero(np.diff(inv)),len(inv)-1]; sidx=np.r_[0,ends[:-1]+1]
dayn=days.astype('int64').astype(np.int32)
dts=pd.to_datetime(days)
def own(nm):
    r=pd.read_csv(H+'ownbear_%s_%s.csv'%(nm,TAG),index_col=0,parse_dates=True)
    pnl=np.zeros(nD); mr=np.zeros(nD)
    pos=np.searchsorted(days,r.index.values.astype('datetime64[D]'))
    for p,(a,b) in zip(pos,zip(r.pnl.values,r.minrel.values)):
        if p<nD: pnl[p]+=a; mr[p]+=b
    return pnl,mr
OZ=own('Zoe05'); OA=own('Artu09')
mon=[i for i,d in enumerate(dts) if d.weekday()==0 and d>=pd.Timestamp('2021-10-04') and d<=pd.Timestamp('2022-06-27')]
st=np.array(mon,dtype=np.int32); valid=np.ones(len(st),bool)
lib=ctypes.CDLL(H+'sim1.so')
def dp(a): return a.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
def ip(a): return a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
lib.run.argtypes=[ctypes.c_int,ctypes.POINTER(ctypes.c_double),ctypes.POINTER(ctypes.c_double),ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.POINTER(ctypes.c_int),ctypes.c_int]+[ctypes.c_double]*6+[ctypes.POINTER(ctypes.c_int)]*3
B0=80000.0
def simmode(pnl,mr,mode):
    ns=len(st); a=np.zeros(ns,np.int32); b=np.zeros(ns,np.int32); c=np.zeros(ns,np.int32)
    lib.run(nD,dp(pnl),dp(mr),ip(dayn),ns,ip(st),mode,B0,88000.0,2400.0,2240.0,8000.0,7600.0,ip(a),ip(b),ip(c))
    return a,b,c
OWN=[(z,a) for z in (0,0.5,0.9,1.3) for a in (0,0.5,0.9) if z or a]
def evalcombo(spec):
    # spec = tuple of (leg,prof)
    if spec:
        S=sum(F['%s|%s'%x] for x in spec)
        cl=S[ends]; mn=np.minimum.reduceat(S,sidx)
        prev=np.r_[0.0,cl[:-1]]; pnl0=cl-prev; mr0=mn-prev
    else: pnl0=np.zeros(nD); mr0=np.zeros(nD)
    res=[]
    for z,a in OWN:
        pnl=pnl0+OZ[0]*(z/0.5)+OA[0]*(a/0.9); mr=mr0+OZ[1]*(z/0.5)+OA[1]*(a/0.9)
        cum=np.cumsum(pnl); dd=float((np.maximum.accumulate(np.r_[0.0,cum])[1:]-cum).max())
        r={'ubs':'+'.join('%s:%s'%x for x in spec),'zoe':z,'artu':a,'worst_loss':float(-mr.min()),'pnl_tot':float(pnl.sum()),'maxdd_close':dd}
        for mode,tag in ((0,'G'),(1,'GAP'),(2,'NOG')):
            s,d,g=simmode(pnl,mr,mode)
            v=valid; sv=s[v]; r[tag+'_pass']=int((sv==1).sum()); r[tag+'_fail']=int((sv<0).sum()); r[tag+'_open']=int((sv==0).sum()); r[tag+'_n']=int(v.sum())
            pd_=d[v][sv==1]
            r[tag+'_med']=float(np.median(pd_)) if len(pd_) else np.nan; r[tag+'_p90']=float(np.percentile(pd_,90)) if len(pd_) else np.nan
            if mode==0:
                r['gs_med']=float(np.median(g[v])); r['pass_all']=int((s==1).sum()); r['fail_all']=int((s<0).sum()); r['n_all']=len(s)
                r['med_all']=float(np.median(d[s==1])) if (s==1).any() else np.nan
        res.append(r)
    return res
def gen():
    seen=set()
    for k in range(0,5):
        for sub in itertools.combinations(LEGS,k):
            for pr in itertools.product(('PROP','MEDIO','ALTO'),repeat=k):
                t=tuple(zip(sub,pr)); seen.add(t); yield t
    EX=[(('Lory','PROP'),('DowCla','PROP'),('DowMax','MEDIO'),('Tommy','ALTO')),
        (('Lory','PROP'),('DowCla','PROP'),('Tommy','ALTO'),('Jack','PROP')),
        (('Lory','PROP'),('DowCla','PROP'),('Tommy','MEDIO'),('Jack','MEDIO'),('Artu','PROP')),
        (('Lory','PROP'),('DowCla','PROP'),('Tommy','MEDIO'),('Jack','MEDIO'))]
    for e in list(EX):
        for old,new in (('Lory','Nas'),('Lory','YenZoe')):
            EX.append(tuple((new if n==old else n,p) for n,p in e))
        EX.append(tuple(list(e)+[('Nas','PROP')]))
    for e in EX:
        if e not in seen: seen.add(e); yield e
def work(chunk): 
    out=[]
    for sp in chunk: out+=evalcombo(sp)
    return out
if __name__=='__main__':
    t0=time.time(); allc=list(gen()); print('combos',len(allc),flush=True)
    if len(sys.argv)>1: allc=allc[:int(sys.argv[1])]
    ch=[allc[i::200] for i in range(200)]
    R=[]
    with Pool(4) as p:
        for i,o in enumerate(p.imap_unordered(work,ch)):
            R+=o
            if i%20==0: print(i,len(R),round(time.time()-t0),flush=True)
    pd.DataFrame(R).to_csv(H+'res_bear2_%s.csv'%TAG,index=False); print('done',len(R),time.time()-t0)
