# R109: python3 -I backtest_pipeline/ubs_r109_parse.py <cartella_estratta> <uscita_csv>
import glob,re,sys,csv,datetime as D,collections
B=sys.argv[1]; OUT=sys.argv[2]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>(\d+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
def sat_between(a,b):
    d=a.date()
    while d<b.date():
        d+=D.timedelta(1)
        if d.weekday()==5: return True
    return False
J={}
for f in sorted(glob.glob(B+'/UBSR109_*/**/report/*.htm',recursive=True)):
    job=re.search(r'UBSR109_([A-Z]\d\d)_',f).group(1)
    t=open(f,'rb').read().decode('utf-16','ignore'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k:(re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s) or [0,''])[1]
    opens=[];pos=[]
    for m in row.finditer(t):
        ts,did,sy,ty,io,vol,od,cm,sw,pr,bal,cmt=m.groups(); v=num(cm)+num(sw)+num(pr)
        if io=='in': opens.append([dt(ts),ty,float(vol),v])
        else:
            a=opens.pop(0) if opens else [dt(ts),'?',float(vol),0.0]
            pos.append(dict(ent=a[0],ext=dt(ts),side=a[1],vol=a[2],pnl=a[3]+v,cmt=cmt))
    dd=g('Equità Drawdown Massima'); ddp=re.search(r'\(([\d.]+)%\)',dd)
    J[job]=dict(pf=num(g('Fattore di Profitto')),op=int(num(g('Numero di Operazioni di Trading Totali'))),net=num(g('Profitto Totale Netto')),
        ddp=float(ddp.group(1)) if ddp else -1,q=g('Qualità dello Storico'),per=g('Periodo:'),pos=pos,left=len(opens))
out=[]
print('job  periodo                          op   PF    net    DD%  q   | mio op  PF  top3PF  swk  anni')
for j in sorted(J):
    r=J[j]; p=r['pos']; pn=[x['pnl'] for x in p]; s=sorted(pn,reverse=True)
    wk=[x for x in p if sat_between(x['ent'],x['ext'])]
    yr=collections.defaultdict(float)
    for x in p: yr[x['ext'].year]+=x['pnl']
    pf3=pf(s[3:]) if len(s)>5 else float('nan')
    print(j,r['per'][:32].ljust(32),r['op'],r['pf'],r['net'],r['ddp'],r['q'][:6],'|',len(pn),round(pf(pn),2),round(pf3,2),len(wk),{k:round(v) for k,v in sorted(yr.items())},'aperte',r['left'])
    out.append(dict(job=j,pf=r['pf'],op=r['op'],net=r['net'],dd_pct=r['ddp'],qual=r['q'],pf_senza_top3=round(pf3,3),weekend=len(wk),**{'y%d'%k:round(v) for k,v in sorted(yr.items())}))
    if wk and j[0]!='C':
        for x in wk: print('   weekend:',x['ent'],'->',x['ext'],x['side'],round(x['pnl'],1))
print('\nweekend per job (tutti):')
for j in sorted(J):
    wk=[x for x in J[j]['pos'] if sat_between(x['ent'],x['ext'])]; print(j,len(wk),[str(x['ent'].date()) for x in wk][:12])
keys=sorted({k for o in out for k in o}); 
with open(OUT,'w',newline='') as fo:
    w=csv.DictWriter(fo,fieldnames=keys,delimiter=';'); w.writeheader(); w.writerows(out)
