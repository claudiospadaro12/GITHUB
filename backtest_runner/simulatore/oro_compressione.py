"""Compressione H1/H4 dell'oro. Criteri: report/ORO_COMPRESSIONE_CRITERI_2026-11-30.md. Uso: /usr/bin/python3 -I oro_compressione.py"""
import numpy as np,pandas as pd
g=pd.read_pickle('/tmp/claude-0/gold_m1.pkl'); g=g[~((g.index.hour==0)&(g.index.minute==0)&(g.tickvol>2000))]
ts=g.index.values; mO=g.open.values;mH=g.high.values;mL=g.low.values;mC=g.close.values
dday=g.groupby(g.index.normalize()).close.last(); sma50=dday.rolling(50).mean(); bull=(dday>sma50).shift(1)  # giorno d usa dati fino a d-1
COST=0.55
def pf(x): x=np.asarray(x); w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
def events(tf,K,q):
    r=g.resample(tf).agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
    H=r.high.values;L=r.low.values;C=r.close.values; pc=np.r_[C[0],C[:-1]]
    tr=np.maximum(H-L,np.maximum(abs(H-pc),abs(L-pc))); atr=pd.Series(tr).ewm(alpha=1/14,adjust=False).mean().values
    hh=pd.Series(H).rolling(K).max().values; ll=pd.Series(L).rolling(K).min().values
    ratio=pd.Series((hh-ll)/atr); thr=ratio.rolling(250).quantile(q).shift(1).values
    comp=(ratio.values<=thr)
    step=pd.Timedelta(tf); start=r.index+step
    i0=np.searchsorted(ts,start.values); i1=np.searchsorted(ts,(start+4*step).values); iend=step
    d=r.index.normalize(); b=bull.reindex(d).values
    idx=np.nonzero(comp)[0]
    return pd.DataFrame(dict(t=idx,i0=i0[idx],i1=i1[idx],hh=hh[idx],ll=ll[idx],atr=atr[idx],bull=b[idx],yr=r.index.year.values[idx])),step
def run(ev,step,m,trend,cm=1.0):
    out=[]; busy=-1; nb=int(step/pd.Timedelta('1min'))*12
    for e in ev.itertuples():
        if e.i0<=busy or e.i0>=len(ts)-1: continue
        hi=mH[e.i0:e.i1]; lo=mL[e.i0:e.i1]
        if len(hi)==0: continue
        allow_b=True; allow_s=True
        if trend:
            if np.isnan(e.bull): continue
            allow_b=bool(e.bull); allow_s=not bool(e.bull)
        tb=np.argmax(hi>=e.hh) if (allow_b and (hi>=e.hh).any()) else -1
        tsl=np.argmax(lo<=e.ll) if (allow_s and (lo<=e.ll).any()) else -1
        if tb<0 and tsl<0: continue
        risk=e.atr
        if tb>=0 and tb==tsl: out.append((e.yr,(-risk-cm*COST)/risk)); busy=e.i0+tb+1; continue
        if tb>=0 and (tsl<0 or tb<tsl): side=1; k=e.i0+tb; px=max(e.hh,mO[k])
        else: side=-1; k=e.i0+tsl; px=min(e.ll,mO[k])
        stop=px-side*risk; tp=px+side*m*risk; kend=min(k+nb,len(ts))
        h2=mH[k:kend]; l2=mL[k:kend]
        if side==1: hs=np.nonzero(l2<=stop)[0]; ht=np.nonzero(h2>=tp)[0]
        else: hs=np.nonzero(h2>=stop)[0]; ht=np.nonzero(l2<=tp)[0]
        a1=hs[0] if len(hs) else 10**9; a2=ht[0] if len(ht) else 10**9
        if a1<=a2 and a1<10**9: ex=stop; kx=k+a1
        elif a2<a1: ex=tp; kx=k+a2
        else: ex=mC[kend-1]; kx=kend-1
        busy=kx; out.append((e.yr,(side*(ex-px)-cm*COST)/risk))
    return pd.DataFrame(out,columns=['y','R'])
rows=[]
for tf in('1h','4h'):
  for K in(6,12):
    for q in(0.10,0.20):
      ev,step=events(tf,K,q)
      for m in(2,3):
        for trend in(0,1):
          t=run(ev,step,m,trend); t2=run(ev,step,m,trend,2.0)
          I=t[t.y<=2014].R; Oo=t[(t.y>=2015)&(t.y<=2022)].R; Hh=t[t.y>=2023].R; O2=t2[(t2.y>=2015)&(t2.y<=2022)].R
          ya=t.groupby('y').R.agg(['sum','count']); ya=ya[ya['count']>=3]
          rows.append(dict(tf=tf,K=K,q=q,tp=m,trend=trend,nI=len(I),nO=len(Oo),nH=len(Hh),pfI=pf(I),pfO=pf(Oo),pfH=pf(Hh),pfO_c2=pf(O2),anni=(ya['sum']>0).mean() if len(ya) else np.nan))
      print(tf,K,q,'fatto',flush=True)
T=pd.DataFrame(rows)
T['cella']=(T.pfI>=1.3)&(T.pfO>=1.2)&(T.nI>=100)&(T.nO>=60)&(T.anni>=0.6)&(T.pfO_c2>=1.10)
cl=T.groupby(['tf','trend']).agg(n_pass=('cella','sum'),pfI_med=('pfI','median'),pfO_med=('pfO','median'),pfH_med=('pfH','median'),nI_med=('nI','median')).reset_index()
cl['cluster_valido']=(cl.n_pass>=3)&(cl.pfI_med>=1.15)
pd.set_option('display.width',250); print(cl.round(2).to_string(index=False))
print('celle che passano:',int(T.cella.sum()),'| cluster validi:',int(cl.cluster_valido.sum()))
print(T[T.cella].round(2).to_string(index=False))
print('PF IS/OOS mediano per tf,trend:',T.groupby(['tf','trend'])[['pfI','pfO']].median().round(2).to_dict())
T.to_csv('/home/user/GITHUB/report/ORO_COMPRESSIONE_GRIGLIA_2026-11-30.csv',index=False)
