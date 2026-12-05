import zipfile,re,sys,collections,statistics
import pandas as pd
Z=zipfile.ZipFile(sys.argv[1]); J=pd.read_csv('report/UBS_NOTTE/JOBS_R23.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d) \d\d:\d\d:\d\d</td><td>\d+</td><td>[A-Z0-9]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    n=[x for x in Z.namelist() if x.endswith('.htm') and ('UBSR23_%s_'%r.job) in x][0]
    t=Z.read(n).decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0]); dd_pct=num(ddraw.split('(')[1].rstrip(')'))
    day=collections.defaultdict(float); lots=[]; wk=0
    for m in row.finditer(t):
        d,ty,io,vol,c,sw,p=m.groups(); day[d]+=num(c)+num(sw)+num(p)
        if io=='in': lots.append(float(vol))
    set_=r.file.replace('.set','')
    rows.append(dict(job=r.job,set=set_.split('_')[0]+'_'+set_.split('_')[1],prof=set_.split('_')[-1],win=r.job[-1],pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),
      net=num(g('Profitto Totale Netto')),dd_usd=dd_usd,dd_pct=dd_pct,qual=num(g('Qualità dello Storico')),lot_med=statistics.median(lots) if lots else 0,lot_max=max(lots) if lots else 0,
      worst_day_pct=min(day.values())/80000*100 if day else 0))
R=pd.DataFrame(rows)
S=pd.read_csv('report/UBS_NOTTE/R20_SET_NOSTRI_PROFILI_2026-12-04.csv',sep=';'); S['set']=S['set'].str.replace(' ','_').str.replace('Gold','Gold')
print(S.head(2).to_string())
R.to_csv('report/UBS_NOTTE/RISULTATI_R23_2026-12-05.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R[['job','set','prof','win','pf','op','net','dd_pct','lot_med','lot_max','worst_day_pct','qual']].round(2).to_string(index=False))
