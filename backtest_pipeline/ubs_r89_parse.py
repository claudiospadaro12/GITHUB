# Parser R89: python3 -I backtest_pipeline/ubs_r88_parse.py <cartella_estratta/>  (da root repo)
import glob,re,sys,collections,datetime as dt
import pandas as pd, numpy as np
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>[\d.]+</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def head(t):
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'\|([^|]*)\|',s); return m.group(1) if m else None
    dd=g('Equità Drawdown Massima:')
    return dict(qual=g('Qualità dello Storico:'),dd=num(dd.split('(')[1].rstrip(')')) if dd and '(' in dd else float('nan'),
      pf=num(g('Fattore di Profitto:')) if g('Fattore di Profitto:') else float('nan'),op=int(g('Numero di Operazioni di Trading Totali:') or 0),
      netto=num(g('Profitto Totale Netto:')) if g('Profitto Totale Netto:') else float('nan'))
def trades(h):
    t=open(h,'rb').read().decode('utf-16'); H=head(t)
    opens=collections.defaultdict(list); out=[]
    for m in rx.finditer(t):
        ts=dt.datetime.strptime(m.group(1),'%Y.%m.%d %H:%M:%S'); typ,dr=m.group(2),m.group(3)
        net=sum(num(x) for x in m.groups()[3:])
        if dr=='in': opens[typ].append((ts,net))
        else:
            k='sell' if typ=='buy' else 'buy'
            e,nin=opens[k].pop(0) if opens[k] else (ts,0.0)
            out.append((e,ts,net+nin))
    return H,out
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,1),dt.time(7)); b=dt.datetime.combine(nth_sunday(y,11,0),dt.time(6)); return a<=u<b
def pf(v):
    v=np.array(v); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
def dd(v):
    c=np.cumsum(v); return float((np.maximum.accumulate(np.r_[0,c])[1:]-c).max()) if len(c) else 0
def wk(tr): # operazioni che attraversano un sabato
    n=0
    for e,x,_ in tr:
        d=e.date()
        while d<=x.date():
            if d.weekday()==5: n+=1; break
            d+=dt.timedelta(1)
    return n

# direzione: ricostruita a parte
rx2=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>in</td>')
def entries(h):
    t=open(h,'rb').read().decode('utf-16')
    return [(dt.datetime.strptime(a,'%Y.%m.%d %H:%M:%S'),b) for a,b in rx2.findall(t)]
def hol(d):
    return (d.month==12 and d.day>=23) or (d.month==1 and d.day<=3) or (d.month==7 and d.day in(3,4,5)) or d.isoformat() in ('2013-03-29','2014-04-18','2015-04-03','2016-03-25','2017-04-14','2018-03-30','2019-04-19','2020-04-10','2021-04-02','2022-04-15','2023-04-07','2024-03-29','2025-04-18','2026-04-03')
def wk_nh(tr):
    n=0
    for e,x,_ in tr:
        d=e.date()
        while d<=x.date():
            if d.weekday()==5 and not hol(d): n+=1; break
            d+=dt.timedelta(1)
    return n
J=pd.read_csv('report/UBS_NOTTE/JOBS_R89.csv',sep=';')
data={};ent={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR89_%s_M*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[]); ent[r.job]=entries(h[0]) if h else []
def common(a,b):
    if not a: return float('nan')
    return 100*sum(1 for t,d in a if any(d==d2 and abs((t-t2).total_seconds())<=300 for t2,d2 in b))/len(a)
rows=[]
for j,(H,tr) in data.items():
    if H is None: rows.append(dict(job=j,op=-1)); continue
    n=[x for _,_,x in tr]
    rows.append(dict(job=j,qual=H['qual'],op_h=H['op'],op=len(n),pf_h=H['pf'],pf=pf(n),netto=sum(n),dd_pct=H['dd'],wk_non_fest=wk_nh(tr),
      comuni_pct=common(ent[j],ent.get('C0T',[])) if j[-1]=='T' and j!='C0T' else float('nan')))
R=pd.DataFrame(rows); pd.set_option('display.width',250); print(R.round(2).to_string())
R.to_csv('report/UBS_NOTTE/RISULTATI_R89_2026-12-21.csv',sep=';',index=False)
D=R.set_index('job')
print('--- C0T vs R88 EUT (39 op, PF 2,10, +1048) ---', D.loc['C0T',['op','pf','netto']].tolist())
cA,cB,cT=1.26,1.83,D.loc['C0T','pf']
us=[]
for k in range(1,7):
    a,b,t=D.loc['V%dA'%k],D.loc['V%dB'%k],D.loc['V%dT'%k]
    ok=a.pf>=1.15 and a.op>=60 and b.pf>=1.15 and b.op>=60 and t.pf>=1.15 and t.op>=25 and t.pf>=0.75*cT
    us.append(ok); print('V%d'%k,'A %.2f/%d B %.2f/%d T %.2f/%d'%(a.pf,a.op,b.pf,b.op,t.pf,t.op),'utilizzabile' if ok else 'NO','comuni T %.0f%%'%t.comuni_pct)
print('utilizzabili',sum(us),'/6')
print('mediana PF varianti A %.2f (ctrl 1,26)  B %.2f (ctrl 1,83)  T %.2f (ctrl %.2f)'%tuple([np.median([D.loc['V%d%s'%(k,w),'pf'] for k in range(1,7)]) for w in 'ABT'][:3]+[cT]) if False else '')
for w,c in (('A',cA),('B',cB),('T',cT)):
    print('mediana PF varianti',w,'%.2f'%np.median([D.loc['V%d%s'%(k,w),'pf'] for k in range(1,7)]),'ctrl',c)
print('mediana comuni T %.0f%%'%np.nanmedian([D.loc['V%dT'%k,'comuni_pct'] for k in range(1,7)]))
print('--- F (venerdi) ---')
refop={'A':195,'B':155,'T':D.loc['C0T','op']}
for w in 'ABT':
    f=D.loc['F'+w]; print('F'+w,'op %d (%.0f%% del controllo) PF %.2f DD %.2f%% wk_non_fest %d netto %.0f'%(f.op,100*f.op/refop[w],f.pf,f.dd_pct,f.wk_non_fest,f.netto))
