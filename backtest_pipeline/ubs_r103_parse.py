# Parser R103 (da r95, NON collaudato su report R103): python3 -I backtest_pipeline/ubs_r103_parse.py <cartella_estratta/> (slash finale), da /home/user/GITHUB
import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R103.csv',sep=';',keep_default_na=False)
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]
for _,r in J.iterrows():
    h=glob.glob(B+'UBSR103_%s_*/*/report/*.htm'%r.job)[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0]); dd_pct=num(ddraw.split('(')[1].rstrip(')'))
    day=collections.defaultdict(float); lots=[]; ins=[]; outs=[]; outv=[]; yr=collections.defaultdict(float); nout=0; sh=0; insl=collections.defaultdict(list)
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); v=num(c)+num(sw)+num(p); day[ts[:10]]+=v
        if io=='in': lots.append(float(vol)); ins.append(dt); insl[ty].append(dt)
        else:
            outs.append(dt); outv.append(float(vol)); yr[ts[:4]]+=v; nout+=1
            opp='buy' if ty=='sell' else 'sell'
            if insl[opp]:
                a=insl[opp].pop(0); sh+=((dt-a).total_seconds()<120)
    ev=sorted([(i,vo) for i,vo in zip(ins,lots)]+[(o,-vv) for o,vv in zip(outs,outv)])
    cum=0.0; wkd=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]; a_,b_=ev[k][0],ev[k+1][0]
        if cum>1e-9 and (b_.date()-a_.date()).days>=1:
            d=a_.date()
            while d<b_.date():
                d+=D.timedelta(days=1)
                if d.weekday()==5: wkd.append(a_.strftime('%Y-%m-%d %a %H:%M')+'>'+b_.strftime('%m-%d %a %H:%M')+' vol %.1f'%cum); break
    rows.append(dict(job=r.job,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd_usd=dd_usd,dd80=dd_usd/80000*100,qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),lot_min=min(lots),lot_med=statistics.median(lots),lot_max=max(lots),
      worst_day_pct=min(day.values())/80000*100,lt2=round(100*sh/max(nout,1),1),wk_n=len(wkd),ypos=sum(v>0 for v in yr.values()),ny=len(yr),wk_list=' | '.join(wkd)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R103_2026-12-24.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R.drop(columns='wk_list').round(2).to_string(index=False))
for _,x in R.iterrows():
    if x.wk_n: print(x.job,x.wk_list)

# ---- cancelli di report/UBS_R103_CRITERI_2026-12-24.md
R=R.set_index('job'); SL={'PROP':1.6,'MEDIO':3.2,'ALTO':5.3}; OB={'PROP':3,'MEDIO':6,'ALTO':10}
CT={'W':(261,1.88),'T':(234,1.58)}
print('\n== lotto reale mediano / StartLots')
for j,x in R.iterrows():
    p=[k for k in SL if j.startswith(k)][0]; print(j,'lot_med %.2f lot_min %.2f lot_max %.2f -> %.2fx'%(x.lot_med,x.lot_min,x.lot_max,x.lot_med/SL[p]))
print('\n== G1 DD su 80000 vs obiettivo (0,8-1,2x) e ordine')
for w in 'WT':
    d={p:R.loc[p+'F'+w,'dd80'] for p in SL}
    print(w,{p:'%.2f%% (%.2fx)'%(d[p],d[p]/OB[p]) for p in SL},'ok' if all(0.8<=d[p]/OB[p]<=1.2 for p in SL) and d['PROP']<d['MEDIO']<d['ALTO'] else 'NO')
for p in SL: print('X',p,'%.2f%% (%.2fx) riferimento'%(R.loc[p+'FX','dd80'],R.loc[p+'FX','dd80']/OB[p]))
print('\n== G2 linearita netto')
for w in 'WT':
    a,b,c=(R.loc[p+'F'+w,'net'] for p in ('PROP','MEDIO','ALTO')); print(w,'MEDIO/PROP %.2f (2,0+-15%%) ALTO/MEDIO %.2f (1,66+-15%%)'%(b/a,c/b))
print('\n== G3 hard SL neutro (MEDIO_H vs controllo)')
for w in 'WT':
    x=R.loc['MEDIOH'+w]; o,pf=CT[w]; print(w,'op %d (rif %d, %.1f%%) PF %.2f (rif %.2f, %+.2f)'%(x.op,o,100*(x.op/o-1),x.pf,pf,x.pf-pf))
print('\n== G4 venerdi MEDIO_F vs MEDIO_H e weekend nei set F')
for w in 'WT':
    f=R.loc['MEDIOF'+w]; h=R.loc['MEDIOH'+w]; print(w,'ops %.0f%% PF %.2fx netto %.0f%% | weekend F: PROP %d MEDIO %d ALTO %d, H %d'%(100*f.op/h.op,f.pf/h.pf,100*f.net/h.net,R.loc['PROPF'+w,'wk_n'],f.wk_n,R.loc['ALTOF'+w,'wk_n'],h.wk_n))
print('\n== G5 peggior giorno %')
for w in 'WT': print(w,{p:round(R.loc[p+'F'+w,'worst_day_pct'],2) for p in SL},'(PROP<=1,5 MEDIO<=3,0 ALTO<=4,0)')
print('\n== G6 tick')
for p in SL:
    t=R.loc[p+'FT']; w=R.loc[p+'FW']; print(p,'op %d PF %.2f (>=1,15; >=50 op) T/W %.2f (>=0,75)'%(t.op,t.pf,t.pf/w.pf))
print('\n== G7 F21 vs F (W)')
a=R.loc['MEDIOF21W']; b=R.loc['MEDIOFW']; print('ops %.0f%% PF %.2fx netto %.0f%% weekend %d'%(100*a.op/b.op,a.pf/b.pf,100*a.net/b.net,a.wk_n))
