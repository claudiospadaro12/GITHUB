# Parser R52 (Bitcoin FTMO importato): uso: python3 -I ubs_r52_parse.py <cartella_estratta_con_slash/> 
import glob,re,sys,collections
from datetime import datetime
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R52.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
P=lambda s: datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
rows=[]
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR52_%s_*/*/report/*.htm'%r.job)
    base=dict(job=r.job,set=r.file.replace('BTCUSD_','').replace('.set',''),sym=r.simbolo,win=r.job[2:])
    if not g_: rows.append(dict(base,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    ddraw=g('Equità Drawdown Massima'); q=re.search(r'(\d+)',g('Qualità dello Storico'))
    yr=collections.defaultdict(float); ins=collections.defaultdict(list); vols=[]; sw=0; wk=0; nout=0
    for m in row.finditer(t):
        ts,ty,io,vol,c,swp,p=m.groups()
        if io=='in': ins[ty].append(P(ts)); vols.append(float(vol))
        else:
            yr[ts[:4]]+=num(c)+num(swp)+num(p); sw+=num(swp); nout+=1
            opp='buy' if ty=='sell' else 'sell'   # un out sell chiude un buy
            if ins[opp]:
                a=ins[opp].pop(0); b=P(ts)
                # attraversa sabato? giorni fra a e b contengono weekday 5
                d=a.date(); import datetime as D
                x=False
                while d<=b.date():
                    if d.weekday()==5: x=True;break
                    d+=D.timedelta(days=1)
                wk+=x
    rows.append(dict(base,ok=1,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_pct=num(ddraw.split('(')[0])/1000,qual=float(q.group(1)) if q else -1,swap=round(sw),lot=round(sum(vols)/len(vols),3) if vols else 0,
      wkpct=round(100*wk/max(nout,1),1),yrs=dict(yr)))
R=pd.DataFrame(rows); print('valide',int(R.ok.sum()),'/',len(R))
pd.set_option('display.width',240)
print(R.drop(columns=['yrs']).round(2).to_string(index=False))
for x in R[R.ok==1].itertuples(): print(x.job,{k:round(v) for k,v in sorted(x.yrs.items())})
R.drop(columns=['yrs']).to_csv('report/UBS_NOTTE/RISULTATI_R52_2026-12-14.csv',sep=';',index=False)
