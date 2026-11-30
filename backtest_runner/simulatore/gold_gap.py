"""Gap di riapertura dell'oro. Criteri: report/GOLDEN_GAP_CRITERI_2026-11-30.md. Uso: /usr/bin/python3 -I gold_gap.py"""
import numpy as np,pandas as pd
g=pd.read_pickle('/tmp/claude-0/gold_m1.pkl'); g=g[~((g.index.hour==0)&(g.index.minute==0)&(g.tickvol>2000))]
ts=g.index; O=g.open.values;H=g.high.values;L=g.low.values;C=g.close.values; spr=g.spread.values
dday=g.groupby(ts.normalize()).agg(h=('high','max'),l=('low','min'),c=('close','last'))
pc=dday.c.shift(1); tr=pd.concat([dday.h-dday.l,(dday.h-pc).abs(),(dday.l-pc).abs()],axis=1).max(axis=1); atr=tr.rolling(14).mean().shift(1)
dt=np.diff(ts.values).astype('timedelta64[m]').astype(int); k=np.nonzero(dt>30)[0]+1
EV=[]
for i in k:
    t=ts[i]; gap=dt[i-1]; a=atr.get(t.normalize(),np.nan)
    if np.isnan(a): continue
    kind='W' if gap>=36*60 else ('D' if (gap<=5*60 and t.hour in (1,2) and ts[i-1].hour in (23,0)) else None)
    if not kind: continue
    j4=np.searchsorted(ts.values,(t+pd.Timedelta(hours=4)).to_datetime64(),side='right'); j24=np.searchsorted(ts.values,(t+pd.Timedelta(hours=24)).to_datetime64(),side='right')
    EV.append(dict(kind=kind,i=i,y=t.year,a=a,gap=O[i]-C[i-1],j4=j4,j24=j24,spr=spr[i]))
E=pd.DataFrame(EV)
COST=0.80
def trade(e,side,s,ex,cm=1.0):
    i=e.i; ent=O[i]; risk=s*e.a; stop=ent-side*risk; j1=e.j4 if ex=='E1' else e.j24
    lo=L[i:j1]; hi=H[i:j1]
    hs=np.nonzero(lo<=stop)[0] if side==1 else np.nonzero(hi>=stop)[0]
    a1=hs[0] if len(hs) else 10**9; a2=10**9
    if ex=='E3':
        tp=ent+side*abs(e.gap)
        ht=np.nonzero(hi>=tp)[0] if side==1 else np.nonzero(lo<=tp)[0]
        a2=ht[0] if len(ht) else 10**9
    if a1<=a2 and a1<10**9: px=stop
    elif a2<a1: px=tp
    else: px=C[j1-1]
    return (side*(px-ent)-cm*COST)/risk
def pf(x): x=np.asarray(x); w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
THR={'W':(0.15,0.25,0.40),'D':(0.07,0.10,0.14)}
rows=[];TR={}
for fam in('W','D'):
  for thr in THR[fam]:
    ev=E[(E.kind==fam)&(E.gap.abs()/E.a>=thr)]
    for dr in('fade','cont'):
      for s in(0.5,1.0):
        for ex in('E1','E2','E3'):
          sides=[(-np.sign(e.gap) if dr=='fade' else np.sign(e.gap)) for e in ev.itertuples()]
          R=np.array([trade(e,int(sd),s,ex) for e,sd in zip(ev.itertuples(),sides)]); R2=np.array([trade(e,int(sd),s,ex,2.0) for e,sd in zip(ev.itertuples(),sides)])
          y=ev.y.values; I=R[y<=2014]; Oo=R[(y>=2015)&(y<=2022)]; Hh=R[y>=2023]; O2=R2[(y>=2015)&(y<=2022)]
          ya=pd.DataFrame({'y':y,'R':R}).groupby('y').R.agg(['sum','count']); ya=ya[ya['count']>=3]
          rows.append(dict(fam=fam,thr=thr,dir=dr,stop=s,ex=ex,nI=len(I),nO=len(Oo),nH=len(Hh),pfI=pf(I),pfO=pf(Oo),pfH=pf(Hh),pfO_c2=pf(O2),anni=(ya['sum']>0).mean() if len(ya) else np.nan))
          TR[(fam,thr,dr,s,ex)]=(ev.index.values,R,sides)
T=pd.DataFrame(rows)
T['cella']=(T.pfI>=1.3)&(T.pfO>=1.2)&(T.nI>=50)&(T.nO>=30)&(T.anni>=0.6)&(T.pfO_c2>=1.10)
cl=T.groupby(['fam','dir','ex']).agg(n_pass=('cella','sum'),pfI_med=('pfI','median'),pfO_med=('pfO','median'),pfH_med=('pfH','median'),nI_med=('nI','median')).reset_index()
cl['cluster_valido']=cl.n_pass>=3
pd.set_option('display.width',250); print(cl.round(2).to_string(index=False))
print('celle che passano:',int(T.cella.sum()),'| cluster validi:',int(cl.cluster_valido.sum()))
print(T[T.cella].round(2).to_string(index=False))
print('PF IS mediano per fam/dir:',T.groupby(['fam','dir']).pfI.median().round(2).to_dict()); print('PF OOS:',T.groupby(['fam','dir']).pfO.median().round(2).to_dict())
print('spread mediano alla riapertura (punti):',E.groupby('kind').spr.median().to_dict())
T.to_csv('/home/user/GITHUB/report/GOLDEN_GAP_GRIGLIA_2026-11-30.csv',index=False); cl.to_csv('/home/user/GITHUB/report/GOLDEN_GAP_CLUSTER_2026-11-30.csv',index=False)
