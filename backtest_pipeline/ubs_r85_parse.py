import glob,re,sys,collections,datetime as D
import pandas as pd
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]; deals=[]
for h in sorted(glob.glob(B+'UBSR85_*/*/report/*.htm')):
    job=re.search(r'UBSR85_([A-Z0-9]+)_M',h).group(1); dep=int(re.search(r'_M\d_(\d+)_',h).group(1))
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else None
    ddraw=g('Equità Drawdown Massima'); dd=num(ddraw.split('(')[0]) if ddraw else 0.0
    day=collections.defaultdict(float); nrow=0; lots=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); v=num(c)+num(sw)+num(p); day[ts[:10]]+=v; nrow+=1
        if io=='out': deals.append((job,ts,v))
        if io=='in': lots.append(float(vol))
    pf=g('Fattore di Profitto'); op=g('Numero di Operazioni di Trading Totali'); net=g('Profitto Totale Netto')
    gp=g('Profitto Lordo'); gl=g('Perdita Lorda')
    rows.append(dict(job=job,dep=dep,pf=num(pf) if pf else 0,op=int(op) if op else 0,net=num(net) if net else 0,gp=num(gp) if gp else 0,gl=num(gl) if gl else 0,
      dd=dd,qual=g('Qualità dello Storico'),worst_day=min(day.values()) if day else 0,lot_med=sorted(lots)[len(lots)//2] if lots else 0))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R85_2026-12-21.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R[~R.job.str.match(r'(LW|SW)\d')].round(2).to_string(index=False))
for pre,name in (('LW','LUNA settimanale'),('SW','STABILITY settimanale')):
    W=R[R.job.str.startswith(pre)&R.job.str[2:].str.isdigit()].sort_values('job')
    cum=0.0;peak=0.0;mx=0.0
    for _,x in W.iterrows():
        mx=max(mx,(peak-cum)+x.dd); cum+=x.net; peak=max(peak,cum)
    gp=W.gp.sum(); gl=abs(W.gl.sum()); pf=gp/gl if gl else float('inf')
    dep=W.dep.iloc[0]
    print(name,'n sett',len(W),'op',W.op.sum(),'net',round(W.net.sum(),2),'PF',round(pf,2),'DD comb prudente',round(mx,0),round(mx/80000*100,2),'% su 80000',
          '| peggior settimana',round(W.net.min(),0),round(W.net.min()/80000*100,2),'% | worst day tester',round(W.worst_day.min(),0),'| sett perdenti',int((W.net<0).sum()),'| min dep',dep,'| qualita',sorted(set(W.qual))[:3])
    print(W[['job','op','net','pf','dd']].round(1).to_string(index=False) if '-v' in sys.argv else '')
D_=pd.DataFrame(deals,columns=['job','ts','v'])
sx=D_[D_.job=='SX32']
print('SX32 chiuso 2026-01-01..: net',round(sx[sx.ts>='2026.01.01'].v.sum(),2),'op out',int((sx.ts>='2026.01.01').sum()),' | 2025 net',round(sx[sx.ts<'2026.01.01'].v.sum(),2))
