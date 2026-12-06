import glob,re,sys,collections,datetime as dt
import pandas as pd, numpy as np
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>[\d.]+</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def head(t):
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'\|([^|]*)\|',s).group(1)
    return dict(qual=g('Qualità dello Storico:'),dd=num(g('Equità Drawdown Massima:').split('(')[1].rstrip(')')),pf=num(g('Fattore di Profitto:')),op=int(g('Numero di Operazioni di Trading Totali:')),netto=num(g('Profitto Totale Netto:')))
def trades(h):
    t=open(h,'rb').read().decode('utf-16'); H=head(t)
    opens=collections.defaultdict(list); out=[]
    for m in rx.finditer(t):
        ts=dt.datetime.strptime(m.group(1),'%Y.%m.%d %H:%M:%S'); typ,dr=m.group(2),m.group(3)
        net=sum(num(x) for x in m.groups()[3:])
        if dr=='in': opens[typ].append(ts)
        else:
            k='sell' if typ=='buy' else 'buy'
            e=opens[k].pop(0) if opens[k] else ts
            out.append((e,ts,net))
    return H,out
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
def eu_dst(t):  # t = ora server (GMT+1) ; UTC = t-1h
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,-1),dt.time(1)); b=dt.datetime.combine(nth_sunday(y,10,-1),dt.time(1)); return a<=u<b
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,1),dt.time(7)); b=dt.datetime.combine(nth_sunday(y,11,0),dt.time(6)); return a<=u<b
J=pd.read_csv('report/UBS_NOTTE/JOBS_R30.csv',sep=';')
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR30_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
def pf(v):
    v=np.array(v); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
def dd(v):
    c=np.cumsum(v); return float((np.maximum.accumulate(np.r_[0,c])[1:]-c).max()) if len(c) else 0
sets=[('DAXa','D','WS'),('DAXc','D','WS'),('US5c','U','WS'),('UTEa','U','WS'),('V5aN','-','N'),('V5cN','-','N'),('NaGN','-','N'),('NaLN','-','N')]
rows=[];raw=[]
for s,mk,vv in sets:
    for mod in ('M','T'):
        sel=[];info=[]
        for v in vv:
            key=s[:4] if vv=='N' else s
            job=(s[:-1]+v if vv=='N' else s+v)+mod if False else None
        if vv=='N': jobs=[(s,'N')]
        else: jobs=[(s+'W','W'),(s+'S','S')]
        for jn,ver in jobs:
            H,tr=data.get(jn+mod,(None,[]))
            if H is None: info.append('MANCA'); continue
            if ver=='N': sel+=tr; info.append(H['qual'])
            else:
                for e,x,n in tr:
                    dst=eu_dst(e) if mk=='D' else us_dst(e)
                    if (ver=='S')==dst: sel.append((e,x,n))
                info.append(H['qual'])
        sel.sort(key=lambda z:z[1])
        for e,x,n in sel: raw.append((s,mod,e,x,n))
        nets=[n for _,_,n in sel]
        w=[n for e,_,n in sel if e>=dt.datetime(2025,1,1)]
        rows.append(dict(set=s,mod=mod,qual='/'.join(info),op=len(nets),pf=pf(nets),netto=sum(nets),dd=dd(nets),op25=len(w),pf25=pf(w),dd25=dd(w),netto25=sum(w)))
R=pd.DataFrame(rows); pd.set_option('display.width',200); print(R.round(2).to_string())
R.to_csv('report/UBS_NOTTE/RISULTATI_R30_2026-12-06.csv',sep=';',index=False)
pd.DataFrame(raw,columns=['set','mod','entry','exit','net']).to_csv('report/UBS_NOTTE/TRADES_R30_2026-12-06.csv',sep=';',index=False)
# versione sbagliata (previsione P2)
print('--- versione per stagione: giusta contro sbagliata (operazioni 1 minuto, PF) ---')
for s,mk,vv in sets:
    if vv=='N': continue
    for ver in 'WS':
        H,tr=data[s+ver+'M']; ok=[];ko=[]
        for e,x,n in tr:
            dst=eu_dst(e) if mk=='D' else us_dst(e); (ok if (ver=='S')==dst else ko).append(n)
        print(s,ver,'giusta op',len(ok),'PF %.2f net %.0f'%(pf(ok),sum(ok)),'| sbagliata op',len(ko),'PF %.2f net %.0f'%(pf(ko),sum(ko)))
