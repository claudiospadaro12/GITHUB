#!/usr/bin/env python3
"""GoldichiClau: griglia BE (livello k, offset o). Criteri: report/ICHIMOKU_BE_GRIGLIA_CRITERI_2026-12-24.md. Uso: ichimoku_be_griglia.py <out_csv>"""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, gold_ichimoku_tk as G
from ichimoku_be_griglia_lib import simula, pf, ddR
K=[0.75,1.0,1.25,1.5,1.75,2.0,2.5,3.0]; O=[0.0,0.10,0.25,0.50]
def per(t):
    out={}
    for lab,a,b in (('IS',2004,2014),('OOS',2015,2022),('HO',2023,2026)):
        x=t[(t.y>=a)&(t.y<=b)].sort_values('ts_close'); c=x.Rn.cumsum().values
        dd=(np.maximum.accumulate(c)-c).max() if len(c) else np.nan
        out.update({'pf_'+lab:pf(x.Rn),'R_'+lab:x.Rn.sum(),'dd_'+lab:dd,'n_'+lab:len(x)})
    out['R_tot']=t.Rn.sum(); out['dd_tot']=ddR(t); out['n']=len(t); out['anni_pos']=(t.groupby('y').Rn.sum()>0).mean(); return out
def gates(r,b):
    A=(r['pf_IS']>=b['pf_IS']+0.05 and r['pf_OOS']>=b['pf_OOS']+0.05 and r['R_tot']>=0.85*b['R_tot'] and r['dd_tot']<=b['dd_tot'] and r['anni_pos']>=b['anni_pos'] and r['n']>=0.9*b['n'])
    q=lambda x,l:x['R_'+l]/x['dd_'+l]
    B=(q(r,'IS')>=1.10*q(b,'IS') and q(r,'OOS')>=1.10*q(b,'OOS') and r['R_tot']>=0.75*b['R_tot'] and r['pf_IS']>=b['pf_IS']-0.05 and r['pf_OOS']>=b['pf_OOS']-0.05 and r['n']>=0.9*b['n'] and r['anni_pos']>=b['anni_pos']-0.05)
    return A,B
if __name__=='__main__':
    d,m=F.carica_mercato('XAUUSD'); S=G.segnali(d); rows=[]
    for slip in (0.0,0.3):
        b=per(simula(d,S,slip=slip)); b['k']=0;b['o']=0;b['slip']=slip;rows.append(dict(b,A=False,B=False,tipo='base'))
        for k in K:
            for o in O:
                r=per(simula(d,S,be_k=k,be_o=o,slip=slip)); A,B=gates(r,b); r.update(k=k,o=o,slip=slip,A=A,B=B,tipo='cella'); rows.append(r)
    df=pd.DataFrame(rows); df.round(4).to_csv(sys.argv[1],index=False)
    for slip in (0.0,0.3):
        x=df[df.slip==slip]; b=x[x.tipo=='base'].iloc[0]; c=x[x.tipo=='cella']
        print('\n=== slip',slip,'BASE R %.1f DD %.1f PF IS %.2f OOS %.2f HO %.2f R/DD IS %.2f OOS %.2f'%(b.R_tot,b.dd_tot,b.pf_IS,b.pf_OOS,b.pf_HO,b.R_IS/b.dd_IS,b.R_OOS/b.dd_OOS))
        print('   k    o   R%%    DD     PFis PFoos PFho  R/DD is  oos   anni+  A  B')
        for _,r in c.iterrows():
            print('%5.2f %4.2f %4.0f %6.1f  %.2f %.2f %.2f   %.2f %.2f  %3.0f%%  %s  %s'%(r.k,r.o,100*r.R_tot/b.R_tot,r.dd_tot,r.pf_IS,r.pf_OOS,r.pf_HO,r.R_IS/r.dd_IS,r.R_OOS/r.dd_OOS,100*r.anni_pos,'A' if r.A else '.','B' if r.B else '.'))
        # plateau
        P=c.set_index(['k','o']); 
        for g in ('A','B'):
            ok=P[g].to_dict(); good=[]
            for (k,o),v in ok.items():
                if not v: continue
                nb=0
                ki=K.index(k); oi=O.index(o)
                for kk,oo in ((ki-1,oi),(ki+1,oi),(ki,oi-1),(ki,oi+1)):
                    if 0<=kk<len(K) and 0<=oo<len(O) and ok.get((K[kk],O[oo]),False): nb+=1
                if nb>=3: good.append((k,o,nb))
            print('cancello',g,'celle che passano:',[(k,o) for (k,o),v in ok.items() if v],'| con plateau (>=3 vicine):',good)
