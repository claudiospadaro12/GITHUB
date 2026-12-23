"""Portafoglio B (tick 2025-26) con e senza Emily e Stefy, con slippage misurato.
Criteri: report/PORTAFOGLIO_B_SENZA_GOLD_CRITERI_2026-12-23.md. Uso: python3 -I portafoglio_b_senza_gold.py <cartella_report_en> <out_csv>"""
import re,sys,glob,os,datetime as dt
import numpy as np,pandas as pd
SRC,OUT=sys.argv[1],sys.argv[2]
def num(x): return float(x.replace(' ','').replace('\xa0',''))
deal=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>[\d. -]+</td><td>([^<]*)</td>')
orde=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy stop|sell stop)</td><td colspan="2">([\d.]+) / ([\d.]+)</td><td>([\d.]+)</td>')
def trades(f):
    t=open(f,'rb').read().decode('utf-16')
    ordp={oid:(ty,float(px)) for ts,oid,ty,v,v2,px in orde.findall(t)}
    opens={'buy':[],'sell':[]}; out=[]
    for ts,ty,io,vol,price,oid,c,sw,p,cm in deal.findall(t):
        ts=dt.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S')
        if io=='in':
            sl=None
            if oid in ordp: sl=(float(price)-ordp[oid][1])*(1 if ordp[oid][0].startswith('buy') else -1)
            opens[ty].append((ts,float(vol),num(c),sl))
        else:
            k='sell' if ty=='buy' else 'buy'
            if not opens[k]: continue
            e,v0,c0,sl=opens[k].pop(0)
            out.append(dict(open=e,close=ts,lot=v0,net=c0+num(c)+num(sw)+num(p),sl=cm.strip().lower().startswith('sl'),tslip=sl))
    return pd.DataFrame(out)
GOLD=(2.5,0.3,100*0.93); IDX=(1.3,1.2,1*0.93); JPY=(0.03,0.002,100000/170.0)
D0,D1=dt.datetime(2025,1,1),dt.datetime(2026,11,14)
LEGS=[('YenZoe','R27_MEDIOFT1_2025',JPY,1.0),('DowCla','R29_MEDIOF60T_2025',IDX,1.0),('NasLory','R33_MEDIOFT_2025',IDX,1.0),
      ('ScalpTommy','R63_MEDIOFT_2025',IDX,1.0),('GoldenEmily','R70_C0T_2025',GOLD,1.0),('StefyGold','R37_S3MT_2025',GOLD,1.0)]
DATA={}
TOM=1.0
for nm,fn,m,f in LEGS:
    d=trades(os.path.join(SRC,fn+'.htm')); DATA[nm]=d[(d.close>=D0)&(d.close<D1)].copy()
def serie(nm,x):
    d=DATA[nm]; se,sx,mul=[l for l in LEGS if l[0]==nm][0][2]
    ts=float(d.tslip.dropna().mean()) if d.tslip.notna().any() else 0.0
    eff=max(x*se-ts,0.0) if x>0 else 0.0
    cost=eff*d.lot*mul+np.where(d.sl,x*sx*d.lot*mul,0.0)
    k=TOM if nm=='ScalpTommy' else 1.0
    return k*pd.Series((d.net-cost).values,index=d.close.dt.normalize().values).groupby(level=0).sum()
def metriche(nomi,x):
    s=sum(serie(n,x).reindex(pd.date_range('2025-01-01','2026-11-13'),fill_value=0.0) if False else serie(n,x) for n in nomi)
    idx=pd.date_range('2025-01-01','2026-11-13')
    g=pd.Series(0.0,index=idx)
    for n in nomi: g=g.add(serie(n,x),fill_value=0.0)
    cum=g.cumsum(); dd=(cum-cum.cummax()).min()
    m=g.resample('MS').sum(); w=g.resample('W').sum()
    return dict(netto=g.sum(),dd_chiuso=dd,peggior_giorno=g.min(),giorno=str(g.idxmin().date()),mesi_neg=int((m<0).sum()),mesi=len(m),sett_neg=int((w<0).sum()),sett=len(w)),g
def mc(g,NP=5000,CAP=600,BL=4):
    B0=80000.0; rng=np.random.default_rng(20261223)
    A=g.values; n=len(A); nw=n//7; W=A[:nw*7].reshape(nw,7)
    nb=int(np.ceil(CAP/7/BL))+1
    st=rng.integers(0,nw,size=(NP,nb)); idx=(st[:,:,None]+np.arange(BL)[None,None,:])%nw
    X=W[idx].reshape(NP,nb*BL*7)[:,:CAP]
    bal=np.full(NP,B0); stt=np.zeros(NP,int); day=np.zeros(NP,int); GD=0.047*B0; GT=0.095*B0; DAYL=0.05*B0
    for d in range(CAP):
        act=stt==0
        if not act.any(): break
        p=X[:,d].copy(); p=np.where(p<=-GD,-GD,p); bal=np.where(act,bal+p,bal)
        fail=act&((p<=-DAYL)|(bal<=B0-GT)); w=act&~fail&(bal>=B0+0.10*B0)
        stt=np.where(fail,2,np.where(w,1,stt)); day=np.where(w|fail,d+1,day)
    ok=stt==1
    return 100*ok.mean(),100*(stt==2).mean(),100*(stt==0).mean(),(float(np.median(day[ok])) if ok.any() else float('nan'))
SET4=['YenZoe','DowCla','NasLory','ScalpTommy']; SET6=SET4+['GoldenEmily','StefyGold']
rows=[]
TL=[float(v) for v in os.environ.get('TOMLIST','1').split(',')]
for tom in TL:
    TOM=tom
    for lab,nomi in (('B6 (con Emily e Stefy)',SET6),('B4 (senza Emily e Stefy)',SET4)):
        for x in (0,0.78,1.0,2.0):
            m,g=metriche(nomi,x); p,f,nf,gg=mc(g)
            m.update(set=lab,x=x,tommy=tom,passate=p,fallite=f,non_finite=nf,gg_mediani=gg); rows.append(m)
            print('Tommy',tom,lab[:2],x,{k:(round(float(v),1) if not isinstance(v,(str,int)) else v) for k,v in m.items() if k in('netto','dd_chiuso','peggior_giorno','mesi_neg','passate','fallite','gg_mediani')},flush=True)
pd.DataFrame(rows).round(2).to_csv(OUT,index=False)
if os.environ.get('GIORNO'):
    for n in SET6: print(n,round(float(serie(n,0).get(pd.Timestamp(os.environ['GIORNO']),0.0)),1))
