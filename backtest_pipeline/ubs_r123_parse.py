# Parser R123: leve su DaxZoe (DAX_a MEDIO). Uso: python3 -I backtest_pipeline/ubs_r122_parse.py <cartella_estratta/> [data]  (da /home/user/GITHUB)
import glob,re,sys,collections,datetime as dt,os,statistics
import numpy as np, pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-29'
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def head(t):
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    dd=g('Equità Drawdown Massima'); 
    return dict(qual=g('Qualità dello Storico:'),pf=num(g('Fattore di Profitto:')),op=int(g('Numero di Operazioni di Trading Totali:')),netto=num(g('Profitto Totale Netto:')),dd=num(dd.split('(')[0]))
def trades(h):
    t=open(h,'rb').read().decode('utf-16'); H=head(t)
    opens=collections.defaultdict(list); out=[]
    for m in rx.finditer(t):
        ts=dt.datetime.strptime(m.group(1),'%Y.%m.%d %H:%M:%S'); typ,dr=m.group(2),m.group(3); vol=float(m.group(4))
        net=sum(num(x) for x in m.groups()[5:])
        if dr=='in': opens[typ].append((ts,vol))
        else:
            k='sell' if typ=='buy' else 'buy'
            if opens[k]: e,v=opens[k].pop(0)
            else: e,v=ts,vol
            out.append(dict(entry=e,exit=ts,dir=k,vol=v,net=net))
    return H,out
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,1),dt.time(7)); b=dt.datetime.combine(nth_sunday(y,11,0),dt.time(6)); return a<=u<b
def eu_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,-1),dt.time(1)); b=dt.datetime.combine(nth_sunday(y,10,-1),dt.time(1)); return a<=u<b
def cet(t): return t+dt.timedelta(hours=1 if eu_dst(t) else 0)
def pf(v):
    v=np.array(v,float)
    if len(v)==0: return float('nan')
    g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')

J=pd.read_csv('report/UBS_NOTTE/JOBS_R123.csv',sep=';')
LV=pd.read_csv('report/UBS_NOTTE/LEVE_R123.csv',sep=';')
print(LV.columns.tolist())
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR123_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
print('passate valide',sum(1 for v in data.values() if v[0] is not None),'/',len(J))
def sel(g):
    out=[]
    for v in 'AB':
        H,tr=data.get(g+v,(None,[]))
        if H is None: continue
        for t in tr:
            if (v=='B')==us_dst(t['entry']): out.append(dict(t,ver=v))
    return out
D=dt.datetime
def stats(tr):
    n=[t['net'] for t in tr]
    h1=[t['net'] for t in tr if t['entry']<D(2023,1,1)]; h2=[t['net'] for t in tr if t['entry']>=D(2023,1,1)]
    yp=sum(1 for y in range(2019,2026) if sum(t['net'] for t in tr if t['entry'].year==y)>0)
    ypf=sum(1 for y in range(2019,2026) if pf([t['net'] for t in tr if t['entry'].year==y])>1)
    return dict(n=len(tr),pf=pf(n),net=sum(n),pf1=pf(h1),pf2=pf(h2),ypf=ypf)
C=sel('C0'); sc=stats(C)
print('CONTROLLO C0: op %d (603-641), PF %.3f (1,28-1,34), netto %.0f, PF 19-22 %.2f, 23-25 %.2f, anni PF>1 %d'%(sc['n'],sc['pf'],sc['net'],sc['pf1'],sc['pf2'],sc['ypf']))
for v in 'AB':
    H=data['C0'+v][0]; print('report C0%s: qual %s op %d PF %.2f netto %.0f DDeq %.0f'%(v,H['qual'],H['op'],H['pf'],H['netto'],H['dd']))
rows=[]
for g,gr in J[J.job.str.match(r'L\d+A')].groupby('gruppo'):
    L=g.replace('R123_','')
for _,r in J[J.job.str.endswith('A')&J.job.str.startswith('L')].iterrows():
    k=r.job[:-1]; T=sel(k); s=stats(T)
    cand=(s['pf']>=sc['pf']+0.10 and s['n']>=0.7*sc['n'] and s['pf1']>=sc['pf1']-0.05 and s['pf2']>=sc['pf2']-0.05 and s['ypf']>=6)
    rows.append(dict(leva=k,imp=r.imp,**s,dPF=s['pf']-sc['pf'],opr=s['n']/sc['n'],netr=s['net']/sc['net'],cand=cand))
R=pd.DataFrame(rows); pd.set_option('display.width',250)
print(R.round(3).to_string(index=False))
R.to_csv('report/UBS_NOTTE/RISULTATI_R123_%s.csv'%DATA,sep=';',index=False)
print('candidate:',R[R.cand].leva.tolist())
print('P2 >=1 cand:',R.cand.sum()>=1,'| P3 >=3:',R.cand.sum()>=3,'| P5 inerti(|dPF|<0.02):',(R.dPF.abs()<0.02).sum(),'| P6 dPF>=0.05:',(R.dPF>=0.05).sum(),'| P8 dPF<-0.10:',(R.dPF<-0.10).sum())
print('P9 migliora >=0.10 ma meta peggiora >0.05:',[x.leva for _,x in R.iterrows() if x.dPF>=0.10 and (x.pf1<sc['pf1']-0.05 or x.pf2<sc['pf2']-0.05)])
