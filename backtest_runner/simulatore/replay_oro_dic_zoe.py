import sys, pandas as pd, numpy as np, openpyxl, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, json
def load(p):
    d=pd.read_csv(p,sep=';',usecols=range(5),encoding='utf-8-sig'); d['t']=pd.to_datetime(d.iloc[:,0],format='%Y.%m.%d %H:%M'); d=d.set_index('t')[['open','high','low','close']]; return d
a=load('oro/x/XAU_M1_2026.csv'); b=load('oroDic2/ABTG_M1_XAUUSD_2026.csv')
m1=pd.concat([a[a.index<b.index[0]],b]); m1=m1[~m1.index.duplicated()].sort_index()
m1.to_pickle('oro_2026_m1.pkl')
agg={'open':'first','high':'max','low':'min','close':'last'}
h1=m1.resample('1h').agg(agg).dropna()
print('M1',len(m1),m1.index[0],m1.index[-1])
# reale
wb=openpyxl.load_workbook('/root/.claude/uploads/c2d73886-9ef2-5105-8937-d770bc36d6df/5e118e94-ReportHistory-510359516.xlsx',data_only=True); rows=list(wb.active.iter_rows(values_only=True))
real=[]
for r in rows[7:40]:
    if r[2]=='XAUUSD': real.append(dict(t_in=pd.to_datetime(r[0],format='%Y.%m.%d %H:%M:%S'),side=r[3],vol=float(r[4]),p_in=r[5],sl=r[6],tp=r[7],t_out=pd.to_datetime(r[8],format='%Y.%m.%d %H:%M:%S'),p_out=r[9],pl=r[12]))
real=pd.DataFrame(real); real.to_pickle('real_xau.pkl'); print(real[['t_in','side','vol','p_in','t_out','p_out','pl']].to_string())
# Zoe
spec=json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_GoldenZoeF.json'))
mk=dict(tipo='h1csv',cost_abs=0.0,cost_pct=0.0,swap_long=0.0,swap_short=0.0)
z=F.simula(spec,h1,mk)
z=z[z.t_in>='2026-11-15']
print('\nZOE replay (H4 0/4/8..)'); print(z[['t_in','t_out','Rlordo','ent','dist']].to_string())
# M1 for exact trailing? alt with H4 anchored 1,5,9? 
