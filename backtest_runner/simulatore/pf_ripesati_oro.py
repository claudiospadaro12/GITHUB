#!/usr/bin/env python3
"""PF per anno ripesati (swap 5,5%, costo 0,35) di GoldenZoe V2/V0, GoldichiClau v3.10 e GoldenArtu P3. Criteri: report/ALLINEA_PF_RIPESATI_CRITERI_2026-12-21.md"""
import sys,os,numpy as np,pandas as pd,io,contextlib
sys.path.insert(0,'/tmp/claude-0/stubs'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); sys.path.insert(0,'/home/user/GITHUB/ea_factory')
H1='/tmp/claude-0/h1/ABTG_H1_XAUUSD.csv'
def pf(x):
    x=np.asarray(x,float); g=x[x>0].sum(); l=-x[x<0].sum(); return g/l if l>0 else np.nan
# --- Zoe
src=open('/home/user/GITHUB/backtest_runner/simulatore/goldenzoe_venerdi.py').read().split('def stat')[0]
sys.argv=['x',H1,'o']; g={}; exec(src,g)
res={}
for nome,mode in (('Zoe_V2',2),('Zoe_V0',0)):
    x=g['run'](mode); res[nome]=pd.DataFrame({'y':pd.to_datetime(x.a).dt.year,'R':x.net})
# --- Goldichi
import fastsim as F, gold_ichimoku_tk as G, ichimoku_venerdi as IV
d,m=F.carica_mercato('XAUUSD'); S=G.segnali(d)
with contextlib.redirect_stdout(io.StringIO()): t=IV.simula(d,S,fri=True)
res['Goldichi_v310']=pd.DataFrame({'y':t.ts_open.dt.year,'R':t.Rn})
# --- Artu
import motore_breakout_d1_v2 as M
M.GAPFIX=True
out=[]; kind,filt,k,mm=('P3',1,1.0,3)
for i in range(70,M.nd-1):
    if M.wd[i]>=5 or np.isnan(M.atr[i-1]): continue
    if filt and not (M.rng_[i-1]<0.8*M.atr[i-1]): continue
    hh,ll=M.levels(kind,i); s,e=M.first[i],M.last[i]; hi=M.H[s:e]; lo=M.L[s:e]
    tb=np.argmax(hi>=hh) if (not np.isnan(hh) and (hi>=hh).any()) else -1
    ts=np.argmax(lo<=ll) if (not np.isnan(ll) and (lo<=ll).any()) else -1
    if tb<0 and ts<0: continue
    if tb>=0 and (ts<0 or tb<=ts): side=1; tt=tb; px=hh
    else: side=-1; tt=ts; px=ll
    px=max(px,M.O[s+tt]) if side==1 else min(px,M.O[s+tt])
    sl=k*M.atr[i-1]; slp=px-side*sl; tpp=px+side*mm*sl; j0=s+tt
    h2=M.H[j0:e]; l2=M.L[j0:e]
    if side==1: hs=np.nonzero(l2<=slp)[0]; ht=np.nonzero(h2>=tpp)[0]
    else: hs=np.nonzero(h2>=slp)[0]; ht=np.nonzero(l2<=tpp)[0]
    a1=hs[0] if len(hs) else 10**9; a2=ht[0] if len(ht) else 10**9
    if a1<=a2 and a1<10**9: ex=slp
    elif a2<a1: ex=tpp
    else: ex=M.C[e-1]
    out.append((pd.Timestamp(M.UD[i]).year,(side*(ex-px)-M.COST)/sl))
res['Artu_P3']=pd.DataFrame(out,columns=['y','R'])
rg=pd.read_csv('/home/user/GITHUB/report/ALLINEA_ORO_RENDIMENTI_ANNUI_2026-12-21.csv',sep=';'); rg=rg[rg.rend.notna()]
def reg(y):
    r=rg[rg.anno==y].rend
    if not len(r) or y>=2026: return None
    r=float(r.iloc[0]); return 'rialzo' if r>=10 else ('ribasso' if r<=-10 else 'laterale')
rows=[]
for nome,x in res.items():
    x=x[(x.y>=2004)&(x.y<=2026)].copy(); x['reg']=x.y.map(reg)
    for y,a in x.groupby('y'): rows.append((nome,y,reg(y),len(a),round(pf(a.R),2),round(a.R.sum(),2)))
Y=pd.DataFrame(rows,columns=['ea','anno','regime','n','pf','Rnet']); Y.to_csv('/home/user/GITHUB/report/ALLINEA_PF_RIPESATI_PER_ANNO_2026-12-21.csv',sep=';',index=False)
L=[]
for nome,x in res.items():
    x=x[(x.y>=2004)&(x.y<=2026)].copy(); x['reg']=x.y.map(reg)
    L.append('## %s: %d operazioni, PF totale %.2f, R netto %.1f, anni positivi %d/%d'%(nome,len(x),pf(x.R),x.R.sum(),(x.groupby('y').R.sum()>0).sum(),x.y.nunique()))
    for r in ('rialzo','laterale','ribasso'):
        a=x[x.reg==r]; L.append('  %-9s n=%4d anni=%2d PF %.2f R %.1f'%(r,len(a),a.y.nunique(),pf(a.R) if len(a) else float('nan'),a.R.sum()))
    h=x[x.reg.isin(['laterale','ribasso'])]; L.append('  OSTILI (laterale+ribasso) n=%d PF %.2f'%(len(h),pf(h.R) if len(h) else float('nan')))
    L.append('  anni ribasso: '+', '.join('%d PF %.2f (n %d)'%(y,pf(a.R),len(a)) for y,a in x[x.reg=='ribasso'].groupby('y')))
    L.append('  anni laterale: '+', '.join('%d %.2f/%d'%(y,pf(a.R),len(a)) for y,a in x[x.reg=='laterale'].groupby('y')))
    L.append('  2004-14 PF %.2f | 2015-22 %.2f | 2023-26 %.2f'%tuple(pf(x[(x.y>=a)&(x.y<=b)].R) for a,b in ((2004,2014),(2015,2022),(2023,2026))))
open('/home/user/GITHUB/report/ALLINEA_PF_RIPESATI_RISULTATI_2026-12-21.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
