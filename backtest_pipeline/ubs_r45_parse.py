# Uso: python3 ubs_r45_parse.py <cartella_estratta_con_slash> [data]   (cancelli e previsioni: report/UBS_R45_CRITERI_2026-12-10.md)
# Prova su dati R38: R45_PREFIX=UBSR38 R45_TEST=1 (mappa PX->PH, BX->GB, solo per collaudo)
import glob,re,sys,os,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-10'
PFX=os.environ.get('R45_PREFIX','UBSR45'); TEST=os.environ.get('R45_TEST')=='1'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R45.csv',sep=';'); DEP=80000.0
R38=pd.read_csv('report/UBS_NOTTE/RISULTATI_R38_2026-12-10.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def meta(job):
    m=re.match(r'^(PX|BX)([PMA])(\d{4}|T)$',job); 
    if m: return ('TommyPhantom' if m[1]=='PX' else 'MaxBotOro'),{'P':'PROP','M':'MEDIO','A':'ALTO'}[m[2]],m[3]
    m=re.match(r'^(PX|BX)MT$',job); return ('TommyPhantom' if m[1]=='PX' else 'MaxBotOro'),'MEDIO','T'
def j38(job):
    m=re.match(r'^(PX|BX)([PMA])(\d{4})$',job); return ('PH' if m[1]=='PX' else 'GB')+m[2]+m[3] if m else None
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
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R45_%s.csv'%DATA,sep=';',index=False)
pd.set_option('display.width',250); print('KO:',int(R.ko.sum()),'su',len(R)); print(R[R.ko==0].round(2).to_string(index=False))
# cancelli
OBJ={'PROP':3.0,'MEDIO':6.0,'ALTO':10.0}; FAT={'TommyPhantom':{'PROP':3.0,'MEDIO':16/9,'ALTO':23/15},'MaxBotOro':{'PROP':0.8/0.3,'MEDIO':1.5/0.6,'ALTO':2.5/1.0}}
b38=R38.set_index('job')
print('\n=== CANCELLI ===')
for f in ('TommyPhantom','MaxBotOro'):
    ok1=ok2=True; ratios={}; dds={}
    for p in ('PROP','MEDIO','ALTO'):
        for y in ('2013','2018','2020','2025'):
            x=R[(R.fam==f)&(R.prof==p)&(R.win==y)&(R.ko==0)]
            if not len(x): ok1=False; continue
            x=x.iloc[0]; dds[(p,y)]=x.dd80; v1=b38.loc[('PH' if f=='TommyPhantom' else 'GB')+p[0]+y]
            ratios[(p,y)]=(x.dd80/(v1.dd80),FAT[f][p])
        worst=max([dds[(p,y)] for y in ('2013','2018','2020','2025') if (p,y) in dds] or [0]); rr=worst/OBJ[p]
        print(f,p,'DD per anno',{y:round(dds.get((p,y),float('nan')),2) for y in ('2013','2018','2020','2025')},'peggiore/obiettivo %.2f'%rr, 'OK' if 0.8<=rr<=1.3 else 'NO'); ok1&=(0.8<=rr<=1.3)
        lin=[abs(ratios[(p,y)][0]/ratios[(p,y)][1]-1)<=0.25 for y in ('2013','2018','2020','2025') if (p,y) in ratios]; print('   linearita (+-25%% del fattore %.2f):'%FAT[f][p],[round(ratios[(p,y)][0],2) for y in ('2013','2018','2020','2025') if (p,y) in ratios],'OK' if all(lin) else 'NO'); ok2&=all(lin)
    ordine=all(dds.get(('PROP',y),0)<dds.get(('MEDIO',y),0)<dds.get(('ALTO',y),0) for y in ('2013','2018','2020','2025'))
    wkn=int(R[(R.fam==f)&(R.ko==0)].wk_n.sum()); wd=R[(R.fam==f)&(R.prof=='ALTO')&(R.ko==0)].worst_day.min()
    t=R[(R.fam==f)&(R.win=='T')&(R.ko==0)]; m25=R[(R.fam==f)&(R.prof=='MEDIO')&(R.win=='2025')&(R.ko==0)]
    tk=''
    if len(t) and len(m25): tk='tick PF %.2f (%d op) rapporto col 1 minuto 2025 %.2f'%(t.iloc[0].pf,t.iloc[0].op,t.iloc[0].pf/m25.iloc[0].pf)
    print(f,'ordine PROP<MEDIO<ALTO:',ordine,'| weekend residui totali:',wkn,'| peggior giorno ALTO %.2f%%'%wd,'|',tk)
    print('   P1/P2 (DD peggiore entro 0,8-1,3x):',ok1,'| P3 (linearita):',ok2,'| P4 (giorno peggiore ALTO < 4%):',wd>-4)
