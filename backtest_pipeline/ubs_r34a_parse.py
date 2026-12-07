import glob,re,sys,collections,statistics
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R34A.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR34A_%s_*/*/report/*.htm'%r.job)
    if not g_: rows.append(dict(job=r.job,set=r.file,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    try:
        ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0])
        q=re.search(r'(\d+)',g('Qualità dello Storico')); 
        yr=collections.defaultdict(float)
        for m in row.finditer(t):
            ts,ty,io,vol,c,sw,p=m.groups()
            if io=='out': yr[ts[:4]]+=num(c)+num(sw)+num(p)
        rows.append(dict(job=r.job,set=r.file.replace('.set',''),tf=r.tf,win=r.job[-1],ok=1,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),dd_pct=dd_usd/100000*100,qual=float(q.group(1)) if q else -1,yrs=dict(yr)))
    except Exception as e: rows.append(dict(job=r.job,set=r.file,ok=0,err=str(e)))
R=pd.DataFrame(rows); R.to_pickle('/tmp/claude-0/r34a/R.pkl')
print('valide',int(R.ok.sum()),'/',len(R))
out=[]
for sname,gr in R[R.ok==1].groupby('set',sort=False):
    d={x.win:x for x in gr.itertuples()}
    ys={}
    for w in 'ABC':
        if w in d: 
            for y,v in d[w].yrs.items(): ys[y]=ys.get(y,0)+v
    pos=sum(1 for v in ys.values() if v>0); ny=len(ys)
    f=lambda w,a: getattr(d[w],a) if w in d else float('nan')
    out.append(dict(set=sname,tf=gr.iloc[0].tf,A_pf=f('A','pf'),A_op=f('A','op'),B_pf=f('B','pf'),B_op=f('B','op'),C_pf=f('C','pf'),C_op=f('C','op'),T_pf=f('T','pf'),T_op=f('T','op'),T_q=f('T','qual'),yrs=f'{pos}/{ny}',ddmax=max(x.dd_pct for x in gr.itertuples())))
O=pd.DataFrame(out)
def ok(x):
    m=30; t_min=15 if x.tf=='D1' else 30
    return (x.A_pf>=1.15 and x.A_op>=m and x.B_pf>=1.15 and x.B_op>=m and x.C_pf>=1.15 and x.C_op>=m and x.T_pf>=1.15 and x.T_op>=t_min and (int(x.yrs.split('/')[0])/max(1,int(x.yrs.split('/')[1])))>=0.7 and x.ddmax<=10)
O['USABILE']=O.apply(ok,axis=1)
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',40)
print(O.round(2).to_string(index=False)); O.to_csv('report/UBS_NOTTE/RISULTATI_R34A_2026-12-07.csv',sep=';',index=False)
print('utilizzabili',int(O.USABILE.sum()),'su',len(O))
