import sys,glob,itertools,numpy as np,pandas as pd
def rd(f,sep):
    d=pd.read_csv(f,sep=sep); d.columns=[c.lower() for c in d.columns]; d['time']=pd.to_datetime(d['time'],format='%Y.%m.%d %H:%M'); return d.set_index('time')[['open','high','low','close']]
def load(name):
    if name in('NAS','SPX'):
        p='NASUSD' if name=='NAS' else 'SPXUSD'; d=pd.concat([rd(f,',') for f in sorted(glob.glob('/tmp/idx/%s_M1_*/*.csv'%p))]); sh=7
    elif name=='DOW':
        d=pd.concat([rd(f,';') for f in sorted(glob.glob('/tmp/claude-0/us30/*.csv'))]); sh=0
    else:
        d=pd.concat([rd(f,',') for f in sorted(glob.glob('/tmp/claude-0/dax/*.csv'))]); sh=7
        if name=='DAX': d=d[(d.index<'2020-06-14')|(d.index>='2023-12-04')]
        else: d=d[(d.index>='2020-06-16')&(d.index<'2023-12-02')]
    d=d[~d.index.duplicated()].sort_index(); d.index=d.index+pd.Timedelta(hours=sh); return d
class E:
    def __init__(s,d):
        s.O=d.open.values;s.H=d.high.values;s.L=d.low.values;s.C=d.close.values; day=d.index.normalize()
        ud,s.first=np.unique(day.values,return_index=True); s.nd=len(ud); s.last=np.r_[s.first[1:],len(d)]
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
    def cell(s,kind,filt,k,m,be,cost=0.0002,null=None):
        out=[]; H,L,C,O=s.H,s.L,s.C,s.O
        for i in range(70,s.nd-1):
            if s.wd[i]>=5 or np.isnan(s.atr[i-1]): continue
            if filt and not(s.rng[i-1]<0.8*s.atr[i-1]): continue
            hh,ll=s.levels(kind,i); a,e=s.first[i],s.last[i]; hi=H[a:e];lo=L[a:e]
            tb=np.argmax(hi>=hh) if (not np.isnan(hh) and (hi>=hh).any()) else -1
            ts=np.argmax(lo<=ll) if (not np.isnan(ll) and (lo<=ll).any()) else -1
            if tb<0 and ts<0: continue
            if tb>=0 and(ts<0 or tb<=ts): side=1;t=tb;px=hh
            else: side=-1;t=ts;px=ll
            if null is not None:
                if e-a<3: continue
                t=int(null.integers(0,e-a-1)); side=int(null.choice([-1,1])); px=C[a+t]
            else: px=max(px,O[a+t]) if side==1 else min(px,O[a+t])
            sl=k*s.atr[i-1]; slp=px-side*sl; tpp=px+side*m*sl; bep=px+side*sl; j0=a+t; h2=H[j0:e];l2=L[j0:e]
            if side==1: hs=np.nonzero(l2<=slp)[0];ht=np.nonzero(h2>=tpp)[0];hb=np.nonzero(h2>=bep)[0]
            else: hs=np.nonzero(h2>=slp)[0];ht=np.nonzero(l2<=tpp)[0];hb=np.nonzero(l2<=bep)[0]
            a1=hs[0] if len(hs) else 10**9;a2=ht[0] if len(ht) else 10**9;ex=None
            if be and len(hb) and hb[0]<min(a1,a2):
                ab=hb[0]; hs2=np.nonzero((l2[ab+1:]<=px) if side==1 else (h2[ab+1:]>=px))[0]; a1b=(ab+1+hs2[0]) if len(hs2) else 10**9
                if a1b<=a2 and a1b<10**9: ex=px
                elif a2<10**9: ex=tpp
            if ex is None:
                if a1<=a2 and a1<10**9: ex=slp
                elif a2<a1: ex=tpp
                else: ex=C[e-1]
            out.append((s.yr[i],side,(side*(ex-px)-cost*px)/sl))
        return pd.DataFrame(out,columns=['y','side','R'])
def pf(x): w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
CELLS=[(r.kind,r.filt,r.k,r.m,r.be) for r in pd.read_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_PLATEAU_NULL_2026-11-29.csv').itertuples()]
REF=('P3',1,1.0,3,0)
