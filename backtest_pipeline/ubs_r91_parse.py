import glob,re,sys,collections
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R91.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR91_%s_*/*/report/*.htm'%r.job)
    if not g_: rows.append(dict(job=r.job,set=r.file.replace('.set',''),tf=r.tf,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    ddraw=g('Equità Drawdown Massima'); q=re.search(r'(\d+)',g('Qualità dello Storico'))
    yr=collections.defaultdict(float); pn=[]; wk=0
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups()
        if io=='out':
            v=num(c)+num(sw)+num(p); yr[ts[:4]]+=v; pn.append(v)
    pn_s=sorted(pn,reverse=True)
    def pf(l):
        w=sum(x for x in l if x>0); L=-sum(x for x in l if x<0); return w/L if L>0 else float('inf')
    pf3=pf(pn_s[3:]) if len(pn_s)>3 else float('nan')
    ops=int(g('Numero di Operazioni di Trading Totali') or 0)
    rows.append(dict(job=r.job,set=r.file.replace('.set','')[:34],tf=r.tf,ok=1,pf=num(g('Fattore di Profitto') or '0'),op=ops,net=num(g('Profitto Totale Netto') or '0'),dd_pct=num(ddraw.split('(')[0])/1000 if ddraw else -1,qual=float(q.group(1)) if q else -1,pf3=pf3,**{'y'+k:round(v) for k,v in yr.items()}))
R=pd.DataFrame(rows); print('valide',int(R.ok.sum()),'/',len(R))
pd.set_option('display.width',250)
print(R.round(2).to_string(index=False))
R.to_csv('report/UBS_NOTTE/RISULTATI_R91_2026-12-21.csv',sep=';',index=False)
