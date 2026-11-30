"""Lato SHORT di GoldenZoe. Criteri: report/GOLDENZOE_SHORT_CRITERI_2026-11-30.md. Uso: /usr/bin/python3 -I goldenzoe_short.py"""
import numpy as np,pandas as pd,datetime as dt
g=pd.read_pickle('/tmp/claude-0/gold_m1.pkl')
g=g[~((g.index.hour==0)&(g.index.minute==0)&(g.tickvol>2000))]
r=g[['open','high','low','close']].resample('4h').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
O,H,L,C=[r[k].values for k in('open','high','low','close')]; ix=r.index; n=len(C)
pc=np.r_[C[0],C[:-1]]; tr=np.maximum(H-L,np.maximum(abs(H-pc),abs(L-pc))); atr=pd.Series(tr).ewm(alpha=1/14,adjust=False).mean().values
# regime giornaliero (solo giorni chiusi)
day=ix.normalize(); dd=pd.DataFrame({'c':C,'d':day}).groupby('d').c.last()
s200=dd.rolling(200).mean(); s50=dd.rolling(50).mean()
R1d=(dd<s200); R2d=(R1d&(s50<s200)); 
R1d=R1d.shift(1).fillna(False).astype(bool); R2d=R2d.shift(1).fillna(False).astype(bool)   # il giorno d usa i dati fino a d-1
REG={'none':np.ones(n,bool),'R1':R1d.reindex(day).values.astype(bool),'R2':R2d.reindex(day).values.astype(bool)}
yr=ix.year.values; COST=0.35; SW=0.008
def sim(i,mi,ex,cmult=1.0):
    """short: segnale alla chiusura della barra i, ingresso all'apertura i+1. ex: ('trail',m) | ('tp',R) | ('time',nbar)"""
    if i+1>=n or np.isnan(atr[i]): return None
    ent=O[i+1]; risk=mi*atr[i]; stop=ent+risk; ext=ent
    tp=ent-ex[1]*risk if ex[0]=='tp' else None
    for j in range(i+1,n):
        if ex[0]=='time' and j>=i+1+ex[1]:
            px=O[j]; days=(ix[j]-ix[i+1]).total_seconds()/86400
            return ((ent-px)-cmult*COST-SW*days/365*ent)/risk, j, yr[i+1]
        if H[j]>=stop:
            px=max(O[j],stop); days=(ix[j]-ix[i+1]).total_seconds()/86400
            return ((ent-px)-cmult*COST-SW*days/365*ent)/risk, j, yr[i+1]
        if tp is not None and L[j]<=tp:
            px=min(O[j],tp); days=(ix[j]-ix[i+1]).total_seconds()/86400
            return ((ent-px)-cmult*COST-SW*days/365*ent)/risk, j, yr[i+1]
        if ex[0]=='trail': ext=min(ext,L[j]); stop=min(stop,ext+ex[1]*atr[j])
    return None
def run(sig,mi,ex,cmult=1.0):
    out=[]; pos_end=-1
    for i in np.nonzero(sig)[0]:
        if i<=pos_end: continue
        t=sim(i,mi,ex,cmult)
        if t: out.append((t[2],t[0])); pos_end=t[1]
    return pd.DataFrame(out,columns=['y','R'])
def pf(x): w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
LOW=lambda N: pd.Series(L).rolling(N).min().shift(1).values
def sigA(N,reg): return (C<LOW(N))&REG[reg]
EXS={'X1':('trail',1.5),'X2':('trail',2.5),'X3':('tp',2.0),'X4':('time',12)}
CELLS=[(N,reg,st,x) for x in EXS for reg in('none','R1','R2') for N in(8,12,20) for st in(1.5,2.5)]
res=[]; TR={}
for c in CELLS:
    N,reg,st,x=c; t=run(sigA(N,reg),st,EXS[x]); TR[c]=t
    I=t[t.y<=2014].R; O_=t[(t.y>=2015)&(t.y<=2022)].R; H_=t[t.y>=2023].R
    t2=run(sigA(N,reg),st,EXS[x],2.0); O2=t2[(t2.y>=2015)&(t2.y<=2022)].R
    ya=t.groupby('y').R.agg(['sum','count']); ya=ya[ya['count']>=3]
    res.append(dict(N=N,reg=reg,stop=st,ex=x,nI=len(I),nO=len(O_),nH=len(H_),pfI=pf(I),pfO=pf(O_),pfH=pf(H_),pfO_c2=pf(O2),anni=(ya['sum']>0).mean() if len(ya) else np.nan))
R=pd.DataFrame(res)
R['cella']=(R.pfI>=1.3)&(R.pfO>=1.2)&(R.nI>=60)&(R.nO>=40)&(R.anni>=0.6)&(R.pfO_c2>=1.10)
def plat(r):
    same=R[(R.ex==r.ex)&(R.reg==r.reg)&~((R.N==r.N)&(R.stop==r.stop))]; return same.pfI.min()
R['plateau_min']=R.apply(plat,axis=1)
cl=R.groupby(['ex','reg']).agg(n_pass=('cella','sum'),plateau=('plateau_min','min'),pfI_med=('pfI','median'),pfO_med=('pfO','median'),pfH_med=('pfH','median')).reset_index()
cl['cluster_valido']=(cl.n_pass>=3)&(cl.plateau>=1.15)
pd.set_option('display.width',250)
print(cl.round(2).to_string(index=False))
print('celle singole che passano:',int(R.cella.sum()),'| cluster validi:',int(cl.cluster_valido.sum()))
print(R[R.cella].round(2).to_string(index=False))
print('PF IS mediano per uscita:',R.groupby('ex').pfI.median().round(2).to_dict(),'| OOS:',R.groupby('ex').pfO.median().round(2).to_dict())
print('perdita media PF IS->OOS:',round((R.pfI-R.pfO).median(),2))
R.to_csv('/home/user/GITHUB/report/GOLDENZOE_SHORT_V2_GRIGLIA_2026-11-30.csv',index=False); cl.to_csv('/home/user/GITHUB/report/GOLDENZOE_SHORT_V2_CLUSTER_2026-11-30.csv',index=False)
