import glob,re,sys,collections,statistics,datetime as dt
import pandas as pd
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Z0-9]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
J=pd.read_csv('report/UBS_NOTTE/JOBS_R29.csv',sep=';'); out=[]
for _,r in J.iterrows():
    h=glob.glob(B+'UBSR29_%s_*/*/report/*.htm'%r.job)
    if not h: continue
    t=open(h[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    op=int(g('Numero di Operazioni di Trading Totali'))
    if op==0: out.append(dict(job=r.job,op=0)); continue
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0])
    day=collections.defaultdict(float); lots=[]; ins=[]; cross=0; trades=0; cr=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); d=ts[:10]; day[d]+=num(c)+num(sw)+num(p)
        T=dt.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S')
        if io=='in': lots.append(float(vol)); ins.append(T)
        else:
            if ins:
                a=ins.pop(0); trades+=1; days=[(a+dt.timedelta(days=k)).weekday() for k in range((T.date()-a.date()).days+1)]
                if 5 in days or 6 in days: cross+=1; cr.append((a.strftime('%Y-%m-%d %a %H:%M'),T.strftime('%Y-%m-%d %a %H:%M')))
    out.append(dict(job=r.job,pf=num(g('Fattore di Profitto')),op=op,net=num(g('Profitto Totale Netto')),dd_usd=dd_usd,dd80=dd_usd/80000*100,lot_med=(statistics.median(lots) if lots else float("nan")),worst_day=(min(day.values())/80000*100 if day else float("nan")),weekend=cross,trades=trades,qual=g('Qualità dello Storico'),cr=cr[:6]))
R=pd.DataFrame(out); pd.set_option('display.width',250,'display.max_colwidth',200)
print(R.drop(columns=['cr'],errors='ignore').round(2).to_string(index=False))
for _,x in R.iterrows():
    if isinstance(x.get('cr'),list) and x['cr']: print(x['job'],'weekend:',x['cr'])
R.drop(columns=['cr'],errors='ignore').to_csv('report/UBS_NOTTE/ANALISI_R29_2026-12-06.csv',sep=';',index=False)
