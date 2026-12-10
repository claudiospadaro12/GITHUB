# Uso: python3 ubs_r38_parse.py <cartella_estratta_con_slash> [data]
import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-10'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R38.csv',sep=';')
DEP=80000.0
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def fam(job):
    m=re.match(r'^(GR|PH|GB)([PMA])(\d{4})$',job)
    if m: return {'GR':'ReapKiraGold','PH':'TommyPhantom','GB':'MaxBotOro'}[m[1]],{'P':'PROP','M':'MEDIO','A':'ALTO'}[m[2]],m[3]
    m=re.match(r'^(GP|GU)([PMA])([ABT])$',job)
    if m: return {'GP':'GinoLeoPro','GU':'GinoLeoRush'}[m[1]],{'P':'PROP','M':'MEDIO','A':'ALTO'}[m[2]],m[3]
    m=re.match(r'^(DE|DJ)(PR|ME|AL|MH)([ABT])$',job)
    if m: return {'DE':'EuroNiky','DJ':'YenStefy'}[m[1]],{'PR':'PROP','ME':'MEDIO','AL':'ALTO','MH':'MEDIO_H'}[m[2]],m[3]
    return '?','?','?'
rows=[]
for _,r in J.iterrows():
    hs=glob.glob(B+'UBSR38_%s_M*/*/report/*.htm'%r.job)
    f,p,w=fam(r.job)
    if not hs: rows.append(dict(job=r.job,fam=f,prof=p,win=w,ko=1)); continue
    t=open(hs[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    day=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,pp=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); pl=num(c)+num(sw)+num(pp); day[ts[:10]]+=pl
        if io=='in': lots.append(float(vol)); ins.append(dt)
        else: outs.append(dt); outv.append(float(vol))
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)])
    cum=0.0; wk=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wk.append(a_.strftime('%Y-%m-%d %a %H:%M')+'>'+b_.strftime('%m-%d %a %H:%M')); break
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0])
    n=len(lots); q=max(1,n//5)
    qual_m=re.search(r'(\d+)',g('Qualità dello Storico'))
    rows.append(dict(job=r.job,fam=f,prof=p,win=w,ko=0,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),
      net=num(g('Profitto Totale Netto')),dd_usd=dd_usd,dd80=dd_usd/DEP*100,qual=float(qual_m.group(1)) if qual_m else -1,
      lot_med=statistics.median(lots) if lots else 0,lot_min=min(lots) if lots else 0,lot_max=max(lots) if lots else 0,
      lot_first=statistics.median(lots[:q]) if lots else 0,lot_last=statistics.median(lots[-q:]) if lots else 0,
      worst_day=min(day.values())/DEP*100 if day else 0,wk_n=len(wk),wk=' | '.join(wk)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R38_%s.csv'%DATA,sep=';',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print('KO:',int(R.ko.sum()),'su',len(R))
print(R[R.ko==0].drop(columns=['wk','ko']).round(2).to_string(index=False))
for _,x in R.iterrows():
    if x.get('wk_n',0)==x.get('wk_n',0) and x.get('wk_n',0)>0: print(x.job,int(x.wk_n),x.wk[:300])
