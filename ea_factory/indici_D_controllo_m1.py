import sys, glob; sys.path.insert(0,'/home/user/GITHUB/ea_factory')
import numpy as np, pandas as pd, fastsim as F
import warnings; warnings.filterwarnings('ignore')
parts=[]
for f in sorted(glob.glob('/tmp/claude-0/us30/ABTG_M1_US30.cash_20[2][0-6].csv')):
    x=pd.read_csv(f,sep=';',usecols=['time','open','high','low','close']); x['t']=pd.to_datetime(x.time,format='%Y.%m.%d %H:%M'); parts.append(x.set_index('t'))
m=pd.concat(parts).sort_index(); m=m[~m.index.duplicated()]
m=m[(m.index.hour*60+m.index.minute>=16*60+30)&(m.index.hour*60+m.index.minute<23*60)]   # sessione cash: 16:30-23:00 server (09:30-16:00 NY)
m['d']=m.index.normalize()
g=m.groupby('d'); day=g.agg(O=('open','first'),H=('high','max'),L=('low','min'),C=('close','last'),n=('close','size'))
day=day[day.n>300]; print('giorni',len(day),day.index[0].date(),day.index[-1].date())
pc=day.C.shift(1); tr=pd.concat([day.H-day.L,(day.H-pc).abs(),(day.L-pc).abs()],axis=1).max(axis=1); day['ATR']=tr.rolling(14).mean()
day['rg']=day.H-day.L; day['nr7']=day.rg<=day.rg.rolling(7).min()
mm={d:gp for d,gp in m.groupby('d')}; ds=list(day.index)
def costR(ent,dist,side,nights=0): return (0.0002*ent)/dist
res_d1=[]; res_m1=[]
for i in range(15,len(ds)-1):
    t=ds[i]; k=ds[i+1]
    if not day.nr7.iloc[i] or np.isnan(day.ATR.iloc[i]): continue
    if (k-t).days>4: continue
    atr=day.ATR.iloc[i]; buy=day.H.iloc[i]+0.05*atr; sell=day.L.iloc[i]-0.05*atr; dist=1.0*atr
    b=day.iloc[i+1]
    # --- modello D1 (come indici_famiglie)
    bh=b.H>=buy; sh=b.L<=sell
    if b.O>=buy: ent,sd=b.O,1
    elif b.O<=sell: ent,sd=b.O,-1
    elif bh and sh: ent,sd=(buy,1) if abs(b.O-buy)<=abs(b.O-sell) else (sell,-1)
    elif bh: ent,sd=buy,1
    elif sh: ent,sd=sell,-1
    else: ent=None
    if ent is not None:
        stp=ent-sd*dist; ex=b.C
        if (sd>0 and b.L<=stp) or (sd<0 and b.H>=stp): ex=stp
        res_d1.append((k,sd,sd*(ex-ent)/dist-costR(ent,dist,sd)))
    # --- modello esatto a minuti
    g1=mm[k]; sd=0; ent=None
    for row in g1.itertuples():
        if sd==0:
            if row.open>=buy: sd,ent=1,row.open
            elif row.open<=sell: sd,ent=-1,row.open
            elif row.high>=buy and row.low<=sell: sd,ent=(1,buy) if abs(row.open-buy)<=abs(row.open-sell) else (-1,sell)
            elif row.high>=buy: sd,ent=1,buy
            elif row.low<=sell: sd,ent=-1,sell
            if sd!=0:
                stp=ent-sd*dist
                # dopo il riempimento nella stessa barra: pessimista come nel D1 (stop se la barra tocca lo stop)
                if (sd>0 and row.low<=stp) or (sd<0 and row.high>=stp): res_m1.append((k,sd,sd*(stp-ent)/dist-costR(ent,dist,sd))); sd=99; break
            continue
        if (sd>0 and row.low<=stp) or (sd<0 and row.high>=stp): res_m1.append((k,sd,sd*(stp-ent)/dist-costR(ent,dist,sd))); sd=99; break
    if sd in (1,-1): res_m1.append((k,sd,sd*(g1.close.iloc[-1]-ent)/dist-costR(ent,dist,sd)))
for nm,r in (('D1',res_d1),('M1',res_m1)):
    a=np.array([x[2] for x in r]); print(nm,len(a),'PF',round(F.pf(a),2),'R medio',round(a.mean(),3),'long',round(F.pf(np.array([x[2] for x in r if x[1]>0])),2),'short',round(F.pf(np.array([x[2] for x in r if x[1]<0])),2))
# slippage
for s in (0.02,0.05,0.10):
    a=np.array([x[2] for x in res_m1])-s; print('M1 slippage',s,'ATR: PF',round(F.pf(a),2))

y=pd.read_csv('/tmp/claude-0/d1/D1_Dow30.csv',sep=';',parse_dates=['date']).set_index('date')
j=day.join(y,how='inner',rsuffix='_y'); j=j[j.index.year>=2020]
print('giorni comuni',len(j))
print('range FTMO cash / Yahoo (mediana):',round(float(((j.H-j.L)/(j.high-j.low)).median()),3),' media H diff/ATR:',round(float(((j.high-j.H)/j.ATR).mean()),3),' media L diff/ATR:',round(float(((j.L-j.low)/j.ATR).mean()),3))
print('corr close',round(float(np.corrcoef(j.C,j.close)[0,1]),5),' |dC|/ATR medio',round(float(((j.C-j.close).abs()/j.ATR).mean()),3),' |dO|/ATR',round(float(((j.O-j.open).abs()/j.ATR).mean()),3))
