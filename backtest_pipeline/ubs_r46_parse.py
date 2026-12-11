# Uso: python3 ubs_r45_parse.py <cartella_estratta_con_slash> [data]   (cancelli e previsioni: report/UBS_R45_CRITERI_2026-12-10.md)
# Prova su dati R38: R45_PREFIX=UBSR38 R46_TEST=1 (mappa PX->PH, BX->GB, solo per collaudo)
import glob,re,sys,os,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-11'
PFX=os.environ.get('R46_PREFIX','UBSR46'); TEST=os.environ.get('R46_TEST')=='1'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R46.csv',sep=';'); DEP=80000.0
R45=pd.read_csv('report/UBS_NOTTE/RISULTATI_R45_2026-12-10.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def meta(job):
    if job.startswith('BXV3T'): return 'MaxBotOro','MEDIO_v3','T'
    m=re.match(r'^BXV3_(\d{4})$',job)
    if m: return 'MaxBotOro','MEDIO_v3',m[1]
    if job=='PXML': return 'TommyPhantom','MEDIO_v2','ML'
    if job=='BXML': return 'MaxBotOro','MEDIO_v2','ML'
def j38(job): return None
rows=[]
for _,r in J.iterrows():
    jn=j38(r.job) if TEST and j38(r.job) else r.job
    hs=glob.glob(B+PFX+'_%s_M*/*/report/*.htm'%jn); f,p,w=meta(r.job)
    if not hs: rows.append(dict(job=r.job,fam=f,prof=p,win=w,ko=1)); continue
    t=open(hs[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    day=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,pp=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); day[ts[:10]]+=num(c)+num(sw)+num(pp)
        if io=='in': lots.append(float(vol)); ins.append(dt)
        else: outs.append(dt); outv.append(float(vol))
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)]); cum=0.0; wk=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wk.append(a_.strftime('%Y-%m-%d %a %H:%M')+'>'+b_.strftime('%m-%d %a %H:%M')); break
    dd_usd=num(g('Equità Drawdown Massima').split('(')[0]); n=len(lots); q=max(1,n//5)
    rows.append(dict(job=r.job,fam=f,prof=p,win=w,ko=0,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_usd=dd_usd,dd80=dd_usd/DEP*100,lot_first=statistics.median(lots[:q]) if lots else 0,lot_last=statistics.median(lots[-q:]) if lots else 0,
      worst_day=min(day.values())/DEP*100 if day else 0,wk_n=len(wk)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R46_%s.csv'%DATA,sep=';',index=False)
pd.set_option('display.width',250); print('KO:',int(R.ko.sum()),'su',len(R)); print(R[R.ko==0].round(2).to_string(index=False))

# cancelli R46
print('\n=== CANCELLI R46 ===')
V3=R[(R.fam=='MaxBotOro')&(R.prof=='MEDIO_v3')&(R.ko==0)]
v2=R45[(R45.fam=='MaxBotOro')&(R45.prof=='MEDIO')].set_index('win'); 
PF2={'2013':2.59,'2018':1.15,'2020':2.14,'2025':2.05}
ok1=ok3=True; dd3={}
for y in ('2013','2018','2020','2025'):
    x=V3[V3.win==y]
    if not len(x): print(y,'KO'); ok1=ok3=False; continue
    x=x.iloc[0]; dd3[y]=x.dd80; r=x.dd_usd/float(v2.loc[y].dd_usd) if y in v2.index else float('nan')
    ok1&=(0.70<=r<=1.17); ok3&=abs(x.pf-PF2[y])<=0.15
    print('v3',y,'op',x.op,'PF %.2f (v2 %.2f)'%(x.pf,PF2[y]),'DD$ %.0f DD80 %.2f%%'%(x.dd_usd,x.dd80),'rapporto DD v3/v2 %.2f'%r,'wk',x.wk_n)
w=max(dd3.values()) if dd3 else float('nan'); print('G1 linearita locale:',ok1,'| G2 DD peggior anno %.2f%% = %.2fx 6%%:'%(w,w/6),0.8<=w/6<=1.3,'| G3 PF entro +-0,15:',ok3)
def g(job): 
    x=R[(R.job==job)&(R.ko==0)]; return x.iloc[0] if len(x) else None
for t,l,nome in (('BXV3T','BXML','MaxBotOro v3 tick / v2 1 min'),('PXML',None,None),('BXML',None,None)): pass
bt=g('BXV3T'); bm=g('BXML'); pm=g('PXML')
pxt=R45[(R45.fam=='TommyPhantom')&(R45.win=='T')]; bxt=R45[(R45.fam=='MaxBotOro')&(R45.win=='T')]
if pm is not None and len(pxt): print('Phantom MEDIO v2: 1 min 2025-01..2026-11 PF %.2f (%d op) | tick R45 PF %.2f (%d op) | rapporto %.2f'%(pm.pf,pm.op,pxt.iloc[0].pf,pxt.iloc[0].op,pxt.iloc[0].pf/pm.pf))
if bm is not None and len(bxt): print('MaxBotOro MEDIO v2: 1 min PF %.2f (%d op) | tick R45 PF %.2f (%d op) | rapporto %.2f'%(bm.pf,bm.op,bxt.iloc[0].pf,bxt.iloc[0].op,bxt.iloc[0].pf/bm.pf))
if bt is not None and bm is not None: print('MaxBotOro v3: tick PF %.2f (%d op, DD80 %.2f%%, net %.0f) | v2 1 min PF %.2f | rapporto %.2f | P6 tick>=1,15 e >=15 op: %s'%(bt.pf,bt.op,bt.dd80,bt.net,bm.pf,bt.pf/bm.pf,bt.pf>=1.15 and bt.op>=15))
print('G5 weekend residui:',{r.job:(r.wk_n) for _,r in R[R.ko==0].iterrows()})
