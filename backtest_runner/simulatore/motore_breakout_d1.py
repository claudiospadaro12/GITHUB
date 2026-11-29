import sys,glob,itertools,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
from universal_scalper_all import load_m1
d=load_m1(['/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_*.csv'],';')
d=d[~((d.index.hour==0)&(d.index.minute==0)&(d.get('tickvol',pd.Series(0,index=d.index))>2000))] if 'tickvol' in d else d
H=d['high'].values;L=d['low'].values;C=d['close'].values;O=d['open'].values;ix=d.index
day=ix.normalize(); ud,first=np.unique(day.values,return_index=True); nd=len(ud); last=np.r_[first[1:],len(d)]
dh=np.array([H[first[i]:last[i]].max() for i in range(nd)]);dl=np.array([L[first[i]:last[i]].min() for i in range(nd)]);dc=np.array([C[last[i]-1] for i in range(nd)]);
pc=np.r_[dc[0],dc[:-1]]; tr=np.maximum(dh-dl,np.maximum(abs(dh-pc),abs(dl-pc))); atr=pd.Series(tr).rolling(14).mean().values
yr=pd.DatetimeIndex(ud).year.values; wd=pd.DatetimeIndex(ud).dayofweek.values
print('giorni',nd,'minuti',len(d),flush=True)
def cell(N,off,k,m,hold,rng=None):
    out=[]
    for i in range(max(N,15),nd-3):
        if wd[i]>=5 or np.isnan(atr[i-1]): continue
        a=atr[i-1]; hh=dh[i-N:i].max()+off*a; ll=dl[i-N:i].min()-off*a
        s,e=first[i],last[i]; hi=H[s:e]; lo=L[s:e]
        tb=np.argmax(hi>=hh) if (hi>=hh).any() else -1; ts=np.argmax(lo<=ll) if (lo<=ll).any() else -1
        if tb<0 and ts<0: continue
        if tb>=0 and (ts<0 or tb<=ts): side=1; t=tb; px=hh
        else: side=-1; t=ts; px=ll
        if rng is not None: side=rng.choice([-1,1]); px=(hh if side==1 else ll)
        sl=k*a; tp=m*sl; slp=px-side*sl; tpp=px+side*tp; endi=last[min(i+(2 if hold else 0),nd-1)]
        j0=s+t; h2=H[j0:endi]; l2=L[j0:endi]
        if side==1: hs=np.nonzero(l2<=slp)[0]; ht=np.nonzero(h2>=tpp)[0]
        else: hs=np.nonzero(h2>=slp)[0]; ht=np.nonzero(l2<=tpp)[0]
        a1=hs[0] if len(hs) else 10**9; a2=ht[0] if len(ht) else 10**9
        if a1<=a2 and a1<10**9: ex=slp; jx=j0+a1
        elif a2<a1: ex=tpp; jx=j0+a2
        else: ex=C[endi-1]; jx=endi-1
        pnl=side*(ex-px); days=max((ix[jx].normalize()-ix[j0].normalize()).days,0)
        cost=0.35+px*(0.056 if side==1 else 0.004)/365*days
        out.append((yr[i],(pnl-cost)/sl))
    return pd.DataFrame(out,columns=['y','R'])
def pf(x): w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
res=[]
for N,off,k,m,h in itertools.product((10,20,40),(0,0.1),(0.5,1.0,1.5),(1,2,3),(0,1)):
    r=cell(N,off,k,m,h); I=r[r.y<=2014].R;O_=r[(r.y>=2015)&(r.y<=2022)].R; ya=r.groupby('y').R.sum()
    res.append(dict(N=N,off=off,k=k,m=m,h=h,nI=len(I),nO=len(O_),pfI=pf(I),pfO=pf(O_),anni=(ya>0).mean()))
R=pd.DataFrame(res); R.to_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_D1_GRIGLIA_2026-11-29.csv',index=False)
R['pass']=(R.pfI>=1.3)&(R.pfO>=1.2)&(R.nI>=100)&(R.nO>=100)&(R.anni>=0.6)
print(R.sort_values('pfI',ascending=False).head(8).round(2).to_string()); print('celle',len(R),'passano IS+OOS:',int(R['pass'].sum()),'| PF IS mediano %.2f OOS %.2f'%(R.pfI.median(),R.pfO.median()),'| H0 PF IS mediano %.2f vs H3 %.2f'%(R[R.h==0].pfI.median(),R[R.h==1].pfI.median()))
