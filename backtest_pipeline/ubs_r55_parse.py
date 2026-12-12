import glob,re,sys,collections
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R55.csv',sep=';'); LV=pd.read_csv('report/UBS_NOTTE/LEVE_R55.csv',sep=';').set_index('leva')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d) \d\d:\d\d:\d\d</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(?:buy|sell)</td><td>out</td><td>[\d.]+</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def pf(v):
    gp=sum(x for x in v if x>0); gl=-sum(x for x in v if x<0); return gp/gl if gl>0 else float('nan')
rows=[]
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR55_%s_*/*/report/*.htm'%r.job)
    if not g_: rows.append(dict(job=r.job,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    tr=[(m.group(1),num(m.group(2))+num(m.group(3))+num(m.group(4))) for m in row.finditer(t)]
    v=[x for d,x in tr]; v1=[x for d,x in tr if d<'2026.01.01']
    ddraw=g('Equità Drawdown Massima'); q=re.search(r'(\d+)',g('Qualità dello Storico'))
    rows.append(dict(job=r.job,ok=1,sym=r.simbolo,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),dd=num(ddraw.split('(')[0])/1000,qual=float(q.group(1)) if q else -1,pf2425=pf(v1),n2425=len(v1),pf2026=pf([x for d,x in tr if d>='2026.01.01'])))
R=pd.DataFrame(rows); print('valide',int(R.ok.sum()),'/',len(R))
pd.set_option('display.width',220)
print(R.round(2).to_string(index=False))
R.to_csv('report/UBS_NOTTE/RISULTATI_R55_2026-12-12.csv',sep=';',index=False)
c=R[R.job=='C0W'].iloc[0]; print('CTRL W',c.pf,c.op,'pf2425',round(c.pf2425,2))
for lid in LV.index:
    x=R[R.job==lid+'W']
    if len(x)==0 or not x.iloc[0].ok: continue
    x=x.iloc[0]; print(lid,LV.loc[lid,'parametro'],LV.loc[lid,'delta'],LV.loc[lid,'valore'],'pf',round(x.pf,2),'op',int(x.op),'ret%',round(100*x.op/c.op),'pf2425',round(x.pf2425,2),'d',round(x.pf-c.pf,2))
