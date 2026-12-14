# Parser R60: python3 -I ubs_r60_parse.py <cartella_estratta/> (con slash finale)
import glob,re,sys,collections,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R60.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
rows=[]
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR60_%s_*/*/report/*.htm'%r.job)
    base=dict(job=r.job,set=r.file.replace('.set','')[:26],sym=r.simbolo,win=r.job[2:])
    if not g_: rows.append(dict(base,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    ddraw=g('Equità Drawdown Massima'); q=re.search(r'(\d+)',g('Qualità dello Storico'))
    yr=collections.defaultdict(float); ins=collections.defaultdict(list); nout=0; wk=0; sh=0
    for m in row.finditer(t):
        ts,ty,io,vol,c,swp,p=m.groups()
        if io=='in': ins[ty].append(P(ts))
        else:
            yr[ts[:4]]+=num(c)+num(swp)+num(p); nout+=1
            opp='buy' if ty=='sell' else 'sell'
            if ins[opp]:
                a=ins[opp].pop(0); b=P(ts); d=a.date(); x=False
                while d<=b.date():
                    if d.weekday()==5: x=True;break
                    d+=D.timedelta(days=1)
                wk+=x; sh+=((b-a).total_seconds()<120)
    rows.append(dict(base,ok=1,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd=num(ddraw.split('(')[0]),ddp=num(ddraw.split('(')[1].replace(')','')) if '(' in ddraw else -1,qual=float(q.group(1)) if q else -1,
      wk=round(100*wk/max(nout,1),1),lt2=round(100*sh/max(nout,1),1),ypos=sum(v>0 for v in yr.values()),ny=len(yr),yrs=dict(yr)))
R=pd.DataFrame(rows); print('valide',int(R.ok.sum()),'/',len(R))
pd.set_option('display.width',240)
print(R.drop(columns=['yrs']).round(2).to_string(index=False))
for x in R[R.ok==1].itertuples(): print(x.job,{k:round(v) for k,v in sorted(x.yrs.items())})
R.drop(columns=['yrs']).to_csv('report/UBS_NOTTE/RISULTATI_R60_2026-12-14.csv',sep=';',index=False)
