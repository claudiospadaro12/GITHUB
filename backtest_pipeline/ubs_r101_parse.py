# Parser R101: python3 -I backtest_pipeline/ubs_r101_parse.py <cartella_estratta/> (slash finale), da /home/user/GITHUB
import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R101.csv',sep=';',keep_default_na=False)
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    h=glob.glob(B+'UBSR101_%s_*/*/report/*.htm'%r.job)[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0]); dd_pct=num(ddraw.split('(')[1].rstrip(')'))
    day=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]; yr=collections.defaultdict(float); nout=0; sh=0; insl=collections.defaultdict(list)
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); v=num(c)+num(sw)+num(p); day[ts[:10]]+=v
        if io=='in': lots.append(float(vol)); ins.append(dt); insl[ty].append(dt)
        else:
            outs.append(dt); outv.append(float(vol)); yr[ts[:4]]+=v; nout+=1
            opp='buy' if ty=='sell' else 'sell'
            if insl[opp]:
                a=insl[opp].pop(0); sh+=((dt-a).total_seconds()<120)
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)])
    cum=0.0; wkd=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wkd.append(a_.strftime('%Y-%m-%d %a %H:%M')+'>'+b_.strftime('%m-%d %a %H:%M')+' vol %.1f'%cum); break
    rows.append(dict(job=r.job,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_usd=dd_usd,dd80=dd_usd/80000*100,qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),lot_min=min(lots),lot_med=statistics.median(lots),lot_max=max(lots),
      worst_day_pct=min(day.values())/80000*100,lt2=round(100*sh/max(nout,1),1),wk_n=len(wkd),ypos=sum(v>0 for v in yr.values()),ny=len(yr),wk_list=' | '.join(wkd)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R101_2026-12-24.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R.drop(columns='wk_list').round(2).to_string(index=False))
for _,x in R.iterrows():
    if x.wk_n: print(x.job,x.wk_list)
