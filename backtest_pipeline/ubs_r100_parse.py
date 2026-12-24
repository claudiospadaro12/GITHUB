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
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,1),dt.time(7)); b=dt.datetime.combine(nth_sunday(y,11,0),dt.time(6)); return a<=u<b
J=pd.read_csv('report/UBS_NOTTE/JOBS_R100.csv',sep=';')
E=pd.read_csv('report/UBS_NOTTE/R100_ELENCO_2026-12-23.csv',sep=';').set_index('chiave')
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR100_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
def pf(v):
    v=np.array(v); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
def dd(v):
    c=np.cumsum(v); return float((np.maximum.accumulate(np.r_[0,c])[1:]-c).max()) if len(c) else 0
def top3(v):
    v=sorted(v)[:-3]; return pf(v) if len(v)>2 else float('nan')
def wk(tr):
    return np.mean([x.date()>e.date() and (x.weekday()==5 or (x-e).days>=2 or (e.weekday()==4 and x.weekday() in (5,6,0))) or (e.weekday()==4 and x.weekday()!=4) for e,x,_ in tr]) if tr else float('nan')
sets=[]
for k in E.index:
    kk=k[:-1] if k in ('U5bA','U5bB','U5cA','U5cB') else k
    if kk not in sets: sets.append(kk)
rows=[]; raw=[]
D=dt.datetime
for s in sets:
    ver=['A','B'] if s in ('U5b','U5c') else ['']
    res={}
    for mod in 'MT':
        sel=[];qual=[]; heads=[]
        for v in ver:
            H,tr=data.get(s+v+mod,(None,[]))
            if H is None: qual.append('MANCA'); continue
            qual.append(H['qual']); heads.append(H)
            for e,x,n in tr:
                if v=='' or (v=='B')==us_dst(e): sel.append((e,x,n))
        sel.sort(key=lambda z:z[1])
        for e,x,n in sel: raw.append((s,mod,e,x,n))
        nets=[n for _,_,n in sel]
        w25=[n for e,_,n in sel if e<D(2026,1,1)]; w26=[n for e,_,n in sel if e>=D(2026,1,1)]
        short=np.mean([(x-e).total_seconds()<120 for e,x,_ in sel]) if sel else float('nan')
        wkd=np.mean([ (x.date()-e.date()).days>0 and ((e.weekday()*1+ (x.date()-e.date()).days)>=5) for e,x,_ in sel]) if sel else float('nan')
        res[mod]=dict(op=len(nets),pf=pf(nets),netto=sum(nets),dd=dd(nets),qual='/'.join(qual),pf25=pf(w25),n25=sum(w25),pf26=pf(w26),n26=sum(w26),top3=top3(nets),short=short,wk=wkd,hop=[h['op'] for h in heads])
    M,T=res['M'],res['T']
    d1=E.loc[s if s in E.index else s+'A','tf']=='D1'
    minop=15 if d1 else 50
    g1=(T['pf']>=1.15) and T['op']>=minop; ratio=T['pf']/M['pf'] if M['pf']==M['pf'] and M['pf']>0 else float('nan')
    g2=ratio>=0.75; g3=M['pf']>=1.20
    rows.append(dict(set=s,tf=E.loc[s if s in E.index else s+'A','tf'],opM=M['op'],pfM=M['pf'],opT=T['op'],pfT=T['pf'],ratio=ratio,nettoT=T['netto'],ddT=T['dd'],pfT_25=T['pf25'],nT25=T['n25'],pfT_26=T['pf26'],nT26=T['n26'],top3T=T['top3'],shortT=T['short'],wkT=T['wk'],qual=T['qual'],g1=g1,g2=g2,g3=g3,passa=g1 and g2 and g3))
R=pd.DataFrame(rows); pd.set_option('display.width',280); pd.set_option('display.max_columns',40)
print(R.round(2).to_string())
R.to_csv('report/UBS_NOTTE/RISULTATI_R100_2026-12-24.csv',sep=';',index=False)
pd.DataFrame(raw,columns=['set','mod','entry','exit','net']).to_csv('report/UBS_NOTTE/TRADES_R100_2026-12-24.csv',sep=';',index=False)
print('\nPASSANO:',list(R[R.passa].set))
print('--- versione giusta contro sbagliata US500b/c (M) ---')
for s in ('U5b','U5c'):
    for v in 'AB':
        H,tr=data[s+v+'M']; ok=[n for e,x,n in tr if (v=='B')==us_dst(e)]; ko=[n for e,x,n in tr if (v=='B')!=us_dst(e)]
        print(s,v,'giusta op',len(ok),'PF %.2f'%pf(ok),'| sbagliata op',len(ko),'PF %.2f'%pf(ko),'| head',H['op'],H['qual'])
