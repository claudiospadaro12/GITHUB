# Stress test del laterale sull'oro: PF per regime (ER20 terzili), serie perdenti, ultimo mese. Criteri: report/ORO_LATERALE_HEDGE_CRITERI_2026-12-23.md
import sys; sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
from oro_lat_common import *
m1=load_m1(); er=er20(m1); q1,q2=er.dropna().quantile([1/3,2/3])
T=load_legs()
T=T[T.entry>='2020-01-01'].drop_duplicates(['leg','entry','exit','dir']).copy()
# per le gambe nostre (swap BCM di oggi su prezzi vecchi) si toglie lo swap: netto prima dello swap
mask=T.tipo=='NOSTRO'; T.loc[mask,'net']=T.loc[mask,'net']-T.loc[mask,'swap']
T['fd']=[to_ftmo(t).date() for t in T.entry]; T['er']=er.reindex(pd.to_datetime(T.fd),method='ffill').values
T['reg']=np.where(T.er<=q1,'LAT',np.where(T.er>=q2,'DIR','MID'))
T.to_pickle(W+'T.pkl'); er.to_pickle(W+'er.pkl')
print('terzili',round(q1,3),round(q2,3),'trade',len(T),'senza ER',T.er.isna().sum())
rows=[]
for leg,g in T.groupby('leg'):
    for rg in ('LAT','MID','DIR','ALL'):
        x=g if rg=='ALL' else g[g.reg==rg]; v=x.sort_values('exit').net.values
        if len(v)==0: continue
        rows.append(dict(leg=leg,reg=rg,n=len(v),pf=round(pf(v),2),net=round(v.sum()),win=round((v>0).mean()*100),dd=round(maxdd(v)),mcl=maxcl(v),avgw=round(v[v>0].mean()) if (v>0).any() else 0,avgl=round(v[v<0].mean()) if (v<0).any() else 0))
R=pd.DataFrame(rows); R.to_csv('/home/user/GITHUB/report/ORO_LATERALE_PF_PER_REGIME_2026-12-23.csv',index=False)
P=R.pivot(index='leg',columns='reg',values=['n','pf','mcl']); 
out=pd.DataFrame({'nLAT':P['n']['LAT'],'pfLAT':P['pf']['LAT'],'nDIR':P['n']['DIR'],'pfDIR':P['pf']['DIR'],'nMID':P['n']['MID'],'pfMID':P['pf']['MID'],'pfALL':P['pf']['ALL'],'mclLAT':P['mcl']['LAT'],'mclDIR':P['mcl']['DIR']})
print(out.to_string())
UB=out.loc[[l[0] for l in LEGS_UBS]]
print('P1 PF_lat<PF_dir:',(out.pfLAT<out.pfDIR).sum(),'/',len(out),'| UBS gambe REGGE>=1,10 (n>=30):',((UB.pfLAT>=1.10)&(UB.nLAT>=30)).sum(),'SOFFRE<1:',((UB.pfLAT<1)&(UB.nLAT>=30)).sum(),'/',len(UB))
print('P4 serie perdite lat>dir:',(out.mclLAT>out.mclDIR).sum(),'/',len(out))
# gruppo 12 UBS insieme (trade pooled per regime)
for rg in ('LAT','DIR'):
    x=T[(T.tipo=='UBS')&(T.reg==rg)].net.values; print('pool UBS',rg,len(x),round(pf(x),2),round(x.sum()))
# anni
T['y']=T.exit.dt.year
print(T[T.tipo=='UBS'].pivot_table(index='y',columns='reg',values='net',aggfunc=lambda v: round(pf(v),2)).to_string())
