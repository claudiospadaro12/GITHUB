#!/usr/bin/env python3
"""Misura del filtro news sulle operazioni vere del tester BCM. Criteri: report/NEWS_FILTRO_MISURA_CRITERI_2026-12-09.md
Uso: python3 -I news_filtro_misura.py out.txt out.csv"""
import sys,os,glob,gzip,re,io
import numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
OUT,OUTCSV=sys.argv[1:3]; lines=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); lines.append(s)
rng=np.random.default_rng(20261209)
# ---- calendario
raw=gzip.open('/home/user/GITHUB/report/BB_V4_FILTRI_dati/abtg_news_hist_G8.csv.gz','rb').read().decode('cp1252',errors='replace')
ev=pd.read_csv(io.StringIO(raw),sep=';'); ev.columns=['t','imp','ccy','title']
ev['t']=pd.to_datetime(ev.t,format='%Y.%m.%d %H:%M'); ev['tl']=ev.title.str.lower()
MAJ=('libri paga non agricoli','ipc','decisione del tasso di interesse della fed','conferenza stampa del fomc','decisione di tasso di interesse boj','discorso del presidente della fed','testimonianza del presidente della fed')
ev['major']=ev.tl.apply(lambda s:any(k in s for k in MAJ)); ev['nfp']=ev.tl.str.contains('libri paga non agricoli'); ev['cpi']=ev.tl.str.startswith('ipc')
def windows(ccys,variant):
    e=ev[ev.ccy.isin(ccys)]
    if variant=='V4': e=e[e.imp.isin(['High','Moderate'])]
    else: e=e[e.imp=='High']
    if variant in('V1','V4'): b=np.full(len(e),30); a=np.full(len(e),15)
    elif variant=='V2': b=np.where(e.major,60,30); a=np.where(e.major,30,15)
    elif variant=='V3':
        e=e[e.nfp|e.cpi]; b=np.where(e.nfp,50,60); a=np.where(e.nfp,30,120)
    s=(e.t.values-b.astype('timedelta64[m]')); f=(e.t.values+a.astype('timedelta64[m]'))
    o=np.argsort(s); s,f=s[o],f[o]; ms,mf=[],[]
    for x,y in zip(s,f):
        if ms and x<=mf[-1]: mf[-1]=max(mf[-1],y)
        else: ms.append(x); mf.append(y)
    return np.array(ms,dtype='datetime64[ns]'),np.array(mf,dtype='datetime64[ns]')
# ---- operazioni
def walk(d,pat):
    return [os.path.join(r,f) for r,_,ff in os.walk(d) for f in ff if f.endswith('.htm') and pat in os.path.join(r,f)]
legs={}   # gruppo -> lista di DataFrame
def add(g,path,tag):
    t=V.trades(path); t['leg']=tag; legs.setdefault(g,[]).append(t)
names={'Cla':('T01A','T02B'),'Max':('T03A','T04B'),'Tommy':('T05A','T06B'),'Lory':('T07A','T08B'),'Niky':('T09A','T10B'),'Emily':('T11A','T12B')}
r25=[f for f in glob.glob('/tmp/claude-0/r25/*') if f.endswith('.htm')]
for n,(a,b) in names.items():
    for k in (a,b):
        add('oro:'+n,[f for f in r25 if 'UBSR25_'+k in f][0],n+k[-1])
for pat,tag in (('MEDIOFW1','W1'),('MEDIOFW2','W2')): add('yen',walk('/tmp/claude-0/r27x',pat)[0],'Yen'+tag)
add('dow',walk('/tmp/claude-0/r29x','MEDIOF60_M1')[0],'Dow')
add('nas',walk('/tmp/claude-0','UBSR33_MEDIOFW')[0],'Nas')
groups={g:pd.concat(v).sort_values('chiude').reset_index(drop=True) for g,v in legs.items()}
groups['oro:TUTTI']=pd.concat([v for g,v in groups.items() if g.startswith('oro:')]).sort_values('chiude').reset_index(drop=True)
CC={'oro':['USD'],'yen':['USD','JPY'],'dow':['USD'],'nas':['USD']}
def pf(x):
    g=x[x>0].sum(); l=-x[x<0].sum(); return g/l if l>0 else np.inf
def stats(df):
    n=df.netto.values
    if len(n)==0: return dict(n=0,pf=np.nan,net=0,dd=0,wd=0)
    c=np.cumsum(n); dd=(np.maximum.accumulate(np.concatenate([[0],c]))[1:]-c).max()
    wd=df.groupby(df.chiude.dt.date).netto.sum().min()
    return dict(n=len(n),pf=pf(n),net=n.sum(),dd=dd,wd=wd)
def mask_remove(df,ws,wf,mode):
    o=df.apre.values; c=df.chiude.values
    i=np.searchsorted(wf,o,side='left')   # primo intervallo con fine >= apertura
    ok=i<len(ws); ins=np.zeros(len(df),bool)
    if mode=='E': ins[ok]=ws[i[ok]]<=o[ok]
    else: ins[ok]=ws[i[ok]]<=c[ok]
    return ins
rows=[]
VAR=['V1','V2','V3','V4']
for g,df in groups.items():
    mk=g.split(':')[0]; ccys=CC[mk]; base=stats(df); tmed=df.chiude.quantile(.5)
    P('\n### %s: %d operazioni, PF %.2f, netto %.0f, DD %.0f, giorno peggiore %.0f'%(g,base['n'],base['pf'],base['net'],base['dd'],base['wd']))
    for v in VAR:
        ws,wf=windows(ccys,v)
        for mode in (('E','O') if v!='V4' else ('E',)):
            rem=mask_remove(df,ws,wf,mode); k=rem.sum(); keep=df[~rem]; s=stats(keep)
            # casuale
            nn=df.netto.values; N=len(nn); pfs=np.empty(2000)
            for j in range(2000):
                idx=rng.permutation(N)[k:]; pfs[j]=pf(nn[idx])
            pct=100*np.mean(pfs<s['pf']) if k>0 else 50.0
            h=[]
            for half in (df.chiude<=tmed,df.chiude>tmed):
                d0=df[half]; b0=pf(d0.netto.values); r0=rem[half.values]; f0=pf(d0.netto.values[~r0]); h.append(f0-b0)
            dpf=s['pf']-base['pf']; dnet=100*(s['net']-base['net'])/abs(base['net']) if base['net'] else np.nan
            good=(dpf>=0.10 and dnet>=-15 and pct>=95 and h[0]>0 and h[1]>0)
            bad=((dpf<=-0.10 or dnet<-15) and pct<=5 and h[0]<0 and h[1]<0)
            ver='MIGLIORATIVO' if good else ('PEGGIORATIVO' if bad else 'neutro')
            P('  %s-%s tolte %4d (%4.1f%%) | PF %.2f (%+.2f) | netto %+.1f%% | DD %.0f (%+.0f) | giorno peggiore %.0f (%+.0f) | meta1 %+.2f meta2 %+.2f | percentile caso %.0f | %s'%(v,mode,k,100*k/base['n'],s['pf'],dpf,dnet,s['dd'],s['dd']-base['dd'],s['wd'],s['wd']-base['wd'],h[0],h[1],pct,ver))
            rows.append(dict(gruppo=g,filtro=v,modo=mode,n=base['n'],tolte=int(k),pct_tolte=100*k/base['n'],pf_base=base['pf'],pf=s['pf'],dpf=dpf,netto_base=base['net'],netto=s['net'],dnet_pct=dnet,dd_base=base['dd'],dd=s['dd'],wd_base=base['wd'],wd=s['wd'],meta1=h[0],meta2=h[1],percentile=pct,verdetto=ver))
R=pd.DataFrame(rows); R.to_csv(OUTCSV,index=False)
P('\n### RIEPILOGO'); P('celle',len(R),'| MIGLIORATIVO',int((R.verdetto=='MIGLIORATIVO').sum()),'| PEGGIORATIVO',int((R.verdetto=='PEGGIORATIVO').sum()),'| neutro',int((R.verdetto=='neutro').sum()))
P('P1 neutre >= 80%:',round(100*(R.verdetto=='neutro').mean()),'%')
o=R[R.gruppo=='oro:TUTTI']; P('P2 oro:TUTTI migliorative:',int((o.verdetto=='MIGLIORATIVO').sum()),'| P3 peggiorative (tutte):',int((R.verdetto=='PEGGIORATIVO').sum()))
E_=R[R.modo=='E'].set_index(['gruppo','filtro']); O_=R[R.modo=='O'].set_index(['gruppo','filtro']); j=E_.join(O_,rsuffix='_O',how='inner')
P('P4 modo O toglie piu di E in tutti i casi:',bool((j.tolte_O>=j.tolte).all()),'| netto cambia di piu:',round(100*float((j.dnet_pct_O.abs()>=j.dnet_pct.abs()).mean())),'%')
P('P5 V3 oro:TUTTI tolte %% modo E: %.1f'%float(R[(R.gruppo=='oro:TUTTI')&(R.filtro=='V3')&(R.modo=='E')].pct_tolte.iloc[0]))
P('P6 giorno peggiore migliora (wd > base) in %d%% delle celle'%round(100*float((R.wd>R.wd_base+1e-9).mean())))
open(OUT,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
