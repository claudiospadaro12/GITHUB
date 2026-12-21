# Midas V5 collega (M3, 00-04 UTC). Criteri: report/MIDA_COLLEGA_M3_CRITERI_2026-12-23.md
import sys, time, numpy as np, pandas as pd
DIR='/tmp/claude-0/s/543974571352/scratchpad/oro/x'
OUT='/home/user/GITHUB/report/MIDA_CICLO_SENSIBILITA_RISULTATI_2026-12-23.txt'
T0=time.time(); out=[]
def P(s): out.append(s); print(s,flush=True)
fr=[pd.read_csv(f'{DIR}/XAU_M1_{y}.csv',sep=';') for y in range(2017,2027)]
d=pd.read_csv('/tmp/claude-0/s/543974571352/scratchpad/oroDic2/ABTG_M1_XAUUSD_2026.csv',sep=';') if False else None
m1=pd.concat(fr); m1['time']=pd.to_datetime(m1['time'],format='%Y.%m.%d %H:%M')
m1=m1.drop_duplicates('time').sort_values('time').reset_index(drop=True)
m1=m1[m1.time>='2017-07-01'].reset_index(drop=True)
# orologio FTMO -> UTC
t=m1.time
def usdst(ts):
    y=ts.dt.year
    mar=pd.to_datetime(y.astype(str)+'-03-01')+pd.to_timedelta((6-pd.to_datetime(y.astype(str)+'-03-01').dt.dayofweek)%7+7,unit='D')
    nov=pd.to_datetime(y.astype(str)+'-11-01')+pd.to_timedelta((6-pd.to_datetime(y.astype(str)+'-11-01').dt.dayofweek)%7,unit='D')
    return (ts.dt.normalize()>=mar)&(ts.dt.normalize()<nov)
off=np.where(usdst(t),3,2)
m1['utc']=t-pd.to_timedelta(off,unit='h')
N=len(m1); tt=m1.time.values.astype('datetime64[m]')
O=m1.open.values;H=m1.high.values;L=m1.low.values;C=m1.close.values
utcmin=(m1.utc.dt.hour*60+m1.utc.dt.minute).values; year=m1.time.dt.year.values
P(f'barre M1 {N} {m1.time.iloc[0]} {m1.time.iloc[-1]}')
def agg(mins,key='time'):
    r=m1.set_index('time')[['open','high','low','close']].resample(f'{mins}min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
    r['closet']=(r.index+pd.Timedelta(minutes=mins)).values
    return r
def stoch(d,K,S):
    hh=d.high.rolling(K).max(); ll=d.low.rolling(K).min(); return ((d.close-ll)/(hh-ll)*100).rolling(S).mean()
PS=[(5,3,4.1),(14,3,2.5),(45,14,1.0),(75,20,4.0)]
def cycle(d):
    c=sum(w*stoch(d,K,S) for K,S,w in PS)/sum(p[2] for p in PS); return (c-c.rolling(9).mean())*1.37
d1=m1.rename(columns={}); d3=agg(3); d5=agg(5); d15=agg(15); d60=agg(60)
n3=len(d3); c3=d3.closet.values.astype('datetime64[m]')
def mapto(d,s):
    ct=d.closet.values.astype('datetime64[m]'); idx=np.searchsorted(ct,c3,side='right')-1
    o=np.full(n3,np.nan); ok=idx>=0; o[ok]=np.asarray(s)[idx[ok]]; return o
cy3=cycle(d3).values; cy5=mapto(d5,cycle(d5).values); cy15=mapto(d15,cycle(d15).values); cy60=mapto(d60,cycle(d60).values)
cy1=cycle(d1).values
i1=np.searchsorted(tt,c3-np.timedelta64(0,'m'))  # indice M1 con tempo = chiusura barra M3 (apertura M1 successiva)
i1=np.minimum(i1,N-1); cy1m=cy1[np.maximum(i1-1,0)]
H3=d3.high.values;L3=d3.low.values;C3=d3.close.values;O3=d3.open.values
def ema(x,n): return pd.Series(x).ewm(span=n,adjust=False).mean().values
e200=ema(C3,200)
def supertrend(p,m):
    pc=np.roll(C3,1); tr=np.maximum(H3-L3,np.maximum(np.abs(H3-pc),np.abs(L3-pc))); tr[0]=H3[0]-L3[0]
    atr=pd.Series(tr).ewm(alpha=1.0/p,adjust=False).mean().values
    hl2=(H3+L3)/2; ub=(hl2+m*atr).tolist(); lb=(hl2-m*atr).tolist(); cl=C3.tolist(); fu=ub[:]; fl=lb[:]; dr=[1]*n3
    for i in range(1,n3):
        fu[i]=ub[i] if (ub[i]<fu[i-1] or cl[i-1]>fu[i-1]) else fu[i-1]
        fl[i]=lb[i] if (lb[i]>fl[i-1] or cl[i-1]<fl[i-1]) else fl[i-1]
        dr[i]=(-1 if cl[i]<fl[i] else 1) if dr[i-1]==1 else (1 if cl[i]>fu[i] else -1)
    return np.array(dr,dtype=np.int8)
def sar(step,mx):
    h=H3.tolist();l=L3.tolist();nxt=[0.0]*n3;up=[1]*n3;cur=l[0];af=step;ep=h[0];u=True
    for i in range(1,n3):
        if u and l[i]<=cur: u=False;n_=ep;ep=l[i];af=step
        elif (not u) and h[i]>=cur: u=True;n_=ep;ep=h[i];af=step
        else:
            if u and h[i]>ep: ep=h[i];af=min(af+step,mx)
            if (not u) and l[i]<ep: ep=l[i];af=min(af+step,mx)
            n_=cur+af*(ep-cur)
            if u: n_=min(n_,l[i],l[i-1])
            else: n_=max(n_,h[i],h[i-1])
        nxt[i]=n_;up[i]=1 if u else -1;cur=n_
    return np.array(nxt),np.array(up,dtype=np.int8)
st=supertrend(10,3.5); sn,su=sar(0.02,0.2)
P(f'M3 {n3} barre, pronti {round(time.time()-T0)} s')
# sar stop per ogni M1 = sn della barra M3 completata
c3full=c3
def sar_for_m1():
    idx=np.searchsorted(c3full,tt,side='right')-1  # ultima M3 chiusa entro l'istante tt (apertura minuto)
    return np.where(idx>=0,sn[np.maximum(idx,0)],np.nan),np.where(idx>=0,su[np.maximum(idx,0)],0)
snm,sum1=sar_for_m1()

e9=ema(C3,9);e21=ema(C3,21);e50=ema(C3,50)
# chiusura NY 16:00 in minuti UTC per ogni M1 (EDT 20:00, EST 21:00)
dst1=usdst(m1.time).values
nyclose=np.where(dst1,1200,1260).tolist()
Ol=O.tolist();Hl=H.tolist();Ll=L.tolist();Cl=C.tolist();snml=snm.tolist();ut=utcmin.tolist();sul=sum1.tolist()
dayl=(m1.time.dt.year*10000+m1.time.dt.month*100+m1.time.dt.day).values.tolist()
MARG=0.10
def trade(j0,d,R,entry,cost,scale):
    stop=entry-d*R; one=entry+d*R; part=False; rem=1.0; res=0.0; j=j0
    m=MARG*scale
    while True:
        if j>=N-1: return res+rem*d*(Cl[j]-entry)/R-cost/R,j
        if dayl[j]!=dayl[j0] or (ut[j]>=nyclose[j] and j>j0):
            ex=Cl[j-1]; return res+rem*d*(ex-entry)/R-cost/R,j-1
        o,h,l=Ol[j],Hl[j],Ll[j]
        if part and sul[j]!=d and sul[j]!=0:   # inversione SAR confermata a M3 chiusa
            return res+rem*d*(o-entry)/R-cost/R,j
        if d==1:
            if l<=stop: ex=min(o,stop); return res+rem*(ex-entry)/R-cost/R,j
            if (not part) and h>=one: part=True;res+=0.5;rem=0.5
            if part:
                s_=snml[j]
                if s_==s_ and s_-m>stop: stop=s_-m
        else:
            if h>=stop: ex=max(o,stop); return res+rem*(entry-ex)/R-cost/R,j
            if (not part) and l<=one: part=True;res+=0.5;rem=0.5
            if part:
                s_=snml[j]
                if s_==s_ and s_+m<stop: stop=s_+m
        j+=1
open3=d3.index.values.astype('datetime64[m]')
iu=np.minimum(np.searchsorted(tt,open3),N-1)
u3=utcmin[iu]
inwin=(u3>=0)&(u3<237)
flip=np.zeros(n3,bool); flip[1:]=su[1:]!=su[:-1]
def sgn(x): return np.sign(np.nan_to_num(x))
c3s=sgn(cy3)
def recent(d,nb):
    r=np.zeros(n3,bool)
    for q in range(1,nb+1):
        sh=np.full(n3,0.0); sh[q:]=c3s[:-q]
        r|=(sh!=d)
    return r
slope50=np.zeros(n3); slope50[1:]=np.sign(np.diff(e50))
def signals(variant,stateonly=False):
    nb=3 if variant=='V6b' else 2
    out=[]
    for d in (1,-1):
        cyc=(sgn(cy3)==d)&(sgn(cy15)==d)&(sgn(cy60)==d)&recent(d,nb)
        ema_ok=(((e9>e21)&(e21>e50)&(slope50>0)) if d==1 else ((e9<e21)&(e21<e50)&(slope50<0)))
        if variant=='V6c': ema_ok=np.ones(n3,bool)
        e200ok=(C3>e200) if d==1 else (C3<e200)
        base=(st==d)&cyc&ema_ok&e200ok&inwin
        trig=(flip&(su==d)) if not stateonly else ((~flip)&(su==d))
        out+= [(int(i),d) for i in np.nonzero(base&trig)[0]]
    return sorted(out)
def run(sig,cost=0.35,cap=4.0,mincap=0.5,fixed=False):
    trades=[];busy=-1;skip=0
    for k,dd in sig:
        j0=int(i1[k])
        if j0<=busy or j0>=N-2: continue
        if tt[j0]!=c3[k]: continue
        entry=Ol[j0]; scale=1.0 if fixed else entry/3650.0
        stop=sn[k]-dd*MARG*scale; R=dd*(entry-stop)
        if R>cap*scale or R<mincap*scale: skip+=1;continue
        r,j=trade(j0,dd,R,entry,cost*scale,scale); busy=j
        trades.append((int(year[j0]),r,dd,tt[j0],cost*scale/R))
    return pd.DataFrame(trades,columns=['year','r','d','t_in','cR']),skip
def stats(t,lo=None,hi=None,t0=None,t1=None,excl=None):
    x=t
    if lo is not None: x=x[(x.year>=lo)&(x.year<=hi)]
    if t0 is not None: x=x[(x.t_in>=np.datetime64(t0))&(x.t_in<=np.datetime64(t1))]
    if excl is not None: x=x[x.t_in.dt.strftime('%Y-%m-%d')!=excl] if hasattr(x.t_in,'dt') else x
    if len(x)==0: return dict(n=0)
    gp=x.r[x.r>0].sum(); gl=-x.r[x.r<0].sum(); yr=x.groupby('year').r.sum()
    return dict(n=len(x),pf=round(float(gp/gl),3) if gl>0 else 9.99,sumR=round(float(x.r.sum()),1),win=round(float((x.r>0).mean()*100),1),yp=f'{int((yr>0).sum())}/{len(yr)}')
PER={'IS 2017.07-22':(2017,2022),'OOS 2023-24':(2023,2024),'HO 2025-26':(2025,2026)}

def cyc_arrays(ps):
    global PS
    old=PS; PS=ps
    a=(cycle(d3).values, mapto(d15,cycle(d15).values), mapto(d60,cycle(d60).values)); PS=old; return a
REF=(cy3,cy15,cy60)
def sig2(mode,arrs=REF,keep=None,rng=None):
    global c3s
    out=[]
    for d in (1,-1):
        a3,a15,a60=arrs
        if mode=='none' or mode=='rand': cyc=np.ones(n3,bool)
        elif mode=='slope':
            def sl(x):
                z=np.zeros(len(x)); z[1:]=np.sign(np.diff(np.nan_to_num(x))); return z
            cyc=(sl(a3)==d)&(sl(a15)==d)&(sl(a60)==d)
        else:
            c3s=sgn(a3)
            cyc=(sgn(a3)==d)&(sgn(a15)==d)&(sgn(a60)==d)&recent(d,2)
        ema_ok=(((e9>e21)&(e21>e50)&(slope50>0)) if d==1 else ((e9<e21)&(e21<e50)&(slope50<0)))
        e200ok=(C3>e200) if d==1 else (C3<e200)
        base=(st==d)&cyc&ema_ok&e200ok&inwin&flip&(su==d)
        idx=np.nonzero(base)[0]
        if mode=='rand': idx=idx[rng.random(len(idx))<keep]
        out+=[(int(i),d) for i in idx]
    return sorted(out)
P('# MIDA V6 - sensibilita alla definizione del ciclo (oro FTMO M1 2017.07-2026.11, costo 0,35)')
def rep(lab,sg):
    t,_=run(sg); a=stats(t,2017,2022);b=stats(t,2023,2024);c=stats(t,2025,2026)
    ok=(a.get('n',0)+b.get('n',0)>=200) and a.get('pf',0)>=1.25 and b.get('pf',0)>=1.15
    P(f'  {lab:28s} n {a.get("n",0)}/{b.get("n",0)}/{c.get("n",0)}  PF netto IS {a.get("pf")} OOS {b.get("pf")} HO {c.get("pf")}  G2 {"PASSA" if ok else "no"}')
    return a.get('pf',0),b.get('pf',0),ok
res={}
res['ref']=rep('ref (mia ricostruzione)',sig2('ref'))
res['none']=rep('nessun ciclo',sig2('none'))
res['fast']=rep('solo stocastico veloce 5,3',sig2('fast',cyc_arrays([(5,3,4.1)])))
res['slow']=rep('solo stocastico lento 75,20',sig2('slow',cyc_arrays([(75,20,4.0)])))
res['slope']=rep('pendenza invece del segno',sig2('slope'))
nref=len(sig2('ref')); nnone=len(sig2('none')); keep=nref/max(nnone,1)
P(f'  quota segnali ref/nessun ciclo = {keep:.3f} ({nref}/{nnone})')
rng=np.random.default_rng(20261223); isl=[];ool=[]
for _ in range(30):
    t,_=run(sig2('rand',keep=keep,rng=rng)); isl.append(stats(t,2017,2022).get('pf',0)); ool.append(stats(t,2023,2024).get('pf',0))
P(f'  filtro CASUALE (30 estrazioni): PF IS mediana {np.median(isl):.3f} max {max(isl):.3f} | OOS mediana {np.median(ool):.3f} max {max(ool):.3f}')
P(f"  passano G2: {[k for k,v in res.items() if v[2]]}")
P(f'tempo {round(time.time()-T0)} s')
open(OUT,'w').write('\n'.join(out))
