# Uso: python3 ubs_r44_parse.py <cartella_estratta_con_slash> [data]
import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-10'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R44.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[];deals={}
for _,r in J.iterrows():
    h=glob.glob(B+'UBSR44_%s_*/*/report/*.htm'%r.job)[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0])
    day=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]; ent=[]; clo=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); pl=num(c)+num(sw)+num(p); day[ts[:10]]+=pl
        if io=='in': lots.append(float(vol)); ins.append(dt); ent.append((dt,ty))
        else: outs.append(dt); outv.append(float(vol)); clo.append((dt,pl))
    deals[r.job]=(ent,clo)
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)])
    cum=0.0; wk=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wk.append(a_.strftime('%Y-%m-%d %a %H:%M')+'>'+b_.strftime('%m-%d %a %H:%M')); break
    rows.append(dict(job=r.job,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_usd=dd_usd,dd80=dd_usd/80000*100,qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),lot_med=statistics.median(lots),
      worst_day=min(day.values())/80000*100,wk_n=len(wk),wk=' | '.join(wk)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R44_%s.csv'%DATA,sep=';',index=False)
pd.set_option('display.width',250)
print(R.drop(columns='wk').round(2).to_string(index=False))
for _,x in R.iterrows():
    if x.wk_n: print(x.job,x.wk_n,x.wk)
# cancello 0
a,b=D.datetime(2024,10,1),D.datetime(2026,7,31,23,59,59)
def win(job):
    e=[x for x in deals[job][0] if a<=x[0]<=b]; c=[x for x in deals[job][1] if a<=x[0]<=b]
    w=sum(p for _,p in c if p>0); l=-sum(p for _,p in c if p<0); return e,len(c),(w/l if l else 0),sum(p for _,p in c)
eT,nT,pT,sT=win('CTRLT'); eF,nF,pF,sF=win('CTRLF')
def comuni(x,y,m=5):
    k=0
    for t0,d0 in x:
        if any(d0==d1 and abs((t0-t1).total_seconds())<=m*60 for t1,d1 in y): k+=1
    return k
cTF=comuni(eT,eF); cFT=comuni(eF,eT)
print('GATE0 finestra 01/10/2024-31/07/2026: CTRLT n=%d PF=%.2f net=%.0f | CTRLF n=%d PF=%.2f net=%.0f'%(nT,pT,sT,nF,pF,sF))
print('ingressi: T=%d F=%d; comuni T->F %d (%.0f%%), F->T %d (%.0f%%)'%(len(eT),len(eF),cTF,100*cTF/max(1,len(eT)),cFT,100*cFT/max(1,len(eF))))
print('rapporto n %.2f, delta PF %.2f'%(nF/nT,pF-pT))
