#!/usr/bin/env python3
"""Giorno peggiore insieme LoryDaq (R103 FW) + NasLory (R33 FW) + DowCla (R29 F60), profitti CHIUSI per giorno di chiusura, 80.000.
Uso: worstday_3nas.py <cartella con r29/ r33/ r103/> <out.csv>"""
import sys,glob,itertools,collections,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
B,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2]; CAP=80000.0
def day(pat):
    g=glob.glob(B+pat,recursive=True); assert len(g)==1,(pat,g)
    t=V.trades(g[0]); s=pd.Series(t.netto.values,index=pd.to_datetime(t.chiude).dt.normalize()).groupby(level=0).sum(); return s,len(t)
L,N,D={}, {}, {}
for p in ('PROP','MEDIO','ALTO'):
    L[p],nl=day('r103/UBSR103_%sFW_M1_80000_2024/**/report/*.htm'%p)
    N[p],nn=day('r33/UBSR33_%sFW_M1_80000_2024/**/report/*.htm'%p)
    D[p],nd=day('r29/UBSR29_%sF60_M1_80000_2020/**/report/*.htm'%p)
    print(p,'operazioni LoryDaq',nl,'NasLory',nn,'DowCla',nd)
W0,W1=pd.Timestamp('2024-09-26'),pd.Timestamp('2026-07-31')
pc=lambda v:round(100*v/CAP,2)
rows=[]
def worst(s,w=True):
    s=s[W0:W1] if w else s; return s.min(),s.idxmin()
for p in ('PROP','MEDIO','ALTO'):
    print('== peggior giorno chiuso singolo (finestra comune) ',p,{k:(pc(worst(d[p])[0]),str(worst(d[p])[1].date())) for k,d in (('Lory',L),('Nas',N),('Dow',D))},'| Dow 2020-26',pc(worst(D[p],False)[0]),str(worst(D[p],False)[1].date()))
combos=[('Lory','Nas','Dow'),('Lory','Nas'),('Lory','Dow'),('Nas','Dow')]
dd={'Lory':L,'Nas':N,'Dow':D}
for p in ('PROP','MEDIO','ALTO'):
    for c in combos:
        idx=sorted(set().union(*[dd[k][p][W0:W1].index for k in c])); df=pd.DataFrame({k:dd[k][p].reindex(idx).fillna(0) for k in c}); tot=df.sum(axis=1)
        wd=tot.idxmin(); sing=sum(dd[k][p][W0:W1].min() for k in c)
        multi=int(((df<-0.01*CAP).sum(axis=1)>=2).sum())
        rows.append(dict(profilo=p,gambe='+'.join(c),peggior_giorno=str(wd.date()),insieme_pct=pc(tot.min()),somma_peggiori_singoli_pct=pc(sing),giorni_2piu_gambe_perdono_oltre_1pct=multi,**{k+'_quel_giorno_pct':pc(df.loc[wd,k]) for k in c}))
R=pd.DataFrame(rows); R.to_csv(OUT,index=False); pd.set_option('display.width',250); print(R.to_string(index=False))
# correlazioni LoryDaq-NasLory-DowCla (profitti chiusi, MEDIO)
idx=pd.date_range(W0,W1,freq='D'); m={k:dd[k]['MEDIO'][W0:W1].reindex(idx).fillna(0) for k in dd}
for a,b in (('Lory','Nas'),('Lory','Dow'),('Nas','Dow')):
    d=m[a].corr(m[b]); w=m[a].resample('W').sum().corr(m[b].resample('W').sum()); mo=m[a].resample('MS').sum().corr(m[b].resample('MS').sum())
    print('corr MEDIO',a,b,'giornaliera',round(d,2),'settimanale',round(w,2),'mensile',round(mo,2))
