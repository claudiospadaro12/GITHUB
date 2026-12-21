import glob,re,sys,datetime as D,collections
B=sys.argv[1]
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%',''))
def dst(d): return D.date(2018,3,11)<=d<D.date(2018,11,4)
res={}
for h in sorted(glob.glob(B+'UBSR86_*/*/report/*.htm')):
    job=re.search(r'UBSR86_([A-Z0-9]+)_M',h).group(1)
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k:(re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s) or [None,None])[1]
    pos=[];open_=[];dayk=collections.defaultdict(float)
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); v=num(c)+num(sw)+num(p)
        if io=='in': open_.append([ts,v])
        else:
            a=open_.pop(0) if open_ else [ts,0.0]; pos.append((a[0],ts,a[1]+v))
        dayk[ts[:10]]+=v
    res[job]=dict(pf=num(g('Fattore di Profitto') or '0'),op=int(g('Numero di Operazioni di Trading Totali') or 0),net=num(g('Profitto Totale Netto') or '0'),
      dd=g('Equità Drawdown Massima'),q=g('Qualità dello Storico'),pos=pos,wd=min(dayk.values()) if dayk else 0)
def pf(ps):
    gp=sum(x for x in ps if x>0); gl=-sum(x for x in ps if x<0); return (gp/gl if gl else float('inf'),len(ps),sum(ps))
print('job  PF(rep) op net dd qual')
for j,r in res.items(): print(j,r['pf'],r['op'],r['net'],r['dd'],r['q'],'worstday',round(r['wd'],1))
print('--- per regime')
for j in('YZ08','YZ10'):
    print(j,[round(x,2) for x in pf([p[2] for p in res[j]['pos']])])
print('YenZoe ribasso 2008+2010',[round(x,2) for x in pf([p[2] for j in('YZ08','YZ10') for p in res[j]['pos']])])
for e in('KIR','ART','JAC'):
    S=res[e+'18S']['pos'];I=res[e+'18I']['pos']
    sel=[p[2] for p in S if dst(D.datetime.strptime(p[0],'%Y.%m.%d %H:%M:%S').date())]+[p[2] for p in I if not dst(D.datetime.strptime(p[0],'%Y.%m.%d %H:%M:%S').date())]
    print(e,'2018 versione giusta per stagione',[round(x,2) for x in pf(sel)],'| solo S',[round(x,2) for x in pf([p[2] for p in S])],'| solo I',[round(x,2) for x in pf([p[2] for p in I])])
print('NasLory 2016',[round(x,2) for x in pf([p[2] for p in res['NL16']['pos']])])
print('ZoeNikkey 2021',[round(x,2) for x in pf([p[2] for p in res['ZN21']['pos']])],'2022',[round(x,2) for x in pf([p[2] for p in res['ZN22']['pos']])],'2021+22',[round(x,2) for x in pf([p[2] for j in('ZN21','ZN22') for p in res[j]['pos']])])
