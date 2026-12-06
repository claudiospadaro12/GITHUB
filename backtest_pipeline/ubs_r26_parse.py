import glob,re,sys,collections
import pandas as pd
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rx=re.compile(r'<td>(\d{4})\.\d\d\.\d\d \d\d:\d\d:\d\d</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(?:buy|sell)</td><td>(?:in|out)</td><td>[\d.]+</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>')
def rd(h):
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'\|([^|]*)\|',s).group(1)
    ann=collections.defaultdict(float)
    for m in rx.finditer(t): ann[m.group(1)]+=sum(num(x) for x in m.groups()[1:])
    return dict(pf=num(g('Fattore di Profitto:')),op=int(g('Numero di Operazioni di Trading Totali:')),netto=num(g('Profitto Totale Netto:')),
      dd=num(g('Equità Drawdown Massima:').split('(')[1].rstrip(')')),qual=g('Qualità dello Storico:'),ann_pos=sum(v>0 for v in ann.values()),ann=len(ann))
rows=[]
for d in sorted(glob.glob(B+'UBSR26_*')):
    m=re.match(r'.*UBSR26_(C\d+)([ABCDT])_',d); h=glob.glob(d+'/*/report/*.htm')
    x=rd(h[0]) if h else {}; x.update(set=m.group(1),w=m.group(2)); rows.append(x)
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R26_2026-12-06.csv',sep=';',index=False)
print(R.pivot(index='set',columns='w',values='pf').round(2).to_string()); print(R.pivot(index='set',columns='w',values='op').to_string()); print(R.pivot(index='set',columns='w',values='netto').round(0).to_string()); print(R.pivot(index='set',columns='w',values='qual').to_string()); print(R.groupby('set')[['dd']].max().to_string())
print(R[R.w.isin(['A','B','C'])].groupby('set').agg(op=('op','sum'),netto=('netto','sum'),ap=('ann_pos','sum'),a=('ann','sum')).to_string())
