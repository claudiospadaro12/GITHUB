#!/usr/bin/env python3
"""Giorno peggiore insieme JackTsla + ArtuTsla da R68 (MEDIO/ALTO). Uso: python3 -I worstday_jack_artu.py <cartella R68 estratta con / finale>"""
import glob,re,sys,collections,datetime as D
B=sys.argv[1]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def trades(job):
    g=glob.glob(B+'UBSR68_%s_*/*/report/*.htm'%job)
    if not g: return None
    t=open(g[0],'rb').read().decode('utf-16'); sec=t[t.find('<b>Affare</b>'):]
    ins=collections.deque(); tl=[]
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',sec,re.S):
        c=[x.strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)]
        if len(c)<13 or c[2]!='TSLAD_T': continue
        ts,deal,sym,ty,io,vol,price,order,com,swp,pr,bal,cm=c[:13]
        if io=='in': ins.append((P(ts),ty,num(vol)))
        else:
            opp='buy' if ty=='sell' else 'sell'
            for j,x in enumerate(ins):
                if x[1]==opp: a=x; del ins[j]; break
            else: continue
            tl.append(dict(o=a[0],c=P(ts),net=num(com)+num(swp)+num(pr)))
    return tl
def serie(e,prof):  # prof 'M' o 'H'
    out=[]
    for fin in ('A','B'):
        S=trades('%s%s%sS'%(e,prof,fin)); I=trades('%s%s%sI'%(e,prof,fin))
        if S is None or I is None: raise SystemExit('manca '+e+prof+fin)
        out+=[x for x in S if dst(x['o'].date())]+[x for x in I if not dst(x['o'].date())]
    return sorted(out,key=lambda x:x['o'])
CAP=80000.0
def daily(tl):
    d=collections.defaultdict(float)
    for x in tl: d[x['c'].date()]+=x['net']
    return d
def pfun(v): return round(100*v/CAP,2)
for prof,nome in (('M','MEDIO'),('H','ALTO')):
    J=serie('JAC',prof); A=serie('ART',prof)
    dj=daily(J); da=daily(A); days=sorted(set(dj)|set(da))
    comb={k:dj.get(k,0)+da.get(k,0) for k in days}
    wj=min(dj.items(),key=lambda kv:kv[1]); wa=min(da.items(),key=lambda kv:kv[1]); wc=min(comb.items(),key=lambda kv:kv[1])
    print('=====',nome,'operazioni Jack',len(J),'Artu',len(A))
    print('peggior giorno chiuso Jack',wj[0],pfun(wj[1]),'% | Artu',wa[0],pfun(wa[1]),'% | INSIEME',wc[0],pfun(wc[1]),'% (Jack',pfun(dj.get(wc[0],0)),'Artu',pfun(da.get(wc[0],0)),')')
    print('somma dei due peggiori singoli',pfun(wj[1]+wa[1]),'% (coincidenza forzata)')
    print('giorni con perdita chiusa > 1%: Jack',sum(1 for v in dj.values() if v<-0.01*CAP),'Artu',sum(1 for v in da.values() if v<-0.01*CAP),'insieme',sum(1 for v in comb.values() if v<-0.01*CAP))
    both_loss=sum(1 for k in days if dj.get(k,0)<0 and da.get(k,0)<0); anyc=sum(1 for k in days if dj.get(k,0)!=0 or da.get(k,0)!=0)
    print('giorni con chiusure di entrambi',sum(1 for k in days if k in dj and k in da),'di cui entrambi in perdita',both_loss,'| giorni con chiusure',anyc)
    # sovrapposizione temporale
    ev=[]
    for x in J: ev.append((x['o'],x['c'],'J',x['net']))
    for x in A: ev.append((x['o'],x['c'],'A',x['net']))
    daysopen=collections.defaultdict(set)
    for o,c,w,n in ev:
        d=o.date()
        while d<=c.date(): daysopen[d].add(w); d+=D.timedelta(days=1)
    anyopen=[d for d,s in daysopen.items()]; both=[d for d,s in daysopen.items() if len(s)==2]
    print('giorni con almeno una posizione aperta',len(anyopen),'entrambe aperte',len(both),round(100*len(both)/len(anyopen),1),'%')
    ov=[]
    for x in J:
        for y in A:
            if x['o']<y['c'] and y['o']<x['c']: ov.append((x['net']+y['net'],x,y))
    print('coppie di operazioni sovrapposte',len(ov),'perdita combinata peggiore',pfun(min(o[0] for o in ov)) if ov else None,'% ; entrambe in perdita',sum(1 for o in ov if o[1]['net']<0 and o[2]['net']<0))
    print('perdita singola massima: Jack',pfun(min(x['net'] for x in J)),'% Artu',pfun(min(x['net'] for x in A)),'% -> somma (limite superiore con gap non incluso)',pfun(min(x['net'] for x in J)+min(x['net'] for x in A)),'%')
