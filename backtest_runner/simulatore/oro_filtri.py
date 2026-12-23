import sys; sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
from oro_lat_common import *
rng=np.random.default_rng(20261223)
T=pd.read_pickle(W+'T.pkl'); er=pd.read_pickle(W+'er.pkl'); U=T[T.tipo=='UBS'].copy().sort_values('exit').reset_index(drop=True)
U['is_']=U.entry<'2024-01-01'
def st(d):
    r={}
    for nm,x in (('IS',d[d.is_]),('OOS',d[~d.is_])):
        v=x.sort_values('exit').net.values; r[nm]=(round(pf(v),3),len(v),round(v.sum()),round(maxdd(v)))
    return r
base=st(U); print('BASE gruppo 12 UBS',base)
# --- F1 ER minimo
res=[]
def ctrl(d,keep,nrep=1000):
    nrem=(~keep).sum(); out=[]
    for _ in range(nrep):
        k=np.ones(len(d),bool); k[rng.choice(len(d),nrem,replace=False)]=False
        out.append((pf(d[k&d.is_].net.values),pf(d[k&~d.is_].net.values)))
    return np.percentile([a for a,b in out],90),np.percentile([b for a,b in out],90)
def verdict(name,keep):
    k=U[keep]; s=st(k); b=base
    ok=(s['IS'][0]>=b['IS'][0]+0.05 and s['OOS'][0]>=b['OOS'][0]+0.05 and (s['IS'][2]+s['OOS'][2])>=0.7*(b['IS'][2]+b['OOS'][2]))
    c=ctrl(U,np.asarray(keep)); beat=(s['IS'][0]>c[0] and s['OOS'][0]>c[1])
    print('%-26s IS %s OOS %s | op tolte %.0f%% | netto %.0f%% | p90casuale IS %.2f OOS %.2f | utile=%s'%(name,s['IS'],s['OOS'],100*(1-keep.mean()),100*(s['IS'][2]+s['OOS'][2])/(b['IS'][2]+b['OOS'][2]),c[0],c[1],ok and beat))
    return ok and beat
for thr in (0.10,0.15,0.20,0.25): verdict('F1 ER20>=%.2f'%thr,(U.er>=thr).values)
# --- F2 stop dopo k perdite
def f2(k,days):
    keep=np.ones(len(U),bool)
    for leg,g in U.groupby('leg'):
        g=g.sort_values('entry'); cons=0; until=pd.Timestamp.min
        for i,r in g.iterrows():
            if r.entry<until: keep[i]=False; continue
            if r.net<0: cons+=1
            else: cons=0
            if cons>=k: until=r.exit+pd.Timedelta(days=days); cons=0
    return keep
for k in (3,4,5):
    for d in (1,5): verdict('F2 stop dopo %d perdite, %dg'%(k,d),f2(k,d))
# --- F3 ore peggiori in IS (ora server FTMO d'ingresso), max 3
U['h']=[to_ftmo(t).hour for t in U.entry]
hh=U[U.is_].groupby('h').net.agg(lambda v:(pf(v),len(v),v.sum())); 
rank=sorted([(h,v[0],v[1],v[2]) for h,v in hh.items() if v[1]>=60],key=lambda z:z[1])[:3]; print('ore peggiori IS (h,pf,n,net):',[(a,round(b,2),c,round(d)) for a,b,c,d in rank])
verdict('F3 niente ore %s'%[r[0] for r in rank],~U.h.isin([r[0] for r in rank]).values)
# --- regimi di dicembre
E=er.loc['2026-11-01':]; print('ER20 per giorno (ultimi):',E.round(2).tail(30).to_dict())
