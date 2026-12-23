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

J=pd.read_csv('report/UBS_NOTTE/JOBS_R97.csv',sep=';')
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR97_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
def pf(v):
    v=np.array(v); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
def dd(v):
    c=np.cumsum(v); return float((np.maximum.accumulate(np.r_[0,c])[1:]-c).max()) if len(c) else 0
sets=[('DAXf','D'),('US5a','U'),('US5d','U'),('UTEg','U'),('US3c','U'),('US3f','U'),('US3h','U')]
def inwin(e,mk):
    h=e.hour*60+e.minute
    if mk=='D':
        cet=e+dt.timedelta(hours=1 if eu_dst(e) else 0); h=cet.hour*60+cet.minute; return 480<=h<570
    ny=e-dt.timedelta(hours=5 if us_dst(e) else 6); h=ny.hour*60+ny.minute; return 510<=h<600
rows=[];raw=[]
for s,mk in sets:
    for mod in ('M','T'):
        sel=[];info=[];Hs={}
        for v in 'AB':
            H,tr=data.get(s+v+mod,(None,[]))
            if H is None: info.append('MANCA'); continue
            info.append(H['qual']); Hs[v]=H
            for e,x,n in tr:
                if (v=='B')==us_dst(e): sel.append((e,x,n))
        sel.sort(key=lambda z:z[1])
        for e,x,n in sel: raw.append((s,mod,e,x,n))
        nets=[n for _,_,n in sel]
        clk=np.mean([inwin(e,mk) for e,_,_ in sel]) if sel else float('nan')
        def sl(a,b): return [n for e,_,n in sel if a<=e<b]
        D=dt.datetime
        w25=sl(D(2025,1,1),D(2026,12,1)); w2509=sl(D(2025,1,1),D(2025,10,1)); w2526=sl(D(2025,10,1),D(2026,12,1))
        rows.append(dict(set=s,mod=mod,qual='/'.join(info),op=len(nets),pf=pf(nets),netto=sum(nets),dd=dd(nets),clock=clk,
            op25=len(w25),pf25=pf(w25),op2509=len(w2509),pf2509=pf(w2509),op2526=len(w2526),pf2526=pf(w2526),dd25=dd(w25)))
R=pd.DataFrame(rows); pd.set_option('display.width',250); print(R.round(2).to_string())
R.to_csv('report/UBS_NOTTE/RISULTATI_R97_2026-12-23.csv',sep=';',index=False)
pd.DataFrame(raw,columns=['set','mod','entry','exit','net']).to_csv('report/UBS_NOTTE/TRADES_R97_2026-12-23.csv',sep=';',index=False)
print('--- versione giusta contro sbagliata (1 minuto) ---')
for s,mk in sets:
    for v in 'AB':
        H,tr=data[s+v+'M']; ok=[n for e,x,n in tr if (v=='B')==us_dst(e)]; ko=[n for e,x,n in tr if (v=='B')!=us_dst(e)]
        print(s,v,'giusta op',len(ok),'PF %.2f'%pf(ok),'| sbagliata op',len(ko),'PF %.2f'%pf(ko), '| head',H['op'],H['qual'])
