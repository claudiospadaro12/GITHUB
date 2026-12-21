"""Monte Carlo flotta a TICK (criteri: report/MONTECARLO_TICK_CRITERI_2026-12-21.md).
Uso: python3 -I montecarlo_tick.py <scratchpad> <out_csv>"""
import re, sys, glob, datetime as dt
import numpy as np, pandas as pd
SP=sys.argv[1]; OUT=sys.argv[2]
def num(x): return float(x.replace(' ','').replace('\xa0',''))
deal=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>[\d. -]+</td><td>([^<]*)</td>')
orde=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy stop|sell stop)</td><td colspan="2">([\d.]+) / ([\d.]+)</td><td>([\d.]+)</td>')
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    return dt.datetime.combine(nth_sunday(y,3,1),dt.time(7))<=u<dt.datetime.combine(nth_sunday(y,11,0),dt.time(6))
def trades(htm):
    t=open(htm,'rb').read().decode('utf-16')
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
def one(pat):
    g=glob.glob(pat+'/**/*.htm',recursive=True); assert g,pat; return trades(g[0])
GOLD=(2.5,0.3,100*0.93); IDX=(1.3,1.2,1*0.93); JPY=(0.03,0.002,100000/170.0); TSL=(0.03,0.01,0.93)
D0,D1=dt.datetime(2025,1,1),dt.datetime(2026,11,14)
def win(x): return x[(x.close>=D0)&(x.close<D1)].copy()
def tsl(nm,pre):
    parts=[]
    for w,yy in (('B','2024'),):
        d={v:one('/tmp/claude-0/s/543974571352/scratchpad/r68z/UBSR68_%s%s%s_M1_80000_%s'%(pre,w,v,yy)) for v in 'SI'}
        for v in 'SI':
            x=d[v]; parts.append(x[[(v=='S')==us_dst(e) for e in x.open]])
    return pd.concat(parts).sort_values('close').reset_index(drop=True)
import os
R68=glob.glob(SP+'/r68z')
fS=0.23/0.45
def build(mode):
    L=[]
    if mode=='tick':
        L.append(('GoldenEmily',win(one(SP+'/r70x/UBSR70_C0T_M4_80000_2025')),GOLD,0.0,1.0,True))
        s=win(one(SP+'/r37/x/UBSR37_S3MT_M4_80000_2025')); L.append(('StefyGold',s,GOLD,0.0,fS,True))
        L.append(('YenZoe',win(one(SP+'/r27/x/UBSR27_MEDIOFT1_M4_80000_2025')),JPY,0.0,1.0,True))
        L.append(('DowCla',win(one(SP+'/r29/x/UBSR29_MEDIOF60T_M4_80000_2025')),IDX,0.0,1.0,True))
        L.append(('ScalpTommy',win(one(SP+'/r63x/UBSR63_MEDIOFT_M4_80000_2025')),IDX,0.0,1.0,True))
    else:
        L.append(('GoldenEmily',win(one(SP+'/r70x/UBSR70_C0U_M1_80000_2025')),GOLD,0.0,1.0,False))
        s=win(one(SP+'/r37/x/UBSR37_S3PB_M1_80000_2020')); L.append(('StefyGold',s,GOLD,0.0,1.0,False))
        L.append(('YenZoe',win(one(SP+'/r27/x/UBSR27_MEDIOFW2_M1_80000_2020')),JPY,0.0,1.0,False))
        L.append(('DowCla',win(one(SP+'/r29/x/UBSR29_MEDIOF60_M1_80000_2020')),IDX,0.0,1.0,False))
        L.append(('ScalpTommy',win(one(SP+'/r63x/UBSR63_MEDIOFW2_M1_80000_2024')),IDX,0.0,1.0,False))
    for nm,pre in (('JackTsla','JACM'),('ArtuTsla','ARTM')):
        L.append((nm,win(tsl(nm,pre)),TSL,0.17*0.93,1.0,False))
    return L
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
def weekly(legs,x):
    A=np.zeros((NW,7)); per={}
    for nm,df,(se,sx,mul),ext,f,istick in legs:
        ts=0.0
        if istick:
            v=df.tslip.dropna(); ts=float(v.mean()) if len(v) else 0.0   # slippage d'ingresso gia' nel tester (prezzo)
        eff_se=max(x*se-ts,0.0) if x>0 else 0.0
        pf=np.ones(len(df))
        if os.environ.get('VOL')=='1' and mul==GOLD[2]:
            pf=np.array([VF[c.year] for c in df.close])
        eff_v=np.maximum(x*se*pf-ts,0.0) if x>0 else np.zeros(len(df))
        cost=eff_v*df.lot*mul+np.where(df.sl,x*sx*pf*df.lot*mul,0.0)+x*ext*df.lot
        p=((df.net*f)-cost*f).values; per[nm]=(round(p.sum()),len(df),round(ts,3))
        for c,vv in zip(df.close,p):
            d=(c.date()-W0).days; A[d//7,d%7]+=vv
    return A,per
rng=np.random.default_rng(20261221)
B0=80000.0; TGT=0.10*B0; DAYL=0.05*B0; TOT=0.10*B0; GD=0.047*B0; GT=0.095*B0; CAP=600; BL=4; NP=5000
def paths(W):
    nb=int(np.ceil(CAP/7/BL))+1
    st=rng.integers(0,NW,size=(NP,nb)); idx=(st[:,:,None]+np.arange(BL)[None,None,:])%NW
    return W[idx].reshape(NP,nb*BL*7)[:,:CAP]
def run(X):
    bal=np.full(NP,B0); st=np.zeros(NP,int); day=np.zeros(NP,int); gu=np.zeros(NP,bool)
    for d in range(CAP):
        act=st==0
        if not act.any(): break
        p=X[:,d].copy(); gu|=act&(p<=-GD); p=np.where(p<=-GD,-GD,p); bal=np.where(act,bal+p,bal)
        fail=act&((p<=-DAYL)|(bal<=B0-GT)); w=act&~fail&(bal>=B0+TGT)
        st=np.where(fail,2,np.where(w,1,st)); day=np.where(w|fail,d+1,day)
    return st,day,gu
XL=[float(v) for v in os.environ.get('XLIST','0,0.55,0.75,1.0,2.0').split(',')]
res=[]
for mode in ('tick','minuto'):
    legs=build(mode)
    print('==',mode,[(l[0],len(l[1])) for l in legs],flush=True)
    for x in XL:
        W,per=weekly(legs,x); X=paths(W); st,day,gu=run(X); ok=st==1
        r=dict(modo=mode,x=x,passate=100*ok.mean(),fallite=100*(st==2).mean(),non_finite=100*(st==0).mean(),
               med_gg=float(np.median(day[ok])) if ok.any() else np.nan,guardian=100*gu.mean(),netto_tot=W.sum())
        res.append(r); print({k:(round(v,1) if isinstance(v,float) else v) for k,v in r.items()},per if x in (0,1.0,2.0) else '',flush=True)
pd.DataFrame(res).round(2).to_csv(OUT,index=False)
