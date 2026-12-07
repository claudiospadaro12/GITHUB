"""Controllo con ingressi casuali per nas100_H1_L (USTEC H1, set di Wim; varianti R31). APPROSSIMATO: dati NASUSD M1 HistData (ora NY -> BCM GMT+1),
uscite del set replicate a mano. Passo 1 fedelta (entrate REALI del tester con le uscite approssimate), passo 2 null (ingressi casuali).
Uso: python3 -I nas100l_null.py <cartella r31> <out.txt>"""
import sys,re,glob,numpy as np,pandas as pd
B=sys.argv[1]; OUT=sys.argv[2] if len(sys.argv)>2 else None
lines=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); lines.append(s)
# parametri del set (punti 0,01): Exit_stop 23000, Exit_limit 18000, TrailSL_Start 6600, TrailSL_size 9000
SL,TP,TS,TZ=230.0,180.0,66.0,90.0
def deals(job):
    t=open(glob.glob(B+'UBSR31_%s_*/*/report/*.htm'%job)[0],'rb').read().decode('utf-16'); ins=[];outs=[]
    for r in re.findall(r'<tr[^>]*>(.*?)</tr>',t,re.S):
        c=[re.sub(r'<[^>]+>','',x).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',r,re.S)]
        if len(c)>=13 and re.match(r'\d{4}\.\d\d\.\d\d \d',c[0]) and c[4] in('in','out'):
            ts=pd.Timestamp(c[0].replace('.','-',2)); px=float(c[6].replace(' ','')); pr=float(c[10].replace(' ',''))+float(c[8].replace(' ',''))+float(c[9].replace(' ',''))
            (ins if c[4]=='in' else outs).append((ts,c[3],px,pr))
    return ins,outs
def pf(x):
    x=np.asarray(x,float); w=x[x>0].sum(); l=-x[x<0].sum(); return w/l if l>0 else np.nan
# dati
fs=[f for y in (2024,2025,2026) for f in glob.glob('/tmp/idx/NASUSD_M1_%d/NASUSD_M1_%d.csv'%(y,y))]
d=pd.concat([pd.read_csv(f) for f in sorted(fs)]); d['t']=pd.to_datetime(d['Time'],format='%Y.%m.%d %H:%M')
# NY -> BCM (UTC+1): +6h con ora solare USA, +5h con ora legale USA
def us_dst(ts):
    y=ts.dt.year; 
    m=pd.Timestamp
    out=np.zeros(len(ts),bool)
    for yy in y.unique():
        a=pd.Timestamp(yy,3,1); a=a+pd.Timedelta(days=(6-a.weekday())%7+7); z=pd.Timestamp(yy,11,1); z=z+pd.Timedelta(days=(6-z.weekday())%7)
        mk=(y==yy).values&(ts>=a+pd.Timedelta(hours=2)).values&(ts<z+pd.Timedelta(hours=2)).values; out|=mk
    return out
dst=us_dst(d['t']); d['b']=d['t']+pd.to_timedelta(np.where(dst,5,6),unit='h'); d=d.drop_duplicates('b').set_index('b').sort_index()
O=d.Open.values; H=d.High.values; L=d.Low.values; C=d.Close.values; idx=d.index
def run(i0,side,e=None,maxbars=60*24*3):
    e=O[i0] if e is None else e; sl=e-side*SL; tp=e+side*TP
    for j in range(i0,min(i0+maxbars,len(O))):
        hi,lo=H[j],L[j]
        if side==1:
            if lo<=sl: return sl-e
            if hi>=tp: return TP
            if hi-e>=TS: sl=max(sl,hi-TZ)
        else:
            if hi>=sl: return e-sl
            if lo<=tp: return TP
            if e-lo>=TS: sl=min(sl,lo+TZ)
    return side*(C[min(i0+maxbars,len(C)-1)]-e)
COST=0.5  # punti-indice per operazione (spread+slippage, stima; dichiarata)
def ev(job):
    ins,outs=deals(job); n=len(ins); real=pf([o[3] for o in outs])
    pos=idx.searchsorted(pd.DatetimeIndex([i[0] for i in ins]).floor('min'))
    # fedelta: entrate reali, prezzo reale, uscite approssimate
    sim=[];
    for (ts,tp,px,_),p in zip(ins,pos):
        if p>=len(O): continue
        sd=1 if tp=='buy' else -1; sim.append(run(int(p),sd,px)-COST)
    return ins,outs,real,pf(sim),sim,pos
P('nas100_H1_L controllo con ingressi casuali (approssimato, M1 HistData, uscite replicate a mano: SL 230 / TP 180 / trail start 66 size 90 punti-indice, costo 0,5)')
rng=np.random.default_rng(20261207); ND=400
for job,lab in (('N0T','tick 2025-26'),('N0W','1 minuto 2024-26')):
    ins,outs,real,fsim,sim,pos=ev(job)
    P('\n== %s (%s): operazioni tester %d, PF tester %.2f (netto uscite), PF entrate reali con uscite approssimate %.2f (n=%d)'%(job,lab,len(ins),real,fsim,len(sim)))
    # distribuzione oraria e lato
    ts=pd.DatetimeIndex([i[0] for i in ins]); hrs=ts.hour.values; pl=np.mean([i[1]=='buy' for i in ins])
    lo=pd.Timestamp('2025-01-01') if job=='N0T' else pd.Timestamp('2024-09-26'); hi=pd.Timestamp('2026-11-13')
    ok=(idx>=lo)&(idx<=hi)&(idx.dayofweek<5)
    cand={h:np.where(ok&(idx.hour==h))[0] for h in range(24)}
    nul=[];nul5=[]
    for _ in range(ND):
        x=[];x5=[]
        for h in rng.choice(hrs,len(hrs)):
            c=cand[h]; i=int(c[rng.integers(len(c))]); x.append(run(i,1 if rng.random()<pl else -1)-COST); x5.append(run(i,1 if rng.random()<0.5 else -1)-COST)
        nul.append(pf(x)); nul5.append(pf(x5))
    nul=np.array(nul); nul5=np.array(nul5)
    P('lato long reale %.0f%%; null (stesse ore, lato casuale con la stessa quota): PF mediano %.2f p5 %.2f p95 %.2f p99 %.2f max %.2f'%(100*pl,np.median(nul),np.percentile(nul,5),np.percentile(nul,95),np.percentile(nul,99),nul.max()))
    P('rango del reale simulato (entrate reali, uscite approssimate) %.2f: %.1f%% dei casuali sotto | del PF tester %.2f: %.1f%%'%(fsim,100*(nul<fsim).mean(),real,100*(nul<real).mean()))
    P('null lato 50/50: mediana %.2f p95 %.2f max %.2f'%(np.median(nul5),np.percentile(nul5,95),nul5.max()))
if OUT: open(OUT,'w').write('\n'.join(lines)+'\n')
