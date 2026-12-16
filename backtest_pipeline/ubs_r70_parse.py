import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R70.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>[\d. -]+</td><td>([^<]*)</td>')
rows=[]; 
for _,r in J.iterrows():
    h=glob.glob(B+'UBSR70_%s_*/*/report/*.htm'%r.job)[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0])
    day=collections.defaultdict(float); ins=[]; outs=[]; cm=collections.Counter(); cl=collections.Counter(); tot=0.0
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p,com=m.groups(); pr=num(c)+num(sw)+num(p); day[ts[:10]]+=pr
        if io=='in': ins.append(float(vol))
        else:
            k=com.split()[0] if com.strip() else 'altro'; cm[k]+=1; 
            if pr<0: cl[k]+=1
            outs.append(pr)
    n=len(outs)
    rows.append(dict(job=r.job,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_usd=dd_usd,dd80=dd_usd/80000*100,qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),lot_med=statistics.median(ins) if ins else 0,
      worst_day=min(day.values())/80000*100,tp_n=cm['tp'],tp_loss=cl['tp'],sl_n=cm['sl'],sl_loss=cl['sl'],other=n-cm['tp']-cm['sl'],tp_loss_pct=100*cl['tp']/max(n,1),
      avg_loss=statistics.mean([x for x in outs if x<0]) if any(x<0 for x in outs) else 0))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R70_2026-12-16.csv',sep=';',index=False)
pd.set_option('display.width',250); print(R.round(2).to_string(index=False))
