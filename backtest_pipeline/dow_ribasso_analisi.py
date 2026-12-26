# Analisi per episodio di ribasso (criteri: report/DOW_STRESS_RIBASSO_CRITERI_2026-12-26.md). python3 -I dow_ribasso_analisi.py <ep29/> <ep63/> <ep95/>
import glob,re,sys,collections,datetime as D
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def trades(h):
    t=open(h,'rb').read().decode('utf-16'); op={'buy':[], 'sell':[]}; out=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); v=num(c)+num(sw)+num(p)
        if io=='in': op[ty].append((dt,v))
        else:
            opp='buy' if ty=='sell' else 'sell'
            if op[opp]:
                a,va=op[opp].pop(0); out.append((a,dt,va+v,opp))
    return out
EP=[('2015-16','2015-05-19','2016-02-11'),('2018-Q1','2018-01-26','2018-03-23'),('2018-Q4','2018-10-03','2018-12-24'),('2020 Covid','2020-02-12','2020-03-23'),('2022','2022-01-04','2022-09-30'),('2024-12/2025','2024-12-04','2025-04-08'),('2026-02/03','2026-02-10','2026-03-27'),('2026-08/12','2026-08-05','2026-12-15')]
def win(e): return D.datetime.fromisoformat(e[1]), D.datetime.fromisoformat(e[2])+D.timedelta(days=11)
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l>0 else float('inf')
def rep(name,tr):
    print('==',name,'operazioni',len(tr),'periodo',min(t[0] for t in tr).date(),max(t[0] for t in tr).date())
    inall=[]; 
    for e in EP:
        a,b=win(e); s=[t for t in tr if a<=t[0]<b]
        if not s: continue
        v=[t[2] for t in s]; day=collections.defaultdict(float)
        for t in s: day[t[1].date()]+=t[2]
        print('  %-14s n %3d  PF %5.2f  netto %8.0f  giorno peggiore %5.2f%%  long %d short %d'%(e[0],len(s),pf(v),sum(v),min(day.values())/800.0,sum(t[3]=='buy' for t in s),sum(t[3]=='sell' for t in s)))
        inall+=s
    ids=set(id(t) for t in inall); fuori=[t for t in tr if id(t) not in ids]
    if inall:
        d=collections.defaultdict(float)
        for t in inall: d[t[1].date()]+=t[2]
        print('  TUTTI EPISODI  n %3d  PF %5.2f  netto %8.0f  giorno peggiore %5.2f%%'%(len(inall),pf([t[2] for t in inall]),sum(t[2] for t in inall),min(d.values())/800.0))
    print('  FUORI          n %3d  PF %5.2f  netto %8.0f'%(len(fuori),pf([t[2] for t in fuori]),sum(t[2] for t in fuori)))
def one(base,pat):
    return glob.glob(base+pat+'/*/report/*.htm')[0]
e29,e63,e95=sys.argv[1:4]
rep('DowCla MEDIO F60 2020-26',trades(one(e29,'UBSR29_MEDIOF60_M1_*')))
for pr in ('MEDIO','PROP','ALTO'):
    pass
rep('ScalpTommy MEDIO W1+W2',trades(one(e63,'UBSR63_MEDIOFW1_*'))+trades(one(e63,'UBSR63_MEDIOFW2_*')))
rep('DowMax MEDIO W1+W2',trades(one(e95,'UBSR95_MEDIOFW1_*'))+trades(one(e95,'UBSR95_MEDIOFW2_*')))
