# Parser R122: DaxA (DAX_M15_a) set nostri + variante K. Uso: python3 -I backtest_pipeline/ubs_r122_parse.py <cartella_estratta/> [data]  (da /home/user/GITHUB)
import glob,re,sys,collections,datetime as dt,os,statistics
import numpy as np, pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-28'
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def head(t):
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    dd=g('Equità Drawdown Massima'); 
    return dict(qual=g('Qualità dello Storico:'),pf=num(g('Fattore di Profitto:')),op=int(g('Numero di Operazioni di Trading Totali:')),netto=num(g('Profitto Totale Netto:')),dd=num(dd.split('(')[0]))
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
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,1),dt.time(7)); b=dt.datetime.combine(nth_sunday(y,11,0),dt.time(6)); return a<=u<b
def eu_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    a=dt.datetime.combine(nth_sunday(y,3,-1),dt.time(1)); b=dt.datetime.combine(nth_sunday(y,10,-1),dt.time(1)); return a<=u<b
def cet(t): return t+dt.timedelta(hours=1 if eu_dst(t) else 0)
def pf(v):
    v=np.array(v,float)
    if len(v)==0: return float('nan')
    g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
J=pd.read_csv('report/UBS_NOTTE/JOBS_R122.csv',sep=';')
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR122_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
valid=sum(1 for v in data.values() if v[0] is not None); print('passate valide',valid,'/',len(J))
for k in sorted(data):
    H=data[k][0]
    if H: print(k,'qual',H['qual'],'op',H['op'],'PF',H['pf'],'netto',H['netto'],'DDeq',H['dd'])
def sel(s,w):
    out=[]
    for v in 'AB':
        H,tr=data.get('%s%s%s'%(s,v,w),(None,[]))
        if H is None: continue
        for t in tr:
            if (v=='B')==us_dst(t['entry']): out.append(dict(t,ver=v))
    return sorted(out,key=lambda z:z['exit'])
def n(l): return [t['net'] for t in l]
def win(tr,a,b): return [t for t in tr if a<=t['entry']<b]
D=dt.datetime
SL={'N':0.1,'P':1.6,'M':3.2,'H':5.3,'K':3.2}
def weekends(tr):
    c=[]
    for t in tr:
        d=t['entry'].date()
        while d<t['exit'].date():
            d+=dt.timedelta(days=1)
            if d.weekday()==5: c.append(t); break
    return c
def worstday(tr):
    day=collections.defaultdict(float)
    for t in tr: day[t['exit'].date()]+=t['net']
    k=min(day,key=day.get) if day else None
    return (day[k]/80000*100,str(k)) if k else (float('nan'),'')
def closed_dd(tr):
    c=0;pk=0;dd=0
    for t in sorted(tr,key=lambda z:z['exit']):
        c+=t['net']; pk=max(pk,c); dd=max(dd,pk-c)
    return dd
def late(tr):
    # esce dopo la fine finestra 09:30 CET o in altro giorno
    k=0
    for t in tr:
        e=cet(t['exit']); en=cet(t['entry'])
        if e.date()!=en.date() or e.hour*60+e.minute>570: k+=1
    return k
R={}
for s in 'NPMHK':
    T=sel(s,'T'); L=sel(s,'L')
    R[s]=dict(T=T,L=L)
print('\n=== TICK (D30EUR_T 2025-01..2026-11-13), versione per stagione ===')
rows=[]
for s in 'NPMHK':
    T=R[s]['T']
    if not T: continue
    g=sum(abs(x) for x in n(T)); lot=np.mean([t['vol'] for t in T])
    p1=win(T,D(2025,1,1),D(2025,10,1)); p2=win(T,D(2025,10,1),D(2027,1,1)); p3=win(T,D(2026,1,1),D(2027,1,1))
    wd=worstday(T); wk=weekends(T)
    rows.append(dict(set=s,fin='T',n=len(T),pf=pf(n(T)),net=sum(n(T)),lordo_abs=g,lot_medio=lot,lot_rel=lot/SL[s],ddchiuso=closed_dd(T),dd_pct=closed_dd(T)/800,worst_day_pct=wd[0],worst_day=wd[1],
        late=late(T),late_pct=100*late(T)/len(T),wk=len(wk),n25a=len(p1),pf25a=pf(n(p1)),n25b=len(p2),pf25b=pf(n(p2)),n26=len(p3),pf26=pf(n(p3)),netIS=0))
print(pd.DataFrame(rows).round(2).to_string(index=False))
T_rows=rows
print('\nDD equity dei report per versione (non per stagione):')
for s in 'NPMHK':
    for v in 'AB':
        H=data.get('%s%sT'%(s,v),(None,))[0]
        if H: print(s,v,'DD eq %.1f (%.2f%% di 80.000) PF %.2f op %d'%(H['dd'],H['dd']/800,H['pf'],H['op']))
print('\n=== 1 MINUTO (DAXD_T 2019-2025) ===')
rows=[]
for s in 'PMHK':
    L=R[s]['L']
    if not L: continue
    wd=worstday(L); wk=weekends(L)
    yrs={y:(len([t for t in L if t['entry'].year==y]),pf([t['net'] for t in L if t['entry'].year==y])) for y in range(2019,2026)}
    rows.append(dict(set=s,fin='L',n=len(L),pf=pf(n(L)),net=sum(n(L)),lot_medio=np.mean([t['vol'] for t in L]),ddchiuso=closed_dd(L),dd_pct=closed_dd(L)/800,worst_day_pct=wd[0],worst_day=wd[1],late_pct=100*late(L)/len(L),wk=len(wk),
        ypos=sum(1 for y,(c,p) in yrs.items() if p>1),**{'pf%d'%y:p for y,(c,p) in yrs.items()}))
print(pd.DataFrame(rows).round(2).to_string(index=False)); L_rows=rows
# G0
N=R['N']['T']; pfN=pf(n(N)); g0=168<=len(N)<=178 and abs(pfN-1.07)<=0.03
print('\nG0 N-T: op %d (168-178), PF %.3f (1,04-1,10) -> %s'%(len(N),pfN,g0))
# G1 linearita
gN=sum(abs(x) for x in n(N))
for s,ref in (('P',16),('M',32),('H',53)):
    T=R[s]['T']; g=sum(abs(x) for x in n(T)); r=g/gN
    print('G1 %s: somma|profitti|+|perdite| / N = %.1f (atteso %d, +-25%% %d-%d) %s | PF %.2f vs N %.2f (+-0,05 %s) | lotto medio/StartLots %.2f'%(s,r,ref,ref*.75,ref*1.25,0.75*ref<=r<=1.25*ref,pf(n(T)),pfN,abs(pf(n(T))-pfN)<=0.05,np.mean([t['vol'] for t in T])/SL[s]))
# G2
for s,obj,lim in (('P',2400,1.5),('M',4800,3.0),('H',8000,4.5)):
    T=R[s]['T']; dd=closed_dd(T); wd=worstday(T)
    ddeq=max(data.get('%sAT'%s,(dict(dd=0),))[0]['dd'],data.get('%sBT'%s,(dict(dd=0),))[0]['dd'])
    print('G2 %s: DD chiuso %.0f = %.2fx obiettivo %d (0,7-1,3 %s) | DD equity massimo dei due report %.0f (%.2fx) | peggior giorno %.2f%% (<= %.1f%% %s) %s'%(s,dd,dd/obj,obj,0.7<=dd/obj<=1.3,ddeq,ddeq/obj,wd[0],lim,-wd[0]<=lim,wd[1]))
# G3
M_T=R['M']['T']; K_T=R['K']['T']; M_L=R['M']['L']; K_L=R['K']['L']
print('\nG3a: K quota operazioni che escono dopo fine finestra: T %.1f%% (M %.1f%%) | L %.1f%% (M %.1f%%) (K chiude ogni giorno se <5%%)'%(100*late(K_T)/max(1,len(K_T)),100*late(M_T)/len(M_T),100*late(K_L)/max(1,len(K_L)),100*late(M_L)/len(M_L)))
for w,K,M in (('T',K_T,M_T),('L',K_L,M_L)):
    nk,nm=sum(n(K)),sum(n(M))
    print('G3b %s: netto K %.0f / M %.0f = %.0f%% (>=70%%) | PF K %.2f vs M %.2f (>= M-0,10) | op K %d M %d'%(w,nk,nm,100*nk/nm if nm else float('nan'),pf(n(K)),pf(n(M)),len(K),len(M)))
# G4
for s in 'PMH':
    for w in 'TL':
        wk=weekends(R[s][w])
        print('G4',s,w,'weekend',len(wk),[ (t['entry'].strftime('%Y-%m-%d %a %H:%M'),t['exit'].strftime('%m-%d %a %H:%M')) for t in wk])
# G5 G6
M=R['M']['T']; p26=win(M,D(2026,1,1),D(2027,1,1))
print('\nG5 M tick: 2025-01..09 PF %.2f (%d) | 2025-10..2026-11 PF %.2f (%d) | 2026 PF %.2f (%d) | PF L MEDIO 2019-25 %.2f (R121 a: 1,34 a 0,1 lotti, 622 op)'%(pf(n(win(M,D(2025,1,1),D(2025,10,1)))),len(win(M,D(2025,1,1),D(2025,10,1))),pf(n(win(M,D(2025,10,1),D(2027,1,1)))),len(win(M,D(2025,10,1),D(2027,1,1))),pf(n(p26)),len(p26),pf(n(M_L))))
print('G6: PF 2026 M tick %.2f con %d op -> %s'%(pf(n(p26)),len(p26),'SEGNALE per Claudio' if pf(n(p26))<1 and len(p26)>=40 else ('operazioni < 40: non decidibile' if len(p26)<40 else 'ok')))
for q in ('N','M'):
    T=R[q]['T']
    for a,b,lab in ((D(2025,1,1),D(2025,4,1),'2025Q1'),(D(2025,4,1),D(2025,7,1),'Q2'),(D(2025,7,1),D(2025,10,1),'Q3'),(D(2025,10,1),D(2026,1,1),'Q4'),(D(2026,1,1),D(2026,4,1),'2026Q1'),(D(2026,4,1),D(2026,7,1),'Q2'),(D(2026,7,1),D(2026,10,1),'Q3'),(D(2026,10,1),D(2027,1,1),'Q4')):
        w=win(T,a,b); print(q,lab,len(w),'PF %.2f net %.0f'%(pf(n(w)),sum(n(w))),end=' | ')
    print()
pd.DataFrame(T_rows+L_rows).to_csv('report/UBS_NOTTE/RISULTATI_R122_%s.csv'%DATA,sep=';',index=False)
allr=[]
for s in 'NPMHK':
    for w in 'TL':
        for t in R[s][w]: allr.append((s,w,t['ver'],t['entry'],t['exit'],t['dir'],t['vol'],t['net']))
pd.DataFrame(allr,columns=['set','fin','ver','entry','exit','dir','vol','net']).to_csv('report/UBS_NOTTE/TRADES_R122_%s.csv'%DATA,sep=';',index=False)
