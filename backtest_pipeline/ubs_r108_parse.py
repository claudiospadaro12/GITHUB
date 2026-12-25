# R108: python3 -I backtest_pipeline/ubs_r108_parse.py <cartella_estratta> <uscita_csv>
import glob,re,sys,csv,datetime as D,collections
B=sys.argv[1]; OUT=sys.argv[2]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>(\d+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
def dt(s): return D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta((6-d.weekday())%7); return d+D.timedelta(7*(n-1))
def us_dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
def mdd(v):
    c=p=m=0
    for x in v: c+=x; p=max(p,c); m=max(m,p-c)
    return m
J={}
for f in sorted(glob.glob(B+'/UBSR108_*/**/report/*.htm',recursive=True)):
    job=re.search(r'UBSR108_([A-Z]{3})_',f).group(1)
    t=open(f,'rb').read().decode('utf-16','ignore'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k:(re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s) or [0,''])[1]
    rows=[]
    for m in row.finditer(t):
        ts,did,sy,ty,io,vol,od,cm,sw,pr,bal,cmt=m.groups(); rows.append((dt(ts),ty,io,float(vol),num(cm)+num(sw)+num(pr),cmt))
    opens=[];pos=[]
    for ts,ty,io,vol,v,cmt in rows:
        if io=='in': opens.append([ts,ty,vol,v])
        else:
            a=opens.pop(0) if opens else [ts,'?',vol,0.0]
            pos.append(dict(ent=a[0],ext=ts,side=a[1],vol=a[2],pnl=a[3]+v,cmt=cmt))
    J[job]=dict(rep_pf=num(g('Fattore di Profitto')),rep_op=int(num(g('Numero di Operazioni di Trading Totali'))),rep_net=num(g('Profitto Totale Netto')),q=g('Qualità dello Storico'),per=g('Periodo:'),pos=pos,open_left=len(opens))
def sel(job3,ver):  # job3 = P/A/B ; ver S/I per stagione d'ingresso
    S=J['V'+job3+'S']['pos']; I=J['V'+job3+'I']['pos']
    return [p for p in S if us_dst(p['ent'].date())]+[p for p in I if not us_dst(p['ent'].date())]
N={w:J['V'+w+'N']['pos'] for w in 'PAB'}
SI={w:sel(w,None) for w in 'PAB'}
allN=sum(N.values(),[]); allSI=sum(SI.values(),[])
def yr(ps,y): return [p['pnl'] for p in ps if p['ext'].year==y]
out=[]
print('== PASSATE'); 
for j,r in J.items():
    pnl=[p['pnl'] for p in r['pos']]; mx=max(collections.Counter(x for p in r['pos'] for x in [p['ent'].date()]).values()) if r['pos'] else 0
    print(j,r['per'],'PF rep',r['rep_pf'],'op',r['rep_op'],'net',r['rep_net'],'q',r['q'],'| mio op',len(pnl),'PF',round(pf(pnl),2),'net',round(sum(pnl),1),'DD chiuso',round(mdd(pnl),0),'aperte a fine',r['open_left'])
    out.append(dict(job=j,periodo=r['per'],pf_rep=r['rep_pf'],op=r['rep_op'],net=r['rep_net'],qualita=r['q'],pf_mio=round(pf(pnl),3),dd_chiuso=round(mdd(pnl),1)))
print('\n== N: PF per anno (anno di uscita)')
for lab,ps in (('N',allN),('S/I per stagione',allSI)):
    print(lab)
    for y in range(2017,2027):
        v=yr(ps,y)
        if v: print(' ',y,'op',len(v),'PF',round(pf(v),2),'net',round(sum(v),0),'buy',len([p for p in ps if p['ext'].year==y and p['side']=='buy']),'sell',len([p for p in ps if p['ext'].year==y and p['side']=='sell']))
def blk(ps,a,b): return [p['pnl'] for p in ps if a<=p['ext'].year<=b]
print('\n== BLOCCHI')
for lab,ps in (('N',allN),('SI',allSI)):
    for a,b in ((2021,2023),(2024,2026),(2021,2026),(2018,2018),(2022,2022),(2017,2019)):
        v=blk(ps,a,b); s=sorted(v,reverse=True)
        print(lab,a,b,'op',len(v),'PF',round(pf(v),2),'net',round(sum(v),0),'senza top3 PF',round(pf(sorted(v)[:-3]),2) if len(v)>5 else None)
print('\n== G2 anni 2021-26 positivi (N):',sum(1 for y in range(2021,2027) if sum(yr(allN,y))>0),'/6 ; (SI):',sum(1 for y in range(2021,2027) if sum(yr(allSI,y))>0),'/6')
v=[p for p in allN if 2021<=p['ext'].year<=2026]
night=sum(1 for p in v if p['ent'].date()!=p['ext'].date()); wk=sum(1 for p in v if p['ent'].weekday()>=0 and ((p['ext'].date()-p['ent'].date()).days>=1) and (p['ent'].weekday()>p['ext'].weekday() or (p['ext'].date()-p['ent'].date()).days>=5))
print('N 2021-26: op',len(v),'ogni anno ~',round(len(v)/5.95,1),'notte',night,round(100*night/max(len(v),1),1),'% weekend(a cavallo del sabato)',wk)
vs=[p for p in allSI if 2021<=p['ext'].year<=2026]
same=sum(1 for p in vs if p['ent'].date()==p['ext'].date())
print('SI 2021-26: op',len(vs),'stesso giorno',same,round(100*same/max(len(vs),1),2),'% ritenzione vs N',round(100*len(vs)/max(len(v),1),1),'%')
print('\n== lati N 2021-26'); 
for sd in('buy','sell'):
    w=[p['pnl'] for p in v if p['side']==sd]; print(sd,len(w),'PF',round(pf(w),2),round(sum(w),0))
print('\n== distribuzione orario ingresso N (ora server), 2021-26')
print(sorted(collections.Counter(p['ent'].hour for p in v).items()))
with open(OUT,'w',newline='') as fo:
    w=csv.DictWriter(fo,fieldnames=list(out[0].keys()),delimiter=';'); w.writeheader(); w.writerows(out)
