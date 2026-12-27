# Parser R121: DAX ORB Master (a,c,f) su Dukascopy 2014 + 2019-2025. Uso: python3 ubs_r121_parse.py <cartella_estratta_con_slash/> [data]
import glob,re,sys,collections,datetime as dt,os
import numpy as np, pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-27'
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def head(t):
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'\|([^|]*)\|',s).group(1)
    return dict(qual=g('Qualità dello Storico:'),pf=num(g('Fattore di Profitto:')),op=int(g('Numero di Operazioni di Trading Totali:')),netto=num(g('Profitto Totale Netto:')))
def trades(h):
    t=open(h,'rb').read().decode('utf-16'); H=head(t)
    opens=collections.defaultdict(list); out=[]
    for m in rx.finditer(t):
        ts=dt.datetime.strptime(m.group(1),'%Y.%m.%d %H:%M:%S'); typ,dr=m.group(2),m.group(3); vol=float(m.group(4))
        net=sum(num(x) for x in m.groups()[5:])
        if dr=='in': opens[typ].append((ts,vol))
        else:
            k='sell' if typ=='buy' else 'buy'
            if opens[k]: e,v=opens[k].pop(0)
            else: e,v=ts,vol
            out.append(dict(entry=e,exit=ts,dir=k,vol=v,net=net))
    return H,out
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
def eu_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,-1),dt.time(1)); b=dt.datetime.combine(nth_sunday(y,10,-1),dt.time(1)); return a<=u<b
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,1),dt.time(7)); b=dt.datetime.combine(nth_sunday(y,11,0),dt.time(6)); return a<=u<b
def pf(v):
    v=np.array(v,float); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
def inwin(e):
    cet=e+dt.timedelta(hours=1 if eu_dst(e) else 0); h=cet.hour*60+cet.minute; return 480<=h<570
J=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','report/UBS_NOTTE/JOBS_R121.csv'),sep=';')
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR121_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
valid=sum(1 for v in data.values() if v[0] is not None)
print('passate valide',valid,'/',len(J))
def sel(s,w):
    out=[]
    for v in 'AB':
        H,tr=data.get('DAX%s%s%s'%(s,v,w),(None,[]))
        if H is None: continue
        for t in tr:
            if (v=='B')==us_dst(t['entry']): out.append(dict(t,ver=v))
    return sorted(out,key=lambda z:z['exit'])
def inwindow(tr,a,b): return [t for t in tr if a<=t['entry']<b]
D=dt.datetime
res={}; allrows=[]
for s in 'acf':
    L=sel(s,'L'); Y=sel(s,'Y'); C=sel(s,'C')
    # G0a: 2024-10-01..2025-12-31 L vs C
    La=inwindow(L,D(2024,10,1),D(2026,1,1)); Ca=inwindow(C,D(2024,10,1),D(2026,1,1))
    common=0
    for c in Ca:
        if any(l['dir']==c['dir'] and abs((l['entry']-c['entry']).total_seconds())<=300 for l in La): common+=1
    nL,nC=len(La),len(Ca); frac_big=common/max(nL,nC) if max(nL,nC) else float('nan'); frac_c=common/nC if nC else float('nan')
    g0a_ops=abs(nL-nC)/nC<=0.15 if nC else False
    pfL,pfC=pf([t['net'] for t in La]),pf([t['net'] for t in Ca])
    g0a_pf=abs(pfL-pfC)<=0.25; g0a_com=frac_big>=0.70
    # G0b orologio
    alltr=L+Y
    clk=np.mean([inwin(t['entry']) for t in alltr]) if alltr else float('nan')
    P0=Y+inwindow(L,D(2019,1,1),D(2020,1,1)); IS=inwindow(L,D(2020,1,1),D(2024,1,1)); POST=inwindow(L,D(2024,1,1),D(2026,1,1))
    ALL=P0+IS+POST
    def n(l): return [t['net'] for t in l]
    years={}
    for y in [2014]+list(range(2019,2026)):
        ys=[t for t in ALL if t['entry'].year==y]; years[y]=(len(ys),pf(n(ys)),sum(n(ys)))
    allnets=np.array(n(ALL)); top3=np.sort(allnets)[:-3] if len(allnets)>3 else allnets
    cost1=[t['net']-t['vol']*1.0 for t in ALL]
    d25a=inwindow(L,D(2025,1,1),D(2025,10,1)); d25b=inwindow(L,D(2025,10,1),D(2026,1,1))
    longs=[t['net'] for t in ALL if t['dir']=='buy']; shorts=[t['net'] for t in ALL if t['dir']=='sell']
    g1=len(P0)>=100; g2=pf(n(P0))>=1.20
    ypos=sum(1 for y,(c,p,_) in years.items() if p>1)
    g3=pf(allnets)>=1.20 and ypos>=5
    g4=pf(top3)>=1.05; g5=pf(n(POST))>=1.15; g6=pf(cost1)>=1.10
    res[s]=dict(nL=nL,nC=nC,pfL=pfL,pfC=pfC,common=common,frac_big=frac_big,frac_c=frac_c,g0a=(g0a_ops and g0a_pf and g0a_com),g0a_ops=g0a_ops,g0a_pf=g0a_pf,g0a_com=g0a_com,
        clk=clk,nP0=len(P0),pfP0=pf(n(P0)),nIS=len(IS),pfIS=pf(n(IS)),nPOST=len(POST),pfPOST=pf(n(POST)),nALL=len(ALL),pfALL=pf(allnets),netALL=float(allnets.sum()),
        top3=pf(top3),cost1=pf(cost1),ypos=ypos,years=years,pf25a=pf(n(d25a)),n25a=len(d25a),pf25b=pf(n(d25b)),n25b=len(d25b),pfLong=pf(longs),nLong=len(longs),pfShort=pf(shorts),nShort=len(shorts),
        G1=g1,G2=g2,G3=g3,G4=g4,G5=g5,G6=g6)
    for t in ALL: allrows.append((s,t['ver'],t['entry'],t['exit'],t['dir'],t['vol'],t['net']))
pd.set_option('display.width',250)
for s,r in res.items():
    print('== DAX',s)
    print(' G0a L vs C 2024-10..2025-12: ops L %d C %d (±15%% %s) | PF L %.2f C %.2f (±0,25 %s) | ingressi comuni %d = %.0f%% del maggiore, %.0f%% di C (>=70%% %s) -> %s'%(r['nL'],r['nC'],r['g0a_ops'],r['pfL'],r['pfC'],r['g0a_pf'],r['common'],100*r['frac_big'],100*r['frac_c'],r['g0a_com'],r['g0a']))
    print(' G0b orologio (ingressi in 08:00-09:30 Berlino): %.1f%%'%(100*r['clk']))
    print(' P0 (2014+2019): n %d PF %.2f | IS 2020-23: n %d PF %.2f | POST 2024-25: n %d PF %.2f | 8 anni: n %d PF %.2f netto %.0f'%(r['nP0'],r['pfP0'],r['nIS'],r['pfIS'],r['nPOST'],r['pfPOST'],r['nALL'],r['pfALL'],r['netALL']))
    print(' anni PF>1: %d/8  per anno:'%r['ypos'],' '.join('%d:%.2f(%d)'%(y,p,c) for y,(c,p,_) in r['years'].items()))
    print(' senza top3 %.2f | +1 punto %.2f | long %.2f(%d) short %.2f(%d) | 2025-01..09 %.2f(%d) 2025-10..12 %.2f(%d)'%(r['top3'],r['cost1'],r['pfLong'],r['nLong'],r['pfShort'],r['nShort'],r['pf25a'],r['n25a'],r['pf25b'],r['n25b']))
    print(' G1 %s G2 %s G3 %s G4 %s G5 %s G6 %s'%tuple(r['G'+str(i)] for i in range(1,7)))
print('--- qualita storico ---')
for k in sorted(data):
    H=data[k][0]
    if H: print(k,H['qual'],H['op'],'PF',H['pf'],end=' | ')
print()
G0=all(res[s]['g0a'] for s in 'acf') and all(res[s]['clk']>=0.95 for s in 'acf')
cand=[s for s in 'acf' if all(res[s]['G'+str(i)] for i in range(1,7))]
print('G0 (a e b)',G0,'candidati (G1-G6)',cand)
pd.DataFrame(allrows,columns=['set','ver','entry','exit','dir','vol','net']).to_csv('report/UBS_NOTTE/TRADES_R121_%s.csv'%DATA,sep=';',index=False)
rows=[]
for s,r in res.items():
    d={k:v for k,v in r.items() if k!='years'}
    for y,(c,p,nt) in r['years'].items(): d['n%d'%y]=c; d['pf%d'%y]=p
    d['set']=s; rows.append(d)
pd.DataFrame(rows).to_csv('report/UBS_NOTTE/RISULTATI_R121_%s.csv'%DATA,sep=';',index=False)
# previsioni
a=res['a']
print('P1 G0a tutti',all(res[s]['g0a'] for s in 'acf'),'| P2 G0b',all(res[s]['clk']>=0.95 for s in 'acf'),'| P3 a P0>=1,20',a['pfP0']>=1.2,'| P4 a IS>=1,40',a['pfIS']>=1.4,'| P5 >=1 candidato',len(cand)>=1,'| P6 a >=5 anni',a['ypos']>=5,'| P7 a POST>=1,15',a['pfPOST']>=1.15,'| P8 IS>P0 tutti',all(res[s]['pfIS']>res[s]['pfP0'] for s in 'acf'),'| P9 18 valide',valid==18)
