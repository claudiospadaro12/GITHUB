import glob,re,sys,datetime as D,collections,statistics as S
B=sys.argv[1]
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%',''))
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def nth_sun(y,m,n):
    d=D.datetime(y,m,1)
    while d.weekday()!=6: d+=D.timedelta(days=1)
    return d+D.timedelta(days=7*(n-1))
def dst(d):  # US DST by calendar date
    return nth_sun(d.year,3,2).date()<=d.date()<nth_sun(d.year,11,1).date()
res={}
for h in sorted(glob.glob(B+'UBSR105_*/*/report/*.htm')):
    job=re.search(r'UBSR105_([A-Z0-9]+)_M',h).group(1)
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
print('=== tester (tutte le versioni)')
for j,r in res.items(): print(j,'PF',r['pf'],'op',r['op'],'net',r['net'],'dd',r['dd'],'q',r['q'],'parsed',len(r['pos']))
def ny(p,key='t'):
    return p[key]-D.timedelta(hours=5 if dst(p[key]) else 6)
tot={}
for sp in ('5','10'):
    print('=== spread',sp)
    allp=[];dis=0
    for b in 'ABC':
        keep=[]
        for ver in 'AB':
            for p in res['P'+sp+b+ver]['pos']:
                right='B' if dst(p['t']) else 'A'
                if right==ver: keep.append(p)
                else: dis+=1
        keep.sort(key=lambda p:p['t']); allp+=keep
        ps=[p['v'] for p in keep]; yrs=collections.defaultdict(list)
        for p in keep: yrs[p['t2'].year].append(p['v'])
        print(b,'PF/n/net',pf(ps),'top3-out',top3(ps),'anni',{y:(pf(v)[0],len(v)) for y,v in sorted(yrs.items())})
    print('scartate (versione sbagliata)',dis)
    ps=[p['v'] for p in allp]; yrs=collections.defaultdict(list)
    for p in allp: yrs[p['t2'].year].append(p['v'])
    print('TOT',pf(ps),'top3-out',top3(ps),'anni +',sum(1 for v in yrs.values() if sum(v)>0),'/',len(yrs))
    w=[p['v'] for p in allp if p['t2']>=D.datetime(2018,1,1)]; print('2018+',pf(w),'top3-out',top3(w))
    # V1
    inwin=0
    for p in allp:
        n=ny(p); mm=n.hour*60+n.minute
        if 9*60+30<=mm<=15*60+45 and n.weekday()<5: inwin+=1
    print('V1 ingressi 09:30-15:45 NY',inwin,'/',len(allp),round(100*inwin/len(allp),1),'%')
    # V2
    ov=sum(1 for p in allp if p['t2'].date()!=p['t'].date())
    wk=sum(1 for p in allp if any((p['t']+D.timedelta(days=k)).weekday()==5 for k in range((p['t2'].date()-p['t'].date()).days+1)))
    print('V2 non stesso giorno',ov,'weekend',wk,'stesso giorno %',round(100*(1-ov/len(allp)),1))
    sm=sum(1 for p in allp if p['t'].replace(second=0)==p['t2'].replace(second=0))
    print('V3 stesso minuto',sm,'/',len(allp),round(100*sm/len(allp),1),'%')
    hr=collections.Counter((ny(p).hour,ny(p).minute//30*30) for p in allp); print('ingresso NY (ora,mezz)',sorted(hr.items()))
    first=sum(1 for p in allp if ny(p).hour==9 and ny(p).minute<=31); print('ingressi 09:30-09:31 NY',first)
    dur=[(p['t2']-p['t']).total_seconds()/60 for p in allp]; print('durata min mediana',round(S.median(dur),1),'p90',round(sorted(dur)[int(.9*len(dur))],1))
    lg=[p['v'] for p in allp if p['dir']=='buy']; sh=[p['v'] for p in allp if p['dir']=='sell']; print('long',pf(lg),'short',pf(sh))
    print('win%',round(100*sum(1 for x in ps if x>0)/len(ps),1))
    print('2022 PF',pf([p['v'] for p in allp if p['t2'].year==2022]))
    notional=[p['vol']*p['px'] for p in allp]; print('nozionale medio',round(S.mean(notional)),'vol medio',round(S.mean(p['vol'] for p in allp),1))
    for e in (0.001,0.002,0.003):
        q=[p['v']-2*e*p['vol']*p['px'] for p in allp]; print('slippage extra',e*100,'% per lato PF',pf(q))
    tot[sp]=allp
