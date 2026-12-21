# Parser dell'allineamento: python3 -I backtest_pipeline/allinea_parse.py <cartella_estratta> <uscita.csv>
# Per ogni report .htm del tester: simbolo, periodo, set (commento, magic), deposito, e per ogni anno solare di chiusura delle operazioni:
# n operazioni, netto, PF (definizione del tester: tutti i deal, commissioni e swap inclusi, per anno del deal), DD sul saldo chiuso dell'anno, peso del miglior deal.
import glob,re,sys,csv,os,datetime as D
from collections import deque,defaultdict
B=sys.argv[1]; OUT=sys.argv[2]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
def info(s,k):
    m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1).strip() if m else ''
rows=[]; seen=set()
for f in sorted(glob.glob(B+'/**/*.htm',recursive=True)):
    t=open(f,'rb').read().decode('utf-16','ignore')
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    key=(os.path.dirname(f),os.path.basename(f))
    rel=os.path.relpath(f,B).replace('\\','/')
    per=re.search(r'Periodo:\|([^|]*)\|',s); per=per.group(1) if per else ''
    sym=info(s,'Simbolo:'); tf=per.split(' ')[0]
    com=re.search(r'EA_Comment=([^|<]*)',s); mag=re.search(r'MagicNumber=(\d+)',s)
    dep=info(s,'Deposito:') or info(s,'Deposito')
    q=info(s,'Qualità dello Storico')
    ann=defaultdict(list)
    for m in row.finditer(t):
        ts,sy,ty,io,vol,cm,sw,pr,bal,cmt=m.groups()
        ann[int(ts[:4])].append((io,num(cm)+num(sw)+num(pr)))
    if not ann: continue
    for y in sorted(ann):
        L=ann[y]; v=[x[1] for x in L]; g=sum(x for x in v if x>0); p=-sum(x for x in v if x<0); net=g-p
        cum=0.0; pk=0.0; dd=0.0
        for x in v: cum+=x; pk=max(pk,cum); dd=max(dd,pk-cum)
        no=sum(1 for x in L if x[0]=='out'); best=max(v)
        rows.append(dict(file=rel,symbol=sym,tf=tf,periodo=per,comment=com.group(1).strip() if com else '',magic=mag.group(1) if mag else '',deposito=dep,qualita=q,anno=y,n=no,netto=round(net,2),lordo=round(g,2),perdita=round(p,2),pf=round(g/p,3) if p>0 else None,dd_chiuso=round(dd,2),miglior=round(best,2),peso_miglior=round(best/net,3) if net>0 else None))
with open(OUT,'w',newline='') as fo:
    w=csv.DictWriter(fo,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
print(len(rows),'righe anno/report da',len(set(r['file'] for r in rows)),'report')
