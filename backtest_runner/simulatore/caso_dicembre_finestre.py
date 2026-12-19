import sys, glob, pandas as pd, numpy as np, json, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); sys.path.insert(0,'/home/user/GITHUB/ea_factory')
import gold_ichimoku_tk as G, fastsim as F
parts=[]
for f in sorted(glob.glob('oro/x/XAU_M1_*.csv')):
    y=f.split('_')[-1][:4]
    if y=='2026': continue
    d=pd.read_csv(f,sep=';',usecols=range(5),encoding='utf-8-sig'); d['t']=pd.to_datetime(d.iloc[:,0],format='%Y.%m.%d %H:%M'); parts.append(d.set_index('t')[['open','high','low','close']].resample('1h').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna())
m=pd.read_pickle('oro_2026_m1.pkl'); parts.append(m.resample('1h').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna())
h1=pd.concat(parts); h1=h1[~h1.index.duplicated()].sort_index(); print(h1.index[0],h1.index[-1],len(h1))
# Goldichi
S=G.segnali(h1); t=G.simula(h1,S,cost=0.0,swap_long=0.0); t['d']=pd.to_datetime(t.ts_open).dt.normalize(); t['R']=t.R_gross
# Zoe
spec=json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_GoldenZoeF.json')); mk=dict(tipo='h1csv',cost_abs=0.0,cost_pct=0.0,swap_long=0.0,swap_short=0.0)
z=F.simula(spec,h1,mk); z['d']=pd.to_datetime(z.t_in).dt.normalize(); z['R']=z.Rlordo
def win(tr,start,end,W=15):
    days=pd.date_range(start,end,freq='D'); out=[]
    for a in days:
        b=a+pd.Timedelta(days=W); x=tr[(tr.d>=a)&(tr.d<b)]
        out.append((a,len(x),x.R.sum(),(x.R<0).sum()))
    return pd.DataFrame(out,columns=['a','n','sumR','nloss'])
for nome,tr,obs in (('Goldichi',t,(5,-2.73,4)),('Zoe',z,(2,-1.19,2))):
    w=win(tr,'2004-07-01','2026-11-01'); n0,s0,l0=obs
    # finestre con almeno n0 operazioni
    ww=w[w.n>=n0]
    print(nome,'trade totali',len(tr),'win% ',round((tr.R>0).mean()*100,1),'R medio',round(tr.R.mean(),3),'PF',round(tr.R[tr.R>0].sum()/-tr.R[tr.R<0].sum(),2))
    print('  finestre 15gg con >=%d op: %d; sumR mediana %.2f; p10 %.2f; quota con sumR <= %.2f: %.1f%%; quota con tutte/quasi tutte perdenti (nloss>=%d): %.1f%%'%(n0,len(ww),ww.sumR.median(),ww.sumR.quantile(.1),s0,(ww.sumR<=s0).mean()*100,l0,(ww.nloss>=l0).mean()*100))
    allw=w
    print('  su TUTTE le finestre (anche 0 op): sumR<=%.2f: %.1f%%; finestre negative: %.1f%%, vuote: %.1f%%'%(s0,(allw.sumR<=s0).mean()*100,(allw.sumR<0).mean()*100,(allw.n==0).mean()*100))
# anni 2025-26 stessa finestra Nov-Dic degli altri anni
for y in range(2005,2026):
    x=t[(t.d>=f'{y}-12-04')&(t.d<f'{y}-12-19')]
    pass
