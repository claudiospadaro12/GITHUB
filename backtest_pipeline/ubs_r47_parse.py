# Uso: python3 -I backtest_pipeline/ubs_r47_parse.py <cartella_estratta_con_slash/> [data]   (criteri: report/UBS_R47_CRITERI_2026-12-10.md)
import glob,re,sys,collections,datetime as D
import pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-11'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R47.csv',sep=';'); DEP=80000.0
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    hs=glob.glob(B+'UBSR47_%s_M*/*/report/*.htm'%r.job)
    if not hs: rows.append(dict(job=r.job,ko=1)); continue
    t=open(hs[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    day=collections.defaultdict(float); yr=collections.defaultdict(float); ev=[]; nout=0
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,pp=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); p=num(c)+num(sw)+num(pp)
        day[ts[:10]]+=p; ev.append((dt,float(vol) if io=='in' else -float(vol)))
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
    rows.append(dict(job=r.job,file=r.file[:10],sym=r.simbolo,ko=0,q=g('Qualità dello Storico'),pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),
      net=num(g('Profitto Totale Netto')),ddu=ddu,dd80=ddu/DEP*100,worst=min(day.values())/DEP*100 if day else 0,yrs='%d/%d'%(posy,len(yr)),wk=len(wk),wkd=';'.join(wk[:3])))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R47_%s.csv'%DATA,sep=';',index=False)
pd.set_option('display.width',250); print('KO:',int(R.ko.sum()),'su',len(R)); print(R[R.ko==0].drop(columns=['ko','wkd']).round(2).to_string(index=False))
print(R[(R.ko==0)&(R.wk>0)][['job','wk','wkd']].to_string(index=False))
