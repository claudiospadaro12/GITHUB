import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
FEST={'2025-04-18','2025-12-24','2025-12-25','2025-12-26','2025-12-31','2026-01-01','2025-11-28','2026-04-03','2025-07-03','2025-07-04','2026-07-03','2025-11-27','2026-11-26','2026-11-27','2025-06-19','2025-01-09','2026-01-02'}
DEP={'LC4':4000,'LR1':1409,'SLC':4000,'SLR':1409}
rows=[]
for h in sorted(glob.glob(B+'UBSR84_*/*/report/*.htm')):
    job=re.search(r'UBSR84_([A-Z0-9]+)_M',h).group(1)
    dep=DEP.get(job,80000)
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0]); dd_pct=num(ddraw.split('(')[1].rstrip(')'))
    day=collections.defaultdict(float); mon=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); v=num(c)+num(sw)+num(p)
        day[ts[:10]]+=v
        if io=='out': mon[ts[:7]]+=v
        if io=='in': lots.append(float(vol)); ins.append(dt)
        else: outs.append(dt); outv.append(float(vol))
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)])
    cum=0.0; wk=[]; wkfest=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5:
                    lab=a_.strftime('%Y-%m-%d %a %H:%M')+'>'+b_.strftime('%m-%d %a %H:%M')+' vol %.2f'%cum
                    fr=(d-D.timedelta(days=1)).isoformat()
                    (wkfest if (fr in FEST or (d-D.timedelta(days=2)).isoformat() in FEST) else wk).append(lab); break
    allm=['2025.%02d'%i for i in range(1,13)]+['2026.%02d'%i for i in range(1,12)]
    if job in('LC4','SLC'): allm=allm[:12]
    pos=sum(1 for m in allm if mon.get(m,0)>0)
    rows.append(dict(job=job,dep=dep,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_eq=dd_usd,dd_eq_pct_dep=dd_usd/dep*100,dd_pct_rep=dd_pct,qual=g('Qualità dello Storico'),lot_med=statistics.median(lots),lot_max=max(lots),
      worst_day=min(day.values()),worst_day_pct=min(day.values())/dep*100,months_pos=pos,months_n=len(allm),wk_n=len(wk),wk_fest=len(wkfest),wk_list=' | '.join(wk[:6])))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R84_2026-12-21.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R.drop(columns='wk_list').round(2).to_string(index=False))
for _,x in R.iterrows(): print(x.job,x.wk_list)
