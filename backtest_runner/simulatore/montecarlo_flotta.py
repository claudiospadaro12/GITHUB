"""Monte Carlo della flotta UBS (6 gambe) con slippage misurato. Criteri: report/MONTECARLO_FLOTTA_CRITERI_2026-12-21.md.
Uso: python3 -I montecarlo_flotta.py <scratchpad> <out_csv>"""
import re, sys, glob, datetime as dt
import numpy as np, pandas as pd
SP=sys.argv[1]; OUT=sys.argv[2]
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>[\d. -]+</td><td>([^<]*)</td>')
def num(x): return float(x.replace(' ','').replace('\xa0',''))
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    return dt.datetime.combine(nth_sunday(y,3,1),dt.time(7))<=u<dt.datetime.combine(nth_sunday(y,11,0),dt.time(6))
def trades(htm):
    t=open(htm,'rb').read().decode('utf-16'); opens={'buy':[],'sell':[]}; out=[]
    for m in row.finditer(t):
        ts,ty,io,vol,price,com,sw,pr,cm=m.groups(); ts=dt.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); v=float(vol)
        if io=='in': opens[ty].append((ts,v,num(com)))
        else:
            k='sell' if ty=='buy' else 'buy'
            if not opens[k]: continue
            e,v0,c0=opens[k].pop(0)
            out.append(dict(open=e,close=ts,lot=v0,net=c0+num(com)+num(sw)+num(pr),sl=cm.strip().lower().startswith('sl')))
    return pd.DataFrame(out)
def one(pat):
    g=glob.glob(pat+'/**/*.htm',recursive=True); assert g,pat; return trades(g[0])
# (nome, DataFrame, (slip ingresso, slip uscita SL, moltiplicatore EUR per lotto per unita di prezzo), extra fisso per lotto/azione a giro)
GOLD=(2.5,0.3,100*0.93); IDX=(1.3,1.2,1*0.93); JPY=(0.03,0.002,100000/170.0); TSL=(0.03,0.01,0.93)
legs=[]
legs.append(('GoldenEmily',one(SP+'/r25/x/UBSR25_T12B_M1_80000_2020'),GOLD,0.0))
legs.append(('StefyGold',one(SP+'/r37/x/UBSR37_S3PB_M1_80000_2020'),GOLD,0.0))
legs.append(('YenZoe',one(SP+'/r27/x/UBSR27_MEDIOFW2_M1_80000_2020'),JPY,0.0))
legs.append(('DowCla',one(SP+'/r29/x/UBSR29_MEDIOF60_M1_80000_2020'),IDX,0.0))
for nm,pre in (('JackTsla','JACM'),('ArtuTsla','ARTM')):
    parts=[]
    for w in ('A','B'):
        d={v:one('/tmp/claude-0/r68/z/UBSR68_%s%s%s_M1_80000_%s'%(pre,w,v,'2021' if w=='A' else '2024')) for v in 'SI'}
        for v in 'SI':
            x=d[v]; x=x[[(v=='S')==us_dst(e) for e in x.open]]; parts.append(x)
    legs.append((nm,pd.concat(parts).sort_values('close').reset_index(drop=True),TSL,0.17*0.93))
import os
EXC=[x for x in os.environ.get('EXCL','').split(',') if x]
legs=[l for l in legs if l[0] not in EXC]
D0,D1=dt.datetime(2021,1,4),dt.datetime(2026,8,1)
W0=D0.date(); NW=int(np.ceil((D1.date()-W0).days/7))

import csv as _csv
def _volfac():
    f={}
    rows=list(_csv.DictReader(open('/home/user/GITHUB/report/SLIPPAGE_ORO_PREZZI_BASSI_PROXY_2026-12-21.csv')))
    ref=[float(r['rng_p90']) for r in rows if r['yr']=='2027'][0]
    for r in rows:
        if r['yr']!='2027': f[int(r['yr'])]=float(r['rng_p90'])/ref
    return f
VF=_volfac()
def weekly(k):
    A=np.zeros((NW,7))
    for nm,df,(se,sx,mul),ext in legs:
        x=df[(df.close>=D0)&(df.close<D1)]
        pf=np.ones(len(x))
        if os.environ.get('VOL')=='1' and mul==GOLD[2]:
            pf=np.array([VF[c.year] for c in x.close])
        cost=k*(((se*x.lot*mul)+np.where(x.sl,sx*x.lot*mul,0.0))*pf+ext*x.lot)
        p=(x.net-cost).values
        for c,v in zip(x.close,p):
            d=(c.date()-W0).days; A[d//7,d%7]+=v
    return A
def legnet(k):
    r={}
    for nm,df,(se,sx,mul),ext in legs:
        x=df[(df.close>=D0)&(df.close<D1)]
        r[nm]=(x.net-k*((se*x.lot*mul)+np.where(x.sl,sx*x.lot*mul,0.0)+ext*x.lot)).sum()
    return r
print('netto per gamba 2021-01..2026-07 per slippage:'); 
for k in (0,0.25,0.5,0.75,1,2): print('  x%-4s'%k,{a:round(b) for a,b in legnet(k).items()})
print('gambe (operazioni nel periodo, netto a x0):')
for nm,df,_,_ in legs:
    x=df[(df.close>=D0)&(df.close<D1)]; print('  %-12s n=%4d netto=%9.0f'%(nm,len(x),x.net.sum()))
rng=np.random.default_rng(20261221)
B0=80000.0; TGT=0.10*B0; DAYL=0.05*B0; TOT=0.10*B0; GD=0.047*B0; GT=0.095*B0; CAP=600; BL=4; NP=5000
def paths(W,K):
    nb=int(np.ceil(CAP/7/BL))+1
    st=rng.integers(0,NW,size=(NP,nb))
    idx=(st[:,:,None]+np.arange(BL)[None,None,:])%NW            # (NP,nb,BL)
    X=W[idx].reshape(NP,-1)[:,:CAP]*K if False else W[idx].reshape(NP,nb*BL*7)[:,:CAP]*K
    return X
def run(X):
    bal=np.full(NP,B0); st=np.zeros(NP,int); day=np.zeros(NP,int); gu=np.zeros(NP,bool); worst=np.zeros(NP)
    for d in range(CAP):
        act=st==0
        if not act.any(): break
        p=X[:,d].copy(); gh=act&(p<=-GD); gu|=gh; p=np.where(p<=-GD,-GD,p)
        worst=np.where(act,np.minimum(worst,p),worst)
        bal=np.where(act,bal+p,bal)
        fail=act&((p<=-DAYL)|(bal<=B0-GT))
        win=act&~fail&(bal>=B0+TGT)
        st=np.where(fail,2,np.where(win,1,st)); day=np.where(win|fail,d+1,day)
    return st,day,gu,worst
res=[]
for sk in [float(v) for v in os.environ.get('XLIST','0,0.25,0.5,0.75,1,2').split(',')]:
    W=weekly(sk)
    for K in [float(v) for v in os.environ.get('KLIST','1.0,1.5').split(',')]:
        X=paths(W,K); st,day,gu,worst=run(X)
        # profitto 12 mesi (senza regole)
        y=X[:,:365].sum(1)
        ok=st==1; dd=day[ok]
        r=dict(slip=sk,K=K,passate=100*ok.mean(),fallite=100*(st==2).mean(),non_finite=100*(st==0).mean(),
            med_gg=float(np.median(dd)) if ok.any() else np.nan,p10=float(np.percentile(dd,10)) if ok.any() else np.nan,p90=float(np.percentile(dd,90)) if ok.any() else np.nan,
            guardian=100*gu.mean(),giorno_peggiore_pct=100*(-worst.min())/B0 if False else 100*float(np.percentile(-worst,50))/B0,
            y12_p5=float(np.percentile(y,5)),y12_med=float(np.median(y)),y12_p95=float(np.percentile(y,95)),netto_sett_x=W.sum()/NW)
        res.append(r); print({k:(round(v,1) if isinstance(v,float) else v) for k,v in r.items()},flush=True)
pd.DataFrame(res).round(2).to_csv(OUT,index=False)
