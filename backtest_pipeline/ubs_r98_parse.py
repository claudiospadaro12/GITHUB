# Parser R98: python3 -I backtest_pipeline/ubs_r98_parse.py <cartella_estratta_con_x/report> (vedi sotto) ; da /home/user/GITHUB
# R98 = 12 set oro MEDIO a tick, 16/11-19/12/2026, deposito 80.000. Output: per set e pool, meta' del periodo, finestre mobili 33 giorni 2020-26, confronto con ingressi reali (ABTG_DEALS).
import sys,glob,re,collections,datetime as dt
sys.path.insert(0,'backtest_runner/simulatore')
import numpy as np,pandas as pd
import oro_lat_common as C
B=sys.argv[1]; DEAL=sys.argv[2] if len(sys.argv)>2 else None
NAMES=['GoldenCla','GoldenMax','GoldenTommy','GoldenLory','GoldenNiky','GoldenEmily','ArtuGolden','ZoeGoldie','StefyGold','GoldHarbor','MaxGold','ClauOro']
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
rows=[];tr=[]
for n in NAMES:
    h=glob.glob(B+'UBSR98_%s_M4_80000_2026/x/report/*.htm'%n)[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    d=C.trades_from_htm(h); d['leg']=n; tr.append(d)
    ddraw=g('Equità Drawdown Massima'); ddp=num(ddraw.split('(')[1].rstrip(')'))
    rows.append(dict(set=n,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),dd_pct=ddp,
      qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),win=float(re.search(r'\(([\d.]+)%',g('Operazioni Redditizie (% del totale)')).group(1)) if re.search(r'Operazioni Redditizie',s) else np.nan))
R=pd.DataFrame(rows); T=pd.concat(tr,ignore_index=True)
pd.set_option('display.width',250)
print(R.round(2).to_string(index=False))
split=pd.Timestamp('2026-12-01')
def sub(df,lab):
    out=[]
    for n,g_ in df.groupby('leg'):
        v=g_.net.values; out.append((n,len(v),v.sum(),C.pf(v),C.maxcl(v)))
    S=pd.DataFrame(out,columns=['set','op','net','pf','maxcl']); print('\n',lab); print(S.round(2).to_string(index=False)); 
    v=df.sort_values('exit').net.values; print('  POOL op %d net %.0f PF %.2f'%(len(v),v.sum(),C.pf(v)),' set PF<1: %d / %d'%((S.pf<1).sum(),len(S))); return S
S1=sub(T[T.exit<split],'16-30/11'); S2=sub(T[T.exit>=split],'01-18/12'); SA=sub(T,'INTERO')
print('\nR PF<1 (intero):',(R.pf<1).sum(),' set con serie >=6 perdite:',[ (r['set'],r.maxcl) for _,r in SA.iterrows() if r.maxcl>=6])
# finestre mobili 33 giorni 2020-26 dai trade R25/R37 (1 minuto)
L=C.load_legs(); L=L[L.tipo=='UBS']; L=L[L.leg.isin(NAMES)]
L['d']=pd.to_datetime(L.exit.dt.date); dd=L.groupby('d').net.sum()
idx=pd.date_range('2020-01-01','2026-11-01'); dd=dd.reindex(idx,fill_value=0.0)
roll=dd.rolling(33).sum().dropna(); pools=roll.values
net98=T.net.sum()
p=[np.percentile(pools,q) for q in (10,50,90)]
print('\nFINESTRE 33 gg 2020-26 (pool 12 gambe, 1 minuto, lotti MEDIO): p10 %.0f p50 %.0f p90 %.0f ; R98 net %.0f -> percentile %.1f'%(p[0],p[1],p[2],net98,100*(pools<=net98).mean()))
# per set
for n in NAMES:
    r=L[L.leg==n].copy(); r['d']=pd.to_datetime(r.exit.dt.date); s_=r.groupby('d').net.sum().reindex(idx,fill_value=0).rolling(33).sum().dropna().values
    nn=T[T.leg==n].net.sum(); print('  %-12s R98 %+8.0f  pct %5.1f   p10 %+7.0f p50 %+7.0f'%(n,nn,100*(s_<=nn).mean(),np.percentile(s_,10),np.percentile(s_,50)))
R.to_csv('report/UBS_NOTTE/RISULTATI_R98_2026-12-23.csv',sep=';',index=False)
T.to_pickle('/tmp/claude-0/s/543974571352/scratchpad/an/T98.pkl')
