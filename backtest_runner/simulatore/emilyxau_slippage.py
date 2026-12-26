import pandas as pd,numpy as np
df=pd.read_csv('emily_trades.csv',parse_dates=['e','x'])
SC={'A':(0,0),'B':(1.95,0.32),'C':(4.286,0.745)}; MUL=93.0; DEP=80000.0
prof={'P':'PROP','M':'MEDIO','A':'ALTO','HH':'MEDIO senza venerdi'}
df['prof']=df.job.str.extract(r'S2(HH|P|M|A)')[0]; df['win']=df.job.str[-1].map({'A':'2013-15','B':'2020-26','T':'tick 2025-26'})
out=[];series={}
for (p,w),g in df.groupby(['prof','win']):
    g=g.sort_values('x')
    for sc,(se,sx) in SC.items():
        cost=np.maximum(se-g.tsl,0)*g.lot*MUL+np.where(g.sl,sx*g.lot*MUL,0)
        n=g.net-cost
        s=pd.Series(n.values,index=g.x.values)
        mon=s.groupby(s.index.to_period('M')).sum()
        mon=mon.reindex(pd.period_range(mon.index.min(),mon.index.max(),freq='M'),fill_value=0)
        day=s.groupby(s.index.normalize()).sum()
        cum=n.cumsum(); dd=(np.maximum.accumulate(np.r_[0,cum.values])[1:]-cum.values).max()
        pf=n[n>0].sum()/-n[n<0].sum() if (n<0).any() else np.inf
        out.append((prof[p],w,sc,len(g),round(pf,2),round(n.sum()/DEP*100,1),round(mon.min()/DEP*100,2),str(mon.idxmin()),round(day.min()/DEP*100,2),round(dd/DEP*100,2)))
        series[(p,w,sc)]=mon/DEP*100
o=pd.DataFrame(out,columns=['profilo','finestra','scenario','n','PF','netto_%80k','peggior_mese%','mese','peggior_giorno%','DD_chiuso%'])
pd.set_option('display.width',200); print(o.to_string()); o.to_csv('emily_stats.csv',index=False)
import pickle; pickle.dump(series,open('emily_series.pkl','wb'))
