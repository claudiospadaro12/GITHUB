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
def sim(i,mi=3.0,mt=3.0):
    """short: segnale alla chiusura della barra i, ingresso all'apertura i+1. Ritorna (R, barra_uscita, anno) o None."""
    if i+1>=n or np.isnan(atr[i]): return None
    ent=O[i+1]; risk=mi*atr[i]; stop=ent+risk; ext=ent
    for j in range(i+1,n):
        if H[j]>=stop:
            px=max(O[j],stop); days=(ix[j]-ix[i+1]).total_seconds()/86400
            return ((ent-px)-COST-SW*days/365*ent)/risk, j, yr[i+1]
        ext=min(ext,L[j]); stop=min(stop,ext+mt*atr[j])
    return None
def run(sig):
    out=[]; pos_end=-1
    for i in np.nonzero(sig)[0]:
        if i<=pos_end: continue
        t=sim(i)
        if t: out.append((t[2],t[0])); pos_end=t[1]
    return pd.DataFrame(out,columns=['y','R'])
def pf(x): w=x[x>0].sum();l=-x[x<0].sum(); return w/l if l>0 else np.nan
LOW=lambda N: pd.Series(L).rolling(N).min().shift(1).values
def sigA(N,reg): return (C<LOW(N))&REG[reg]
def sigB(k,reg):
    rg=H-L; rg_prev=np.r_[np.nan,atr[:-1]]
    return (rg>=k*rg_prev)&(C<=L+0.25*rg)&(C<pc)&REG[reg]
CELLS=[('A',N,reg) for reg in('none','R1','R2') for N in(20,55)]+[('B',k,reg) for reg in('none','R1','R2') for k in(1.5,2.0)]
def sg(c): return sigA(c[1],c[2]) if c[0]=='A' else sigB(c[1],c[2])
res=[]; TR={}
for c in CELLS:
    t=run(sg(c)); TR[c]=t
    I=t[t.y<=2014].R; O_=t[(t.y>=2015)&(t.y<=2022)].R; H_=t[t.y>=2023].R
    ya=t.groupby('y').R.agg(['sum','count']); ya=ya[ya['count']>=3]
    res.append(dict(cell=c,nI=len(I),nO=len(O_),nH=len(H_),pfI=pf(I),pfO=pf(O_),pfH=pf(H_),pf_all=pf(t.R),anni=(ya['sum']>0).mean() if len(ya) else np.nan))
R=pd.DataFrame(res)
def pl(c):
    same=[x for x in CELLS if x[0]==c[0] and x[2]==c[2] and x!=c]; return np.nanmin([R[R.cell==x].pfI.iloc[0] for x in same]) if same else np.nan
R['plateau_min_pfI']=[pl(c) for c in R.cell]
R['passa']=(R.pfI>=1.3)&(R.pfO>=1.2)&(R.nI>=60)&(R.nO>=40)&(R.anni>=0.6)&(R.plateau_min_pfI>=1.15)
rng=np.random.default_rng(5); nul=[]
for c in CELLS:
    base=sg(c); idx=np.nonzero(REG[c[2]])[0]; k=int(len(TR[c])); pfs=[]
    if k<5: nul.append(np.nan); continue
    real=pf(TR[c].R)
    for _ in range(100):
        st=np.sort(rng.choice(idx,size=min(len(idx),k*2),replace=False)); sig=np.zeros(n,bool); sig[st]=True
        t=run(sig); t=t.iloc[:k]; pfs.append(pf(t.R))
    nul.append((np.array(pfs)<real).mean()*100)
R['rango_casuale']=nul
pd.set_option('display.width',250); print(R.round(2).to_string(index=False))
R.to_csv('/home/user/GITHUB/report/GOLDENZOE_SHORT_GRIGLIA_2026-11-30.csv',index=False)
print('celle che passano IS+OOS+plateau:',int(R.passa.sum()))
