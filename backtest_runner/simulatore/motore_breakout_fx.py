"""Motore di GoldenArtu su barre H1, regola PESSIMISTA. Criteri: report/MOTORE_BREAKOUT_FOREX_CRITERI_2026-11-30.md
Uso: /usr/bin/python3 -I motore_breakout_fx.py"""
import sys,numpy as np,pandas as pd
from multiprocessing import Pool
PAIRS={'EURUSD':1.2,'GBPUSD':1.5,'USDJPY':1.5,'AUDUSD':1.5,'USDCAD':2.0,'USDCHF':2.0,'NZDUSD':2.2,'EURGBP':1.8,'EURJPY':2.2,'GBPJPY':3.5}
CELLS=[(r.kind,r.filt,r.k,r.m,r.be) for r in pd.read_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_PLATEAU_NULL_2026-11-29.csv').itertuples()]
REF=('P3',1,1.0,3,0)
def load(name):
    if name=='XAU':
        g=pd.read_pickle('/tmp/claude-0/gold_m1.pkl')
        g=g[~((g.index.hour==0)&(g.index.minute==0)&(g.tickvol>2000))]
        h=g[['open','high','low','close']].resample('1h').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
        return h,h.index.normalize(),0.35
    d=pd.read_csv('/tmp/claude-0/fxh1/ABTG_H1_%s.csv'%name,sep=';'); d['t']=pd.to_datetime(d['date'],format='%Y.%m.%d %H:%M')
    d=d[d.t>='2005-01-01'].drop_duplicates('t').set_index('t').sort_index()[['open','high','low','close']]
    ny=d.index.tz_localize('Etc/GMT-1').tz_convert('America/New_York').tz_localize(None)
    key=(ny+pd.Timedelta(hours=7)).normalize()
    pip=0.01 if name.endswith('JPY') else 0.0001
    return d,pd.DatetimeIndex(key),PAIRS[name]*pip
class E:
    def __init__(s,d,key):
        s.O=d.open.values;s.H=d.high.values;s.L=d.low.values;s.C=d.close.values
        ud,s.first=np.unique(key.values,return_index=True); s.nd=len(ud); s.last=np.r_[s.first[1:],len(d)]
        s.dh=np.array([s.H[a:b].max() for a,b in zip(s.first,s.last)]);s.dl=np.array([s.L[a:b].min() for a,b in zip(s.first,s.last)]);s.dc=np.array([s.C[b-1] for b in s.last])
        pc=np.r_[s.dc[0],s.dc[:-1]]; tr=np.maximum(s.dh-s.dl,np.maximum(abs(s.dh-pc),abs(s.dl-pc))); s.atr=pd.Series(tr).rolling(14).mean().values; s.rng=s.dh-s.dl
        s.yr=pd.DatetimeIndex(ud).year.values; s.wd=pd.DatetimeIndex(ud).day_of_week.values
        s.PV={k:s.pivots(k) for k in(2,3)}
    def pivots(s,k):
        ph=np.full(s.nd,np.nan);pl=np.full(s.nd,np.nan)
        for j in range(k,s.nd-k):
            if s.dh[j]>s.dh[j-k:j].max() and s.dh[j]>s.dh[j+1:j+k+1].max(): ph[j+k]=s.dh[j]
            if s.dl[j]<s.dl[j-k:j].min() and s.dl[j]<s.dl[j+1:j+k+1].min(): pl[j+k]=s.dl[j]
        return ph,pl
    def lastp(s,a,i):
        v=a[max(0,i-60):i]; v=v[~np.isnan(v)]; return v[-1] if len(v) else np.nan
    def levels(s,kind,i):
        if kind in('N10','N20'): N=int(kind[1:]); return s.dh[i-N:i].max(),s.dl[i-N:i].min()
        ph,pl=s.PV[int(kind[1])]; hh=s.lastp(ph,i); ll=s.lastp(pl,i)
        if not np.isnan(hh) and hh<=s.dc[i-1]: hh=np.nan
        if not np.isnan(ll) and ll>=s.dc[i-1]: ll=np.nan
        return hh,ll
    def cell(s,kind,filt,k,m,be,cost,null=None):
        out=[]; H,L,C,O=s.H,s.L,s.C,s.O
        for i in range(70,s.nd-1):
            if s.wd[i]>=5 or np.isnan(s.atr[i-1]): continue
            if filt and not(s.rng[i-1]<0.8*s.atr[i-1]): continue
            hh,ll=s.levels(kind,i); a,e=s.first[i],s.last[i]; hi=H[a:e];lo=L[a:e]
            sl=k*s.atr[i-1]
            if null is None:
                tb=np.argmax(hi>=hh) if (not np.isnan(hh) and (hi>=hh).any()) else -1
                ts=np.argmax(lo<=ll) if (not np.isnan(ll) and (lo<=ll).any()) else -1
                if tb<0 and ts<0: continue
                if tb>=0 and tb==ts: out.append((s.yr[i],0,(-sl-cost)/sl)); continue   # ambiguo: perdita pessimista
                if tb>=0 and(ts<0 or tb<ts): side=1;t=tb;px=max(hh,O[a+tb])
                else: side=-1;t=ts;px=min(ll,O[a+ts])
            else:
                if e-a<3: continue
                t=int(null.integers(0,e-a-1)); side=int(null.choice([-1,1])); px=O[a+t]
            slp=px-side*sl; tpp=px+side*m*sl; bep=px+side*sl; j0=a+t; h2=H[j0:e];l2=L[j0:e]
            if side==1: hs=np.nonzero(l2<=slp)[0];ht=np.nonzero(h2[1:]>=tpp)[0]+1;hb=np.nonzero(h2[1:]>=bep)[0]+1
            else: hs=np.nonzero(h2>=slp)[0];ht=np.nonzero(l2[1:]<=tpp)[0]+1;hb=np.nonzero(l2[1:]<=bep)[0]+1
            a1=hs[0] if len(hs) else 10**9;a2=ht[0] if len(ht) else 10**9;ex=None
            if be and len(hb) and hb[0]<min(a1,a2):
                ab=hb[0]; hs2=np.nonzero((l2[ab:]<=px) if side==1 else (h2[ab:]>=px))[0]; a1b=(ab+hs2[0]) if len(hs2) else 10**9
                if a1b<=a2 and a1b<10**9: ex=px
                elif a2<10**9: ex=tpp
            if ex is None:
                if a1<=a2 and a1<10**9: ex=slp
                elif a2<a1: ex=tpp
                else: ex=C[e-1]
            out.append((s.yr[i],side,(side*(ex-px)-cost)/sl))
        return pd.DataFrame(out,columns=['y','side','R'])
def pf(x): w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
def job(n):
    d,key,cost=load(n); e=E(d,key); rows=[]
    for c in CELLS:
        r=e.cell(*c,cost=cost); r0=e.cell(*c,cost=0.0); r2=e.cell(*c,cost=2*cost)
        rows.append(dict(m=n,cell=str(c),n=len(r),pf=pf(r.R),pf0=pf(r0.R),pf2=pf(r2.R),ann=(r.groupby('y').R.sum()>0).mean(),ref=(c==REF)))
    rr=e.cell(*REF,cost=cost); real=pf(rr.R); rng=np.random.default_rng(11)
    nl=[pf(e.cell(*REF,cost=cost,null=rng).R) for _ in range(100)]
    per=lambda a,b:(pf(rr[(rr.y>=a)&(rr.y<=b)].R),int(((rr.y>=a)&(rr.y<=b)).sum()))
    return n,rows,real,(np.array(nl)<real).mean()*100,np.nanmedian(nl),per(2005,2014),per(2015,2022),per(2023,2026),rr
if __name__=='__main__':
    names=['XAU']+list(PAIRS)
    with Pool(4) as p: out=p.map(job,names)
    allr=[];L=[]
    for n,rows,real,rk,nm,i,o,h,rr in out:
        R=pd.DataFrame(rows); allr.append(R); ref=R[R.ref].iloc[0]
        ok=(ref.pf>=1.20)&(ref.n>=100)&(ref.ann>=0.6)&(rk>=95)&(R.pf.median()>=1.10)
        L.append('%-6s REF n %4d PF %.2f (IS %.2f/%d OOS %.2f/%d 23-26 %.2f/%d) costo0 %.2f x2 %.2f anni+ %.0f%% rango %.0f (null %.2f) | 45 celle: PF med %.2f, >=1,15: %d, >1: %d | PASSA %s'%(n,ref.n,ref.pf,i[0],i[1],o[0],o[1],h[0],h[1],ref.pf0,ref.pf2,100*ref.ann,rk,nm,R.pf.median(),(R.pf>=1.15).sum(),(R.pf>1).sum(),'SI' if ok else 'no'))
    print('\n'.join(L)); open('/tmp/claude-0/fxbrk/out.txt','w').write('\n'.join(L))
    pd.concat(allr).to_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_FOREX_GRIGLIA_2026-11-30.csv',index=False)
