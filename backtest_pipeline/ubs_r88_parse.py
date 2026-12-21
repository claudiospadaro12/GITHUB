# Parser R88: python3 -I backtest_pipeline/ubs_r88_parse.py <cartella_estratta/>  (da root repo)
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
J=pd.read_csv('report/UBS_NOTTE/JOBS_R88.csv',sep=';')
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR88_%s_M*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
rows=[]
for j,(H,tr) in data.items():
    if H is None: rows.append(dict(job=j,op=-1)); continue
    n=[x for _,_,x in tr]
    rows.append(dict(job=j,qual=H['qual'],op_h=H['op'],op=len(n),pf_h=H['pf'],pf=pf(n),netto=sum(n),dd_pct=H['dd'],wk=wk(tr),wkp=100*wk(tr)/max(len(n),1),
      first=min(e for e,_,_ in tr).date() if tr else None,last=max(x for _,x,_ in tr).date() if tr else None))
R=pd.DataFrame(rows); pd.set_option('display.width',250); print(R.round(2).to_string())
R.to_csv('report/UBS_NOTTE/RISULTATI_R88_2026-12-21.csv',sep=';',index=False)
print('--- GER40: versione per stagione (data USA DST) ---')
for mod,(a,b) in {'M':('DEAM','DEBM'),'T':('DEAT','DEBT')}.items():
    sel=[];ok_o=[];ko_o=[]
    for v,j in (('A',a),('B',b)):
        for e,x,n in data[j][1]:
            if (v=='B')==us_dst(e): sel.append((e,x,n)); ok_o.append(n)
            else: ko_o.append(n)
    sel.sort(key=lambda z:z[1]); n=[z[2] for z in sel]
    print(mod,'per stagione op',len(n),'PF %.2f'%pf(n),'netto %.0f'%sum(n),'DD %.0f'%dd(n),'wk',wk(sel),'| versione sbagliata op',len(ko_o),'PF %.2f'%pf(ko_o))
    for y in (2024,2025,2026):
        q=[z[2] for z in sel if z[0].year==y]; print('   ',y,len(q),'PF %.2f'%pf(q))
# EURUSD/USDJPY per anno
for j in ('EUA','EUB','EUT','UJA','UJB','UJT'):
    H,tr=data[j]
    if not tr: continue
    byy=collections.defaultdict(list)
    for e,x,n in tr: byy[e.year].append(n)
    print(j,' '.join('%d:%.2f(%d)'%(y,pf(v),len(v)) for y,v in sorted(byy.items())))
print('--- robustezza (senza i 3 migliori, per semestre) ---')
for j in ('EUT','EUB','EUA','X2M','X2T','X6M','X6T','USM','UST'):
    H,tr=data[j]; n=np.array([x for _,_,x in tr]); s=np.sort(n)[::-1]
    sen=n.tolist()
    for v in s[:3]: sen.remove(v)
    hh=collections.defaultdict(list)
    for e,x,v in tr: hh['%d%s'%(e.year,'a' if e.month<=6 else 'b')].append(v)
    print(j,'PF %.2f'%pf(n),'senza top3 %.2f'%pf(sen),'top3 = %.0f%% del netto'%(100*s[:3].sum()/n.sum()) if n.sum()>0 else '', ' '.join('%s:%.2f(%d)'%(k,pf(v),len(v)) for k,v in sorted(hh.items())))
