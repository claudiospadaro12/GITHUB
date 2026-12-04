import glob,re,sys,collections
import pandas as pd
B=sys.argv[1]; J='report/UBS_NOTTE/JOBS_R19.csv'
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d) \d\d:\d\d:\d\d</td><td>\d+</td><td>[A-Z0-9]+</td><td>(?:buy|sell)</td><td>out</td><td>[\d.]+</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def rd(h):
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'\|([^|]*)\|',s).group(1)
    ann=collections.defaultdict(float)
    for m in rx.finditer(t): ann[m.group(1)[:4]]+=sum(num(x) for x in m.groups()[1:])
    return dict(pf=num(g('Fattore di Profitto:')),op=int(g('Numero di Operazioni di Trading Totali:')),netto=num(g('Profitto Totale Netto:')),
      dd=num(g('Equità Drawdown Massima:').split('(')[1].rstrip(')')),qual=g('Qualità dello Storico:'),
      ann_pos=sum(v>0 for v in ann.values()),ann=len(ann))
J=pd.read_csv(J,sep=';'); rows=[]
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR19_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    x=rd(h[0]) if h else {}; x.update(job=r.job,set=r.file.replace('US30_VOL_M15_','').replace('.set',''),gruppo=r.gruppo,sim=r.simbolo); rows.append(x)
R=pd.DataFrame(rows)
R['s']=R.job.str.extract(r'^S(\d)')[0].astype(int); R['v']=R.job.str.extract(r'^S\d(?:V(\d)|0)')[0].fillna(0).astype(int); R['fin']=R.job.str[-1]
R.to_csv('report/UBS_NOTTE/RISULTATI_R19_2026-12-04.csv',sep=';',index=False)
pd.set_option('display.width',200)
print(R[['job','pf','op','netto','dd','ann_pos','ann','qual']].to_string())
