import glob,re,sys,datetime as D,collections,statistics as S
B=sys.argv[1]
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%',''))
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
res={}
for h in sorted(glob.glob(B+'UBSR104_*/*/report/*.htm')):
    job=re.search(r'UBSR104_([A-Z0-9]+)_M',h).group(1)
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k:(re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s) or [None,None])[1]
    pos=[];open_=[]
    for m in row.finditer(t):
        ts,dl,ty,io,vol,px,c,sw,p=m.groups(); v=num(c)+num(sw)+num(p)
        if io=='in': open_.append(dict(t=dt(ts),dir=ty,vol=float(vol),px=float(px),v=v))
        else:
            a=open_.pop(0) if open_ else None
            if a is None: continue
            a['t2']=dt(ts); a['px2']=float(px); a['v']+=v; pos.append(a)
    res[job]=dict(pf=num(g('Fattore di Profitto') or '0'),op=int(g('Numero di Operazioni di Trading Totali') or 0),net=num(g('Profitto Totale Netto') or '0'),
      dd=g('Equità Drawdown Massima'),q=g('Qualità dello Storico'),pos=pos)
def pf(ps):
    gp=sum(x for x in ps if x>0); gl=-sum(x for x in ps if x<0); return (round(gp/gl,2) if gl else float('inf'),len(ps),round(sum(ps),1))
def top3(ps):
    q=sorted(ps,reverse=True)[3:]; return pf(q) if q else None
print('=== tester')
for j,r in res.items(): print(j,'PF',r['pf'],'op',r['op'],'net',r['net'],'dd',r['dd'],'q',r['q'],'parsed',len(r['pos']))
for sp in ('A5','A10'):
    print('=== spread',sp)
    allp=[]
    for b in 'ABC':
        r=res[sp+b]; ps=[p['v'] for p in r['pos']]; allp+=r['pos']
        yrs=collections.defaultdict(list)
        for p in r['pos']: yrs[p['t2'].year].append(p['v'])
        print(b,'PF/n/net',pf(ps),'top3-out',top3(ps),'anni',{y:(pf(v)[0],len(v)) for y,v in sorted(yrs.items())})
    ps=[p['v'] for p in allp]
    yrs=collections.defaultdict(list)
    for p in allp: yrs[p['t2'].year].append(p['v'])
    print('TOT',pf(ps),'top3-out',top3(ps),'anni +',sum(1 for v in yrs.values() if sum(v)>0),'/',len(yrs))
    # 2018-2026.11 (wim window)
    w=[p['v'] for p in allp if p['t2']>=D.datetime(2018,1,1)]; print('2018+',pf(w),'top3-out',top3(w))
    ov=sum(1 for p in allp if p['t2'].date()!=p['t'].date()); wk=sum(1 for p in allp if any((p['t']+D.timedelta(days=k)).weekday()==5 for k in range((p['t2'].date()-p['t'].date()).days+1)))
    print('overnight',ov,'/',len(allp),'weekend',wk)
    dur=[(p['t2']-p['t']).total_seconds()/3600 for p in allp]; print('durata h mediana',round(S.median(dur),1),'p90',round(sorted(dur)[int(.9*len(dur))],1))
    lg=[p['v'] for p in allp if p['dir']=='buy']; sh=[p['v'] for p in allp if p['dir']=='sell']; print('long',pf(lg),'short',pf(sh))
    hrs=collections.Counter(p['t'].hour for p in allp); print('ore ingresso BCM',sorted(hrs.items()))
    sl=[abs(p['px2']-p['px'])/p['px']*100 for p in allp]; print('mov % mediana',round(S.median(sl),2))
    print('vol medio',round(S.mean(p['vol'] for p in allp),2),'vol min/max',min(p['vol'] for p in allp),max(p['vol'] for p in allp),'prezzo ingresso medio',round(S.mean(p['px'] for p in allp),1))
    print('2022 PF',pf([p['v'] for p in allp if p['t2'].year==2022]))
