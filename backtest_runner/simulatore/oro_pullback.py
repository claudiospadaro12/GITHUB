"""Pullback nel trend dell'oro H4. Criteri: report/ORO_PULLBACK_CRITERI_2026-11-30.md. Uso: /usr/bin/python3 -I oro_pullback.py"""
import numpy as np,pandas as pd
g=pd.read_pickle('/tmp/claude-0/gold_m1.pkl'); g=g[~((g.index.hour==0)&(g.index.minute==0)&(g.tickvol>2000))]
r=g[['open','high','low','close']].resample('4h').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
O,H,L,C=[r[k].values for k in('open','high','low','close')]; ix=r.index; n=len(C); yr=ix.year.values
pc=np.r_[C[0],C[:-1]]; tr=np.maximum(H-L,np.maximum(abs(H-pc),abs(L-pc))); atr=pd.Series(tr).ewm(alpha=1/14,adjust=False).mean().values
day=ix.normalize(); dd=pd.DataFrame({'c':C,'d':day}).groupby('d').c.last()
s50=dd.rolling(50).mean(); s200=dd.rolling(200).mean()
def prev(x): return x.shift(1).fillna(False).astype(bool).reindex(day).values.astype(bool)
REG={('L','Ra'):prev(dd>s50),('L','Rb'):prev((dd>s50)&(s50>s200)),('S','Ra'):prev(dd<s50),('S','Rb'):prev((dd<s50)&(s50<s200))}
COST=0.35; SWL=0.055; SWS=0.008; MAXB=30
def sim(i,side,st,m,cm=1.0):
    if i+1>=n or np.isnan(atr[i]): return None
    ent=O[i+1]; risk=st*atr[i]; stop=ent-side*risk; tp=ent+side*m*risk; sw=SWL if side==1 else SWS
    last=min(n-1,i+1+MAXB)
    for j in range(i+1,last+1):
        if j==i+1+MAXB: px=O[j]; k=j; break
        if side==1:
            if L[j]<=stop: px=min(O[j],stop); k=j; break
            if H[j]>=tp: px=max(O[j],tp) if O[j]>tp else tp; k=j; break
        else:
            if H[j]>=stop: px=max(O[j],stop); k=j; break
            if L[j]<=tp: px=min(O[j],tp) if O[j]<tp else tp; k=j; break
    else: return None
    days=(ix[k]-ix[i+1]).total_seconds()/86400
    return ((side*(px-ent))-cm*COST-sw*days/365*ent)/risk,k,yr[i+1]
def run(sig,side,st,m,cm=1.0):
    out=[]; end=-1
    for i in np.nonzero(sig)[0]:
        if i<=end: continue
        t=sim(i,side,st,m,cm)
        if t: out.append((t[2],t[0])); end=t[1]
    return pd.DataFrame(out,columns=['y','R'])
def pf(x): x=np.asarray(x); w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
def ema(E): return pd.Series(C).ewm(span=E,adjust=False).mean().values
HH=pd.Series(H).rolling(20).max().values; LL=pd.Series(L).rolling(20).min().values
def sig(kind,par,side,reg):
    s=np.zeros(n,bool); R=REG[(('L' if side==1 else 'S'),reg)]
    if kind=='T1':
        e=ema(par); e6=np.r_[np.full(6,np.nan),e[:-6]]
        if side==1: s=(L<=e)&(C>e)&(e>e6)
        else: s=(H>=e)&(C<e)&(e<e6)
    else:
        if side==1: d=np.r_[np.nan,(HH[:-1]-C[:-1])]/np.r_[np.nan,atr[:-1]]; s=(d>=par)&(C>O)&(C>pc)
        else: d=np.r_[np.nan,(C[:-1]-LL[:-1])]/np.r_[np.nan,atr[:-1]]; s=(d>=par)&(C<O)&(C<pc)
    s=np.nan_to_num(s.astype(float)).astype(bool)
    return s&R
SIGS=[('T1',21),('T1',50),('T2',2.0),('T2',3.0)]
rows=[]; TR={}
for side in(1,-1):
  for kind,par in SIGS:
    for reg in('Ra','Rb'):
      s=sig(kind,par,side,reg)
      for st in(1.5,2.5):
        for m in(2,3):
          t=run(s,side,st,m); t2=run(s,side,st,m,2.0)
          I=t[t.y<=2014].R; Oo=t[(t.y>=2015)&(t.y<=2022)].R; Hh=t[t.y>=2023].R; O2=t2[(t2.y>=2015)&(t2.y<=2022)].R
          ya=t.groupby('y').R.agg(['sum','count']); ya=ya[ya['count']>=3]
          rows.append(dict(side='long' if side==1 else 'short',sig=f'{kind}-{par:g}',reg=reg,stop=st,tp=m,nI=len(I),nO=len(Oo),nH=len(Hh),pfI=pf(I),pfO=pf(Oo),pfH=pf(Hh),pfO_c2=pf(O2),anni=(ya['sum']>0).mean() if len(ya) else np.nan))
          TR[(side,kind,par,reg,st,m)]=t
T=pd.DataFrame(rows)
T['cella']=(T.pfI>=1.3)&(T.pfO>=1.2)&(T.nI>=100)&(T.nO>=60)&(T.anni>=0.6)&(T.pfO_c2>=1.10)
cl=T.groupby(['side','sig']).agg(n_pass=('cella','sum'),pfI_med=('pfI','median'),pfO_med=('pfO','median'),pfH_med=('pfH','median'),nI_med=('nI','median')).reset_index()
cl['cluster_valido']=(cl.n_pass>=3)&(cl.pfI_med>=1.15)
pd.set_option('display.width',250); print(cl.round(2).to_string(index=False))
print('celle che passano:',int(T.cella.sum()),'| cluster validi:',int(cl.cluster_valido.sum()))
print(T[T.cella].round(2).to_string(index=False))
print('PF IS/OOS mediano per lato:',T.groupby('side')[['pfI','pfO','pfH']].median().round(2).to_dict())
T.to_csv('/home/user/GITHUB/report/ORO_PULLBACK_GRIGLIA_2026-11-30.csv',index=False)
import pickle; pickle.dump(TR,open('/tmp/claude-0/pullback_TR.pkl','wb'))
