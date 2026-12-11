import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R49.csv',sep=';',keep_default_na=False)
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    h=glob.glob(B+'UBSR49_%s_*/*/report/*.htm'%r.job)[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0]); dd_pct=num(ddraw.split('(')[1].rstrip(')'))
    day=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); day[ts[:10]]+=num(c)+num(sw)+num(p)
        if io=='in': lots.append(float(vol)); ins.append(dt)
        else: outs.append(dt); outv.append(float(vol))
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)])
    cum=0.0; wkd=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]
        a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wkd.append(a_.strftime('%Y-%m-%d %a %H:%M')+'>'+b_.strftime('%m-%d %a %H:%M')+' vol %.1f'%cum); break
    n=len(ins); dur=[0]; wk=wkd
    rows.append(dict(job=r.job,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_usd=dd_usd,dd_pct_eq=dd_pct,dd80=dd_usd/80000*100,qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),lot_med=statistics.median(lots),lot_max=max(lots),
      worst_day_pct=min(day.values())/80000*100,wk_n=len(wk),wk_list=' | '.join(wk)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R49_2026-12-11.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R.drop(columns='wk_list').round(2).to_string(index=False))
for _,x in R.iterrows(): print(x.job,x.wk_list)
