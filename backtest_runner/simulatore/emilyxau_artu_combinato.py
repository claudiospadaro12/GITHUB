import pandas as pd,numpy as np
em=pd.read_csv('emily_trades.csv',parse_dates=['e','x']); em['prof']=em.job.str.extract(r'S2(HH|P|M|A)')[0]; em['win']=em.job.str[-1]
ar=pd.read_csv('artu_trades.csv',parse_dates=['d'])
SC={'A':(0,0),'B':(1.95,0.32),'C':(4.286,0.745)}; DEP=80000.0
W={'A':('2013-01-01','2015-12-31','2013-15'),'B':('2020-01-01','2026-11-01','2020-26'),'T':('2025-01-01','2026-11-13','tick 2025-26')}
res=[]
for pf,pn in (('P','PROP'),('M','MEDIO'),('A','ALTO')):
  for w,(a,b,wn) in W.items():
    for sc,(se,sx) in SC.items():
      g=em[(em.prof==pf)&(em.win==w)]
      if g.empty: continue
      cost=np.maximum(se-g.tsl,0)*g.lot*93+np.where(g.sl,sx*g.lot*93,0)
      es=pd.Series((g.net-cost).values/DEP*100,index=g.x.dt.normalize().values).groupby(level=0).sum()
      d=ar[(ar.d>=a)&(ar.d<=b)]
      R=d.R-(se+np.where(d.kind=='sl',sx,0))/d.sl
      for rr in (0.9,1.0):
        as_=pd.Series((R*rr).values,index=d.d.values).groupby(level=0).sum()
        t=pd.concat([es.rename('e'),as_.rename('a')],axis=1).fillna(0); t['s']=t.e+t.a
        mon=t.s.groupby(t.index.to_period('M')).sum()
        mon=mon.reindex(pd.period_range(mon.index.min(),mon.index.max(),freq='M'),fill_value=0)
        cum=t.s.cumsum(); dd=(np.maximum.accumulate(np.r_[0,cum.values])[1:]-cum.values).max()
        res.append((pn,wn,sc,rr,round(mon.min(),2),str(mon.idxmin()),round(t.s.min(),2),round(dd,2),round(t.s.sum(),1)))
o=pd.DataFrame(res,columns=['Emily','finestra','scen','Artu%','peggior_mese%','mese','peggior_giorno%','DD_chiuso%','netto%'])
pd.set_option('display.width',200); print(o[o['Artu%']==1.0].to_string()); o.to_csv('comb_stats.csv',index=False)
