import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R69.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]; yrs=collections.defaultdict(lambda: collections.defaultdict(float))
for _,r in J.iterrows():
    hs=glob.glob(B+'UBSR69_%s_*/*/report/*.htm'%r.job)
    if not hs: rows.append(dict(job=r.job,ko=1)); continue
    t=open(hs[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0])
    day=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]; swp=0.0; comm=0.0
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); v=num(c)+num(sw)+num(p); day[ts[:10]]+=v; swp+=num(sw); comm+=num(c)
        if io=='in': lots.append(float(vol)); ins.append(dt)
        else:
            outs.append(dt); outv.append(float(vol)); yrs[r.job][ts[:4]]+=v
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)])
    cum=0.0; wk=0
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wk+=1; break
    n=len(ins); y=yrs[r.job]
    # durata approssimata: coppia in/out per ordine
    dur=[(o-i).total_seconds()/3600 for i,o in zip(sorted(ins),sorted(outs))] if n==len(outs) else [0]
    net=num(g('Profitto Totale Netto'))
    rows.append(dict(job=r.job,ko=0,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=net,swap=swp,
      pf_noswap=None,dd_usd=dd_usd,dd_pct=dd_usd/1000,qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),
      lot_med=statistics.median(lots) if lots else 0,wk=wk,dur_med_h=statistics.median(dur) if dur else 0,
      yrs_pos=sum(1 for v in y.values() if v>0),yrs_n=len(y)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R69_2026-12-16.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R.round(2).to_string(index=False))
