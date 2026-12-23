# Approfondimento US30_M15_h (ORB Master, R97): sola lettura dei report gia' estratti. Uso: python3 -I us30h_approfondisci.py <cartella_estratta_con_slash>
import glob,re,sys,collections,datetime as dt
import numpy as np, pandas as pd
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0',''))
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
def us_dst(t):
    u=t-dt.timedelta(hours=1); y=u.year
    return dt.datetime.combine(nth_sunday(y,3,1),dt.time(7))<=u<dt.datetime.combine(nth_sunday(y,11,0),dt.time(6))
def trades(job):
    h=glob.glob(B+'UBSR97_%s_*/*/report/*.htm'%job)[0]
    t=open(h,'rb').read().decode('utf-16'); opens=collections.defaultdict(list); out=[]
    for m in rx.finditer(t):
        ts=dt.datetime.strptime(m.group(1),'%Y.%m.%d %H:%M:%S'); typ,dr=m.group(2),m.group(3)
        vol=float(m.group(4)); px=float(m.group(5)); net=sum(num(x) for x in m.groups()[5:])
        if dr=='in': opens[typ].append((ts,px,vol))
        else:
            k='sell' if typ=='buy' else 'buy'
            e,epx,ev=opens[k].pop(0) if opens[k] else (ts,px,vol)
            out.append(dict(entry=e,exit=ts,dir=k,epx=epx,xpx=px,vol=ev,net=net))
    return pd.DataFrame(out)
def sel(job_base,mod):
    fr=[]
    for v in 'AB':
        d=trades('US3h%s%s'%(v,mod)); d['ver']=v; fr.append(d[[(v=='B')==us_dst(e) for e in d.entry]])
    return pd.concat(fr).sort_values('exit').reset_index(drop=True)
def pf(v): v=np.array(v); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
def ddi(v):
    c=np.cumsum(v); pk=np.maximum.accumulate(np.r_[0,c])[1:]; d=pk-c; i=int(d.argmax()); j=int(np.where(c[:i+1]==pk[i])[0][-1]) if i>0 else 0
    return float(d.max()),j,i
M=sel('h','M'); T=sel('h','T')
M=M[M.entry>=dt.datetime(2025,1,1)].reset_index(drop=True)   # stessa finestra del tick
print('operazioni 2025-26: M',len(M),'T',len(T)); 
for nm,D in (('1 minuto',M),('tick',T)):
    n=D.net.values; srt=np.sort(n)[::-1]
    mx=0;cur=0
    for x in n:
        cur=cur+1 if x<0 else 0; mx=max(mx,cur)
    dmax,i0,i1=ddi(n); dur=(D.exit-D.entry).dt.total_seconds()/60
    print('\n==',nm,'== PF %.2f netto %.1f vincenti %.0f%% media vinc %.2f media perd %.2f serie perdenti max %d'%(pf(n),n.sum(),100*(n>0).mean(),n[n>0].mean(),n[n<0].mean(),mx))
    print('senza i 3 migliori PF %.2f | senza il migliore %.2f'%(pf(srt[3:]), pf(srt[1:])))
    print('DD chiuso %.1f dal trade %d (%s) al %d (%s): %d operazioni, %.1f giorni'%(dmax,i0,D.exit[i0].date(),i1,D.exit[i1].date(),i1-i0,(D.exit[i1]-D.exit[i0]).days))
    print('durata minuti mediana %.0f p90 %.0f | <2 min %.1f%% | attraversa il sabato %d | stesso giorno %.0f%%'%(dur.median(),dur.quantile(.9),100*(dur<2).mean(),int(((D.exit.dt.weekday==5)|(D.exit.dt.weekday==6)|((D.exit-D.entry).dt.days>=3)).sum()),100*(D.entry.dt.date==D.exit.dt.date).mean()))
    print('long',(D.dir=='buy').sum(),'PF %.2f'%pf(D.net[D.dir=='buy']),'| short',(D.dir=='sell').sum(),'PF %.2f'%pf(D.net[D.dir=='sell']))
    print('versione A: op',(D.ver=='A').sum(),'PF %.2f'%pf(D.net[D.ver=='A']),'| B: op',(D.ver=='B').sum(),'PF %.2f'%pf(D.net[D.ver=='B']))
    q=D.groupby(D.exit.dt.to_period('Q')).net.agg(['count','sum',lambda s:pf(s)]); q.columns=['op','netto','PF']; print(q.round(2).T.to_string())
    print('trimestri negativi %d su %d'%((q.netto<0).sum(),len(q)))
    print('ora ingresso NY (ore): ',dict(collections.Counter(((D.entry-pd.to_timedelta([5 if us_dst(e) else 6 for e in D.entry],unit='h')).dt.hour)).most_common(4)))
# confronto operazione per operazione 1 minuto contro tick
M2=M.copy(); T2=T.copy(); com=0; dif=[]; usedT=set()
for i,r in M2.iterrows():
    c=T2[(T2.dir==r.dir)&((T2.entry-r.entry).abs()<=pd.Timedelta(minutes=5))&(~T2.index.isin(usedT))]
    if len(c): j=c.index[0]; usedT.add(j); com+=1; dif.append((r.net,T2.net[j]))
print('\ningressi comuni M->T entro 5 min: %d su %d (%.0f%%) | solo M %d | solo T %d'%(com,len(M2),100*com/len(M2),len(M2)-com,len(T2)-com))
dif=np.array(dif); print('sui comuni: netto M %.1f netto T %.1f ; correlazione degli esiti %.2f'%(dif[:,0].sum(),dif[:,1].sum(),np.corrcoef(dif[:,0],dif[:,1])[0,1]))
onlyT=T2[~T2.index.isin(usedT)]; print('operazioni solo-tick: n %d netto %.1f PF %.2f'%(len(onlyT),onlyT.net.sum(),pf(onlyT.net)))
M.to_csv('report/UBS_NOTTE/US30H_TRADES_M_2026-12-23.csv',sep=';',index=False); T.to_csv('report/UBS_NOTTE/US30H_TRADES_T_2026-12-23.csv',sep=';',index=False)
