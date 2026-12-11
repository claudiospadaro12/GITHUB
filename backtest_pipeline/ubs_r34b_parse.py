import glob,re,sys,collections
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R34B.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR34B_%s_*/*/report/*.htm'%r.job)
    if not g_: rows.append(dict(job=r.job,set=r.file.replace('.set',''),sym=r.simbolo,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    ddraw=g('Equità Drawdown Massima'); q=re.search(r'(\d+)',g('Qualità dello Storico'))
    yr=collections.defaultdict(float)
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups()
        if io=='out': yr[ts[:4]]+=num(c)+num(sw)+num(p)
    wk=0
    rows.append(dict(job=r.job,set=r.file.replace('.set',''),sym=r.simbolo,win=r.job[-1],ok=1,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),dd_pct=num(ddraw.split('(')[0])/1000,qual=float(q.group(1)) if q else -1,yrs=dict(yr)))
R=pd.DataFrame(rows); print('valide',int(R.ok.sum()),'/',len(R))
pd.set_option('display.width',220)
print(R.drop(columns=['yrs']).round(2).to_string(index=False))
for x in R[R.ok==1].itertuples(): print(x.job,{k:round(v) for k,v in sorted(x.yrs.items())})
R.drop(columns=['yrs']).to_csv('report/UBS_NOTTE/RISULTATI_R34B_2026-12-11.csv',sep=';',index=False)
