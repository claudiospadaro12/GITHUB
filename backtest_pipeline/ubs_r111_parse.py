# R111: python3 -I backtest_pipeline/ubs_r111_parse.py <cartella_estratta> <anni_csv> <uscita_csv>
import glob,re,sys,csv,datetime as D,collections
B,ANNI,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
def sat_between(a,b):
    d=a.date()
    while d<b.date():
        d+=D.timedelta(1)
        if d.weekday()==5: return True
    return False
ret={}
for r in csv.DictReader(open(ANNI),delimiter=';'): ret[int(r['anno'])]=(float(r['rend_pct']),int(r['righe']))
def regime(y):
    if y==2020: return 'parz'
    r=ret[y][0]; return 'ribasso' if r<=-10 else 'rialzo' if r>=10 else 'laterale'
J={}
for f in sorted(glob.glob(B+'/UBSR111_*/**/report/*.htm',recursive=True)):
    job=re.search(r'UBSR111_([A-Z0-9]+[a-z])_',f).group(1)
    t=open(f,'rb').read().decode('utf-16','ignore'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k:(re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s) or [0,''])[1]
    opens=[];pos=[]
    for m in row.finditer(t):
        ts,did,sy,ty,io,vol,px,od,cm,sw,pr,bal,cmt=m.groups(); v=num(cm)+num(sw)+num(pr)
        if io=='in': opens.append([dt(ts),ty,float(vol),v,float(px)])
        else:
            a=opens.pop(0) if opens else [dt(ts),'?',float(vol),0.0,0.0]
            pos.append(dict(ent=a[0],ext=dt(ts),side=a[1],vol=a[2],pnl=a[3]+v,px=a[4]))
    dd=g('Equità Drawdown Massima'); ddp=re.search(r'\(([\d.]+)%\)',dd)
    J[job]=dict(pf=num(g('Fattore di Profitto')),op=int(num(g('Numero di Operazioni di Trading Totali'))),net=num(g('Profitto Totale Netto')),
        ddp=float(ddp.group(1)) if ddp else -1,q=g('Qualità dello Storico'),per=g('Periodo:'),pos=pos,left=len(opens))
REF={'P19':(115,1.96),'P20':(250,1.34),'P21':(206,1.27),'P24':(204,1.38),'P35':(55,1.31),'X2':(258,1.33)}
out=[]
print('job   periodo                     op   PF    net   DD%  q  | mio op PF top3PF wk  dur_med_h anni')
for j in sorted(J):
    r=J[j]; p=r['pos']; pn=[x['pnl'] for x in p]; s=sorted(pn,reverse=True)
    wk=[x for x in p if sat_between(x['ent'],x['ext'])]
    yr=collections.defaultdict(list)
    for x in p: yr[x['ent'].year].append(x['pnl'])
    pf3=pf(s[3:]) if len(s)>5 else float('nan')
    dur=sorted((x['ext']-x['ent']).total_seconds()/3600 for x in p); dm=dur[len(dur)//2] if dur else 0
    print(j.ljust(5),r['per'][:27].ljust(27),r['op'],r['pf'],r['net'],r['ddp'],r['q'][:4],'|',len(pn),round(pf(pn),2),round(pf3,2),len(wk),round(dm,1),{k:(len(v),round(pf(v),2)) for k,v in sorted(yr.items())})
    out.append(dict(job=j,pf=r['pf'],op=r['op'],net=r['net'],dd_pct=r['ddp'],qual=r['q'],pf_senza_top3=round(pf3,3),weekend=len(wk),dur_med_h=round(dm,1),**{'y%d'%k:round(sum(v)) for k,v in sorted(yr.items())},**{'n%d'%k:len(v) for k,v in sorted(yr.items())},**{'p%d'%k:round(pf(v),3) for k,v in sorted(yr.items())}))
    J[j]['yr']=yr
keys=sorted({k for o in out for k in o})
with open(OUT,'w',newline='') as fo:
    w=csv.DictWriter(fo,fieldnames=keys,delimiter=';'); w.writeheader(); w.writerows(out)
import pickle; pickle.dump({j:dict(pos=J[j]['pos']) for j in J},open(OUT+'.pkl','wb'))
print('\n=== G0 (blocco k vs BCM) ===')
for s in ['P19','P20','P21','P24','P35','X2']:
    r=J[s+'k']; ro,rp=REF[s]; okop=abs(r['op']-ro)/ro<=0.25; okpf=abs(r['pf']-rp)<=0.35
    print(s,'op',r['op'],'rif',ro,'ok' if okop else 'NO','| PF',r['pf'],'rif',rp,'ok' if okpf else 'NO','| tutto' ,okop and okpf)
