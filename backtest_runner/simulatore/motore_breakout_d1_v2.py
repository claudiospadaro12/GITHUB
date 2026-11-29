import sys,itertools,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
from universal_scalper_all import load_m1
d=load_m1(['/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_*.csv'],';')
if 'tickvol' in d: d=d[~((d.index.hour==0)&(d.index.minute==0)&(d.tickvol>2000))]
O=d['open'].values;H=d['high'].values;L=d['low'].values;C=d['close'].values;ix=d.index
day=ix.normalize(); ud,first=np.unique(day.values,return_index=True); UD=ud; nd=len(ud); last=np.r_[first[1:],len(d)]
dh=np.array([H[first[i]:last[i]].max() for i in range(nd)]);dl=np.array([L[first[i]:last[i]].min() for i in range(nd)]);dc=np.array([C[last[i]-1] for i in range(nd)])
pc=np.r_[dc[0],dc[:-1]]; tr=np.maximum(dh-dl,np.maximum(abs(dh-pc),abs(dl-pc))); atr=pd.Series(tr).rolling(14).mean().values; rng_=dh-dl
yr=pd.DatetimeIndex(ud).year.values; wd=pd.DatetimeIndex(ud).day_of_week.values
def pivots(s):
    ph=np.full(nd,np.nan); pl=np.full(nd,np.nan)   # pivot j confermato al giorno j+s
    for j in range(s,nd-s):
        if dh[j]>dh[j-s:j].max() and dh[j]>dh[j+1:j+s+1].max(): ph[j+s]=dh[j]
        if dl[j]<dl[j-s:j].min() and dl[j]<dl[j+1:j+s+1].min(): pl[j+s]=dl[j]
    return ph,pl
PV={s:pivots(s) for s in (2,3)}
def lastpivot(arr,i,M=60):
    seg=arr[max(0,i-M):i]  # confermati entro ieri
    v=seg[~np.isnan(seg)]
    return v[-1] if len(v) else np.nan
def levels(kind,i):
    a=atr[i-1]
    if kind in ('N10','N20'):
        N=int(kind[1:]); return dh[i-N:i].max(),dl[i-N:i].min()
    s=int(kind[1]); ph,pl=PV[s]; hh=lastpivot(ph,i); ll=lastpivot(pl,i)
    if not np.isnan(hh) and hh<=dc[i-1]: hh=np.nan
    if not np.isnan(ll) and ll>=dc[i-1]: ll=np.nan
    return hh,ll
def cell(kind,filt,k,m,be,null=None):
    out=[]
    for i in range(70,nd-1):
        if wd[i]>=5 or np.isnan(atr[i-1]): continue
        if filt and not (rng_[i-1]<0.8*atr[i-1]): continue
        hh,ll=levels(kind,i)
        s,e=first[i],last[i]; hi=H[s:e]; lo=L[s:e]
        tb=np.argmax(hi>=hh) if (not np.isnan(hh) and (hi>=hh).any()) else -1
        ts=np.argmax(lo<=ll) if (not np.isnan(ll) and (lo<=ll).any()) else -1
        if tb<0 and ts<0: continue
        if tb>=0 and (ts<0 or tb<=ts): side=1; t=tb; px=hh
        else: side=-1; t=ts; px=ll
        if null is not None: t=int(null.integers(0,e-s-1)); side=int(null.choice([-1,1])); px=C[s+t]
        if t<0: continue
        if GAPFIX and null is None: px=max(px,O[s+t]) if side==1 else min(px,O[s+t])
        entry_min=t; sl=k*atr[i-1]; slp=px-side*sl; tpp=px+side*m*sl; bep=px+side*sl; j0=s+t; endi=e
        h2=H[j0:endi]; l2=L[j0:endi]
        if side==1: hs=np.nonzero(l2<=slp)[0]; ht=np.nonzero(h2>=tpp)[0]; hb=np.nonzero(h2>=bep)[0]
        else: hs=np.nonzero(h2>=slp)[0]; ht=np.nonzero(l2<=tpp)[0]; hb=np.nonzero(l2<=bep)[0]
        a1=hs[0] if len(hs) else 10**9; a2=ht[0] if len(ht) else 10**9; ex=None
        if be and len(hb) and hb[0]<min(a1,a2):
            ab=hb[0]
            hs2=np.nonzero((l2[ab+1:]<=px) if side==1 else (h2[ab+1:]>=px))[0]
            a1b=(ab+1+hs2[0]) if len(hs2) else 10**9
            if a1b<=a2 and a1b<10**9: ex=px
            elif a2<10**9: ex=tpp
        if ex is None:
            if a1<=a2 and a1<10**9: ex=slp
            elif a2<a1: ex=tpp
            else: ex=C[endi-1]
        out.append((yr[i],side,entry_min,UD[i],(side*(ex-px)-COST)/sl))
    return pd.DataFrame(out,columns=["y","side","t","d","R"])
COST=0.35
GAPFIX=False
def pf(x): w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
if __name__=='__main__':
    res=[]
    for kind,filt,k,m,be in itertools.product(('N10','N20','P2','P3'),(0,1),(0.5,1.0),(2,3),(0,1)):
        r=cell(kind,filt,k,m,be); I=r[r.y<=2014].R; O=r[(r.y>=2015)&(r.y<=2022)].R; ya=r.groupby('y').R.sum()
        res.append(dict(kind=kind,filt=filt,k=k,m=m,be=be,nI=len(I),nO=len(O),pfI=pf(I),pfO=pf(O),anni=(ya>0).mean()))
    R=pd.DataFrame(res); R.to_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_V2_GRIGLIA_2026-11-29.csv',index=False)
    R['pass']=(R.pfI>=1.3)&(R.pfO>=1.2)&(R.nI>=100)&(R.nO>=100)&(R.anni>=0.6)
    print(R.sort_values('pfI',ascending=False).head(8).round(2).to_string())
    print('celle',len(R),'passano IS+OOS:',int(R['pass'].sum()),'| PF IS mediano %.2f OOS %.2f'%(R.pfI.median(),R.pfO.median()))
    print('filtro: PF IS mediano senza %.2f con %.2f | BE: senza %.2f con %.2f'%(R[R.filt==0].pfI.median(),R[R.filt==1].pfI.median(),R[R.be==0].pfI.median(),R[R.be==1].pfI.median()))
    print(R.groupby('kind')[['pfI','pfO','nI']].median().round(2).to_string())
