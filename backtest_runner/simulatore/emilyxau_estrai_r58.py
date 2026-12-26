import re,glob,datetime as dt,sys
import numpy as np,pandas as pd
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
deal=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
orde=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy stop|sell stop)</td><td colspan="2">([\d.]+) / ([\d.]+)</td><td>([\d.]+)</td>')
def trades(t):
    ordp={oid:(ty,float(px)) for ts,oid,ty,v,v2,px in orde.findall(t)}
    opens={'buy':[],'sell':[]}; out=[]
    for ts,ty,io,vol,price,oid,c,sw,p,cm in deal.findall(t):
        ts=dt.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S')
        if io=='in':
            s=None
            if oid in ordp: s=(float(price)-ordp[oid][1])*(1 if ordp[oid][0].startswith('buy') else -1)
            opens[ty].append((ts,float(vol),num(c),s))
        else:
            k='sell' if ty=='buy' else 'buy'
            if not opens[k]: continue
            e,v0,c0,s=opens[k].pop(0)
            out.append((e,ts,v0,c0+num(c)+num(sw)+num(p),False,s))
    return out
# SL flag: commento nel htm? riprendo dalla riga: l'ultimo campo e' commento
deal2=re.compile(deal.pattern+r'<td>([^<]*)</td>')
def trades2(t):
    ordp={oid:(ty,float(px)) for ts,oid,ty,v,v2,px in orde.findall(t)}
    opens={'buy':[],'sell':[]}; out=[]
    for m in re.finditer(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>([^<]*)</td>',t):
        ts,ty,io,vol,price,oid,c,sw,p,bal,cm=m.groups()
        ts=dt.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S')
        if io=='in':
            s=None
            if oid in ordp: s=(float(price)-ordp[oid][1])*(1 if ordp[oid][0].startswith('buy') else -1)
            opens[ty].append((ts,float(vol),num(c),s))
        else:
            k='sell' if ty=='buy' else 'buy'
            if not opens[k]: continue
            e,v0,c0,s=opens[k].pop(0)
            out.append((e,ts,v0,c0+num(sw)+num(p)+num(c),cm.strip().lower().startswith('sl'),s))
    return out
MUL=93.0; SC={'A':(0,0),'B':(1.95,0.32),'C':(4.286,0.745)}
rows=[]
for d in sorted(glob.glob('r58x/UBSR58_S2*')):
    job=re.search(r'UBSR58_(S2\w+?)_M',d).group(1)
    fp=glob.glob(d+'/*/report/*.htm')[0]
    t=open(fp,'rb').read().decode('utf-16'); tr=trades2(t)
    for e,x,lot,net,isl,ts in tr:
        rows.append((job,e,x,lot,net,isl,ts if ts is not None else 0.0))
df=pd.DataFrame(rows,columns=['job','e','x','lot','net','sl','tsl'])
df.to_csv('emily_trades.csv',index=False)
print(df.groupby('job').agg(n=('net','size'),net=('net','sum'),sl=('sl','sum'),tsl=('tsl','mean')))
