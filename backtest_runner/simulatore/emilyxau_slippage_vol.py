import warnings; warnings.filterwarnings('ignore')
import pandas as pd,numpy as np,csv
rows=list(csv.DictReader(open('/home/user/GITHUB/report/SLIPPAGE_ORO_PREZZI_BASSI_PROXY_2026-12-21.csv')))
ref=[float(r['rng_p90']) for r in rows if r['yr']=='2027'][0]; VF={int(r['yr']):float(r['rng_p90'])/ref for r in rows if r['yr']!='2027'}
em=pd.read_csv('emily_trades.csv',parse_dates=['e','x']); em['prof']=em.job.str.extract(r'S2(HH|P|M|A)')[0]; em['win']=em.job.str[-1]
ar=pd.read_csv('artu_trades.csv',parse_dates=['d']); DEP=80000.0
out=[]
for pf,pn in (('P','PROP'),('M','MEDIO'),('A','ALTO')):
  for w,(a,b,wn) in {'A':('2013-01-01','2015-12-31','2013-15'),'B':('2020-01-01','2026-11-01','2020-26')}.items():
    g=em[(em.prof==pf)&(em.win==w)]; f=g.x.dt.year.map(lambda y:VF.get(y,1.0))
    cost=np.maximum(1.95*f-g.tsl,0)*g.lot*93+np.where(g.sl,0.32*f*g.lot*93,0)
    es=pd.Series((g.net-cost).values/DEP*100,index=g.x.dt.normalize().values).groupby(level=0).sum()
    n=g.net-cost; pfv=n[n>0].sum()/-n[n<0].sum()
    d=ar[(ar.d>=a)&(ar.d<=b)]; fa=d.d.dt.year.map(lambda y:VF.get(y,1.0))
    R=d.R-(1.95*fa+np.where(d.kind=='sl',0.32*fa,0))/d.sl
    as_=pd.Series((R*1.0).values,index=d.d.values).groupby(level=0).sum()
    t=pd.concat([es.rename('e'),as_.rename('a')],axis=1).fillna(0); t['s']=t.e+t.a
    def wm(s):
        m=s.groupby(s.index.to_period('M')).sum(); return m.min()
    cum=t.s.cumsum(); dd=(np.maximum.accumulate(np.r_[0,cum.values])[1:]-cum.values).max()
    ce=es.cumsum(); dde=(np.maximum.accumulate(np.r_[0,ce.values])[1:]-ce.values).max()
    out.append((pn,wn,round(pfv,2),round(es.sum(),1),round(wm(es),2),round(dde,2),round(wm(t.s),2),round(dd,2),round(t.s.sum(),1)))
o=pd.DataFrame(out,columns=['Emily','finestra','PF_Emily','netto_E%','peggior_mese_E%','DD_E%','peggior_mese_comb%','DD_comb%','netto_comb%'])
print(o.to_string()); o.to_csv('bv_stats.csv',index=False)
