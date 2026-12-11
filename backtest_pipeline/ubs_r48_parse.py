# Uso: python3 -I backtest_pipeline/ubs_r48_parse.py <cartella_estratta_con_slash/> [data]   (criteri: report/UBS_R48_CRITERI_2026-12-10.md)
import glob,re,sys,collections,datetime as D
import pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-11'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R48.csv',sep=';'); DEP=80000.0
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]; INS={}
for _,r in J.iterrows():
    hs=glob.glob(B+'UBSR48_%s_M*/*/report/*.htm'%r.job)
    if not hs: rows.append(dict(job=r.job,ko=1)); continue
    t=open(hs[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ins=[]; day=collections.defaultdict(float); yr=collections.defaultdict(float); ev=[]; nout=0
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,pp=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); p=num(c)+num(sw)+num(pp)
        day[ts[:10]]+=p; ev.append((dt,float(vol) if io=='in' else -float(vol)))
        if io=='in': ins.append((dt,ty))
        if io=='out': yr[ts[:4]]+=p; nout+=1
    ev.sort(); cum=0.0; wk=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a,b=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b.date()-a.date()).days>=1:
            d=a.date()
            while d<b.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wk.append(a.strftime('%Y-%m-%d %a %H:%M')+'>'+b.strftime('%m-%d %a %H:%M')); break
    ddu=num(g('Equità Drawdown Massima').split('(')[0]); posy=sum(1 for v in yr.values() if v>0)
    INS[r.job]=ins
    rows.append(dict(job=r.job,set=r.gruppo.split('_')[1],var=r.gruppo.split('_')[2],win=r.job[-1],sym=r.simbolo,ko=0,q=g('Qualità dello Storico'),pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),
      net=num(g('Profitto Totale Netto')),ddu=ddu,dd80=ddu/DEP*100,worst=min(day.values())/DEP*100 if day else 0,yrs='%d/%d'%(posy,len(yr)),wk=len(wk),wkd=';'.join(wk[:3])))
R=pd.DataFrame(rows)
def comm(a,b,tol=300):
    if not a: return float('nan')
    bb=[(t,y) for t,y in b]; k=0
    for t,y in a:
        if any(y==y2 and abs((t-t2).total_seconds())<=tol for t2,y2 in bb): k+=1
    return k/len(a)*100
cj=[]
for _,r in R.iterrows():
    if r.ko: cj.append(float('nan')); continue
    ctl=[j for j in J.job if J.set_index('job').gruppo[j]=='R48_%s_V0'%r.set and j[-1]==r.win][0]
    cj.append(comm(INS.get(ctl,[]),INS.get(r.job,[])) if r.var!='V0' else 100.0)
R['comune5m']=cj
R.to_csv('report/UBS_NOTTE/RISULTATI_R48_%s.csv'%DATA,sep=';',index=False)
pd.set_option('display.width',250); print('KO:',int(R.ko.sum()),'su',len(R)); print(R[R.ko==0].drop(columns=['ko','wkd']).round(2).to_string(index=False))
print(R[(R.ko==0)&(R.wk>0)][['job','wk','wkd']].to_string(index=False))
