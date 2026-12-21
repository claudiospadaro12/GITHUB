# Midas V5 collega (M3, 00-04 UTC). Criteri: report/MIDA_COLLEGA_M3_CRITERI_2026-12-23.md
import sys, time, numpy as np, pandas as pd
DIR='/tmp/claude-0/s/543974571352/scratchpad/oro/x'
OUT='/home/user/GITHUB/report/MIDA_COLLEGA_V6S_RISULTATI_2026-12-23.txt'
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
def eudst(ts):
    y=ts.dt.year
    def lastsun(mo):
        d=pd.to_datetime(y.astype(str)+f'-{mo:02d}-31')
        return d-pd.to_timedelta((d.dt.dayofweek+1)%7,unit='D')
    a=lastsun(3)+pd.Timedelta(hours=1); b=lastsun(10)+pd.Timedelta(hours=1)
    return ((ts>=a)&(ts<b)).values
eu3=eudst(m1.utc.iloc[iu].reset_index(drop=True)) if False else eudst(pd.Series(m1.utc.values[iu]))
sh=np.where(eu3,120,60)
inwin=(u3>=sh)&(u3<sh+237)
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
P('# MIDA V6S finestra stagionale (02-06 UTC estate EU / 01-05 inverno) - oro FTMO M1 2017.07-2026.11, orologio UTC, costo 0,35 $/oncia a giro, ciclo RICOSTRUITO')
res={}
for var in ['V6a','V6b','V6c']:
    sg=signals(var); t,sk=run(sg); res[var]=t; tg,_=run(sg,cost=0.0); t2,_=run(sg,cost=0.70); tl,_=run(sg,cost=0.20); tf,_=run(sg,fixed=True)
    P(f'\n## {var}: segnali {len(sg)} scartati stop {sk}')
    for k,(a,b) in PER.items(): P(f'  {k}: NETTO {stats(t,a,b)} | LORDO PF {stats(tg,a,b).get("pf")} | x2 PF {stats(t2,a,b).get("pf")} | costo0,20 PF {stats(tl,a,b).get("pf")} | USD fissi PF {stats(tf,a,b).get("pf")}')
    w=t[t.t_in.dt.strftime('%Y-%m-%d')!='2026-07-03'] if len(t) else t
    wg=tg[tg.t_in.dt.strftime('%Y-%m-%d')!='2026-07-03'] if len(tg) else tg
    P('  REPLICA finestra collega 2026-02-11..2026-12-17 (3 luglio escluso): NETTO '+str(stats(w,t0='2026-02-11',t1='2026-12-17'))+' | LORDO '+str(stats(wg,t0='2026-02-11',t1='2026-12-17')))
    P(f'  tutto: {stats(t)}  costo/R mediano {t.cR.median():.3f}')
    P('  per anno PF: '+' '.join(f'{y}:{stats(t,y,y).get("pf")}({stats(t,y,y).get("n")})' for y in range(2017,2027)))
    P(f'  long/short n: {int((t.d==1).sum())}/{int((t.d==-1).sum())}')
# controllo ingressi casuali per V6a
rng=np.random.default_rng(20261223)
pool=signals('V6a',stateonly=True)
pyear=np.array([year[min(int(i1[k]),N-1)] for k,_ in pool])
P(f'\n## Controllo ingressi casuali V6a (pool {len(pool)} barre con stesso stato, senza flip)')
for lab,(a,b) in list(PER.items())[:2]:
    n=int(((res['V6a'].year>=a)&(res['V6a'].year<=b)).sum()); sel=np.nonzero((pyear>=a)&(pyear<=b))[0]
    if n<10 or len(sel)<2*n: P(f'  {lab}: n {n} / pool {len(sel)} troppo piccolo'); continue
    pfs=[]
    for _ in range(200):
        take=rng.choice(sel,size=min(len(sel),int(n*4)),replace=False)
        t,_=run(sorted([pool[q] for q in take])); t=t.head(n)
        if len(t)<0.7*n: continue
        gp=t.r[t.r>0].sum(); gl=-t.r[t.r<0].sum(); pfs.append(gp/gl if gl>0 else 9.99)
    pr=stats(res['V6a'],a,b).get('pf',0)
    if pfs: P(f'  {lab}: PF reale {pr} casuale mediana {np.median(pfs):.3f} p95 {np.percentile(pfs,95):.3f} rango {100*np.mean(np.array(pfs)<pr):.0f} ({len(pfs)} estrazioni valide)')
    else: P(f'  {lab}: nessuna estrazione valida')

import csv,io
rows=[l for l in open('/tmp/claude-0/s/543974571352/scratchpad/midx/Confronto_orari.csv').read().splitlines()[1:]]
her=[pd.Timestamp(r.split(',')[0]) for r in rows]
tv=res['V6a'].t_in
ok=0; ok3=0
for h in her:
    # ora server BCM = UTC+1 fisso -> UTC = h-1h; la nostra t_in e orologio FTMO; convertire: utc->ftmo
    utc=h-pd.Timedelta(hours=1)
    ft=utc+pd.Timedelta(hours=3 if bool(usdst(pd.Series([utc])).iloc[0]) else 2)
    dmin=(tv-ft).abs().min()
    if dmin<=pd.Timedelta(minutes=3): ok3+=1
    if dmin<=pd.Timedelta(minutes=9): ok+=1
P(f'\n## Coincidenza con i 18 ingressi della collega: entro 3 min {ok3}/18, entro 9 min {ok}/18 (nostri ingressi V6a in tutto lo storico)')
P(f'\ntempo {round(time.time()-T0)} s')
open(OUT,'w').write('\n'.join(out))
