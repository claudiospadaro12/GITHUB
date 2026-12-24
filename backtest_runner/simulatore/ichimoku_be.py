#!/usr/bin/env python3
"""GoldichiClau: break-even e trailing dopo +kR (criteri: report/ICHIMOKU_BE_CRITERI_2026-12-24.md). Uso: ichimoku_be.py <out_csv>"""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, gold_ichimoku_tk as G
def pf(r):
    g=r[r>0].sum(); p=-r[r<0].sum(); return g/p if p>0 else float('nan')
def simula(d,S,be_k=None,tr_k=None,tr_m=None,cost=0.35,swap_long=0.055,slip=0.0):
    idx=d.index;O=d.open.values;H=d.high.values;L=d.low.values;A=S.atr.values
    UP=(S.up&S.ku).values;XD=S.dw.values;n=len(d);rows=[];i=60;free=0
    while i<n-2:
        if not UP[i] or i<free or not A[i]>0: i+=1; continue
        e=i+1;ent=O[e];dist=1.5*A[i];sl=ent-dist;j=e;ex=None;mfe=0.0;stopexit=False;armed=False;ext=ent
        while j<n:
            if O[j]<=sl: ex=O[j];stopexit=True;break
            if L[j]<=sl: ex=sl;stopexit=True;break
            mfe=max(mfe,(H[j]-ent)/dist)
            # regole attive dalla barra successiva
            if be_k is not None and H[j]>=ent+be_k*dist: sl=max(sl,ent)
            if tr_k is not None:
                if H[j]>=ent+tr_k*dist: armed=True
                if armed:
                    ext=max(ext,H[j]); sl=max(sl,ext-tr_m*A[j-1]) if j>e else sl
            if XD[j] and j+1<n: ex=O[j+1];j+=1;break
            j+=1
        if ex is None: break
        nights=(idx[j].normalize()-idx[e].normalize()).days; sw=swap_long*ent*nights/365.0
        c=(cost+sw+(slip if stopexit else 0.0))/dist
        rows.append((idx[e],idx[j],(ex-ent)/dist,c,mfe)); free=j; i=max(i+1,j)
    t=pd.DataFrame(rows,columns=['ts_open','ts_close','R_gross','cost_R','mfe']);t['Rn']=t.R_gross-t.cost_R;t['y']=t.ts_open.dt.year;return t
def ddR(t):
    c=t.sort_values('ts_close').Rn.cumsum().values; return (np.maximum.accumulate(c)-c).max()
def riga(nome,t,base):
    r=dict(variante=nome,n=len(t),n_vs_base=len(t)/len(base),R_tot=t.Rn.sum(),R_vs_base=t.Rn.sum()/base.Rn.sum(),dd_R=ddR(t),win=(t.Rn>0).mean())
    for lab,a,b in (('IS',2004,2014),('OOS',2015,2022),('HO',2023,2026)):
        x=t[(t.y>=a)&(t.y<=b)]; r['pf_'+lab]=pf(x.Rn); r['n_'+lab]=len(x)
    r['anni_pos']=(t.groupby('y').Rn.sum()>0).mean(); return r
if __name__=='__main__':
    d,m=F.carica_mercato('XAUUSD'); S=G.segnali(d)
    V=[('B0 base',{}),('BE +0,5R',dict(be_k=0.5)),('BE +1,0R',dict(be_k=1.0)),('BE +1,5R',dict(be_k=1.5)),('BE +2,0R',dict(be_k=2.0)),
       ('Trail 2ATR dopo +1R',dict(tr_k=1.0,tr_m=2.0)),('Trail 3ATR dopo +1R',dict(tr_k=1.0,tr_m=3.0))]
    out=[]
    for slip,tag in ((0.0,'senza slip'),(0.3,'slip 0,3 USD/oz sugli stop')):
        base=None
        for nome,kw in V:
            t=simula(d,S,slip=slip,**kw)
            if base is None:
                base=t
                for k in (0.5,1.0,2.0):
                    hit=base[base.mfe>=k]
                    print('  [base %s] operazioni che toccano +%.1fR: %d (%.0f%%), di cui finite in perdita: %d (%.0f%%), finite < +0,5R netto: %d'%(tag,k,len(hit),100*len(hit)/len(base),(hit.Rn<0).sum(),100*(hit.Rn<0).mean(),(hit.Rn<0.5).sum()))
            r=riga(nome,t,base); r['scenario']=tag; out.append(r)
            ok=(r['pf_IS']>=out[-1-V.index((nome,kw))]['pf_IS']+0.05) if False else None
            print('%-24s %-28s n=%4d (%3.0f%%) R %7.1f (%4.0f%%) DD %5.1fR win %.0f%% | PF IS %.2f OOS %.2f HO %.2f | anni+ %.0f%%'%(nome,tag,r['n'],100*r['n_vs_base'],r['R_tot'],100*r['R_vs_base'],r['dd_R'],100*r['win'],r['pf_IS'],r['pf_OOS'],r['pf_HO'],100*r['anni_pos']))
    df=pd.DataFrame(out); df.round(4).to_csv(sys.argv[1],index=False)
    # cancelli (scenario senza slip)
    for tag in ('senza slip','slip 0,3 USD/oz sugli stop'):
        x=df[df.scenario==tag].reset_index(drop=True); b=x.iloc[0]; print('\nCANCELLI',tag)
        for k in range(1,len(x)):
            r=x.iloc[k]; g=[r.pf_IS>=b.pf_IS+0.05,r.pf_OOS>=b.pf_OOS+0.05,r.R_vs_base>=0.85,r.dd_R<=b.dd_R,r.anni_pos>=b.anni_pos,r.n_vs_base>=0.9]
            print('%-24s'%r.variante,['ok' if v else 'NO' for v in g],'PASSA' if all(g) else '')
