import glob,re,sys,statistics as S,datetime as D
import pandas as pd
B=sys.argv[1]
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td>')
def deals(h):
    t=open(h,'rb').read().decode('utf-16'); return [(D.datetime.strptime(a,'%Y.%m.%d %H:%M:%S'),d) for a,s,d in rx.findall(t)]
rows=[]
for j in ['N%d%s'%(i,w) for i in range(7) for w in 'WTL']:
    h=glob.glob(B+'UBSR31_%s_*/*/report/*.htm'%j)[0]; dl=deals(h); ins=[t for t,d in dl if d=='in']; outs=[t for t,d in dl if d=='out']
    n=min(len(ins),len(outs)); dur=[(o-i).total_seconds()/3600 for i,o in zip(ins[:n],outs[:n])]
    wk=sum(1 for i,o in zip(ins[:n],outs[:n]) if (o-i).days>=2 or o.weekday()<i.weekday())
    rows.append((j,n,round(S.median(dur),1) if dur else None,round(100*wk/n,1) if n else None))
print(pd.DataFrame(rows,columns=['job','op','durata_mediana_h','weekend_%']).to_string())
