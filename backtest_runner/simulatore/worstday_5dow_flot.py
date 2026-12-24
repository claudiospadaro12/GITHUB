#!/usr/bin/env python3
"""FASE 2b: giorno peggiore insieme LoryDaq (R103 FW) + NasLory (R33 FW) + DowCla (R29 F60) + DowMax v2 (R95 FW2) + ScalpTommy v2 (R63 FW2) con FLOTTANTE, equity al minuto, 80.000.
Prezzi: NASUSD_T e US30F_T esportati dal tester BCM (ora server BCM = ora dei report). Perdita del giorno = E(t) - E(ultimo minuto del giorno prima),
E = profitti chiusi cumulati + flottante (peggiore estremo del minuto: long sul low, short sull'high; K = EUR per punto-prezzo dal report).
Uso: worstday_3nas_flot.py <cartella con r29/ r33/ r103/> <M1 NASUSD_T dir> <M1 US30F_T dir> <out.csv>"""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
B,DN,DD,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2],sys.argv[3],sys.argv[4]; CAP=80000.0
def rd(d,pat):
    M=pd.concat([pd.read_csv(f,sep=';') for f in sorted(glob.glob(d+'/'+pat))]); M['t']=pd.to_datetime(M.time,format='%Y.%m.%d %H:%M')
    M=M.drop_duplicates('t').set_index('t').sort_index(); return M
Mn=rd(DN,'ABTG_M1_NASUSD_T_*.csv'); Md=rd(DD,'ABTG_M1_US30F_T_202[456].csv')
W_START=pd.Timestamp('2024-09-26')
def leg(M,pat,prof):
    g=glob.glob(B+pat%prof,recursive=True); assert len(g)==1,(pat,g)
    t=V.trades(g[0]).reset_index(drop=True); idx=M.index; L=M['low'].values; H=M['high'].values; C=M['close'].values; SP=M['spread'].values/100.0
    sgn=np.where(t.lato=='long',1,-1); fx=(t.px_out-t.px_in)*sgn*t.vol; rr=(t.lordo/fx).replace([np.inf,-np.inf],np.nan); mk=rr.median()
    KF={i:(float(r) if (r==r and abs(f)>200) else float(mk)) for i,r,f in zip(t.index,rr,fx)}
    fl=np.zeros(len(idx)); real=np.zeros(len(idx)); ok=0; n=0
    for x in t.itertuples():
        sg=1 if x.lato=='long' else -1
        if pd.Timestamp(x.apre)<idx[0] or pd.Timestamp(x.apre)<W_START: continue
        e=idx.searchsorted(pd.Timestamp(x.apre).floor('min')); j=idx.searchsorted(pd.Timestamp(x.chiude).floor('min'))
        if e>=len(idx): continue
        j=min(j,len(idx)-1); k=KF[x.Index]; n+=1
        if idx[e]==pd.Timestamp(x.apre).floor('min') and L[e]-0.2<=x.px_in<=H[e]+SP[e]+0.2: ok+=1
        if j>e:
            # barra d'ingresso: solo la chiusura (l'estremo della barra puo precedere l'ingresso); barre successive: estremo avverso
            fl[e]+=k*((C[e] if sg>0 else C[e]+SP[e])-x.px_in)*sg*x.vol
            if j>e+1: fl[e+1:j]+=k*((L[e+1:j] if sg>0 else H[e+1:j]+SP[e+1:j])-x.px_in)*sg*x.vol
        real[j]+=float(x.netto)
    E=pd.Series(np.cumsum(real)+fl,index=idx)
    return E,ok,n
def dayloss(E,w0,w1):
    d=E.index.normalize(); base=E.groupby(d).last().shift(1).fillna(0.0)   # chiusura del giorno prima (equity)
    pl=E-base.reindex(d).values; m=pl.groupby(d).min().clip(upper=0)
    return m[w0:w1]
PATS=[('Lory',Mn,'r103/UBSR103_%sFW_M1_80000_2024/**/report/*.htm'),('Nas',Mn,'r33/UBSR33_%sFW_M1_80000_2024/**/report/*.htm'),('DowCla',Md,'r29/UBSR29_%sF60_M1_80000_2020/**/report/*.htm'),
      ('DowMax',Md,'r95/UBSR95_%sFW2_M1_80000_2024/**/report/*.htm'),('Tommy',Md,'r63/UBSR63_%sFW2_M1_80000_2024/**/report/*.htm')]
COMBI=[('5 gambe',['Lory','Nas','DowCla','DowMax','Tommy']),('3 Dow',['DowCla','DowMax','Tommy']),('Lory+Nas+DowCla (fase 2)',['Lory','Nas','DowCla']),('Nas+3 Dow',['Nas','DowCla','DowMax','Tommy'])]
def run(w0,w1,tag):
    out=[]
    for p in ('PROP','MEDIO','ALTO'):
        E={}
        for nm,M,pat in PATS:
            E[nm],ok,n=leg(M,pat,p)
            if p=='MEDIO': print(tag,'G0',nm,'%d/%d'%(ok,n))
        u=None
        for nm in E: u=E[nm].index if u is None else u.union(E[nm].index)
        F={nm:E[nm].reindex(u).ffill().fillna(0) for nm in E}
        D={nm:dayloss(F[nm],w0,w1) for nm in F}; pc=lambda v:round(100*v/CAP,2)
        for cn,legs in COMBI:
            J=sum(F[k] for k in legs); dj=dayloss(J,w0,w1); wd=dj.idxmin()
            m2=int(((pd.concat([D[k] for k in legs],axis=1).fillna(0)<-0.01*CAP).sum(axis=1)>=2).sum())
            row=dict(finestra=tag,profilo=p,combinazione=cn,peggior_giorno=str(wd.date()),insieme_pct=pc(dj.min()),somma_minimi_singoli=pc(sum(D[k].min() for k in legs)),giorni_2gambe_sotto_1pct=m2,giorni=len(dj))
            for k in legs: row[k+'_quel_giorno']=pc(D[k].get(wd,0)); row[k+'_min']=pc(D[k].min())
            out.append(row)
    return out
R=run(pd.Timestamp('2024-09-26'),pd.Timestamp('2026-07-31 23:59'),'comune')+run(pd.Timestamp('2024-09-26'),pd.Timestamp('2026-11-13 23:59'),'estesa')
R=pd.DataFrame(R); R.to_csv(OUT,index=False); pd.set_option('display.width',300); pd.set_option('display.max_columns',40)
print(R[['finestra','profilo','combinazione','peggior_giorno','insieme_pct','somma_minimi_singoli','giorni_2gambe_sotto_1pct']].to_string(index=False))
print(R[(R.finestra=='comune')&(R.combinazione=='5 gambe')].dropna(axis=1).to_string(index=False))
