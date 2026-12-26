import pandas as pd, numpy as np, sys
D='/tmp/claude-0/s/543974571352/scratchpad/'
em=pd.read_csv(D+'emily_trades.csv',parse_dates=['e','x']); em['prof']=em.job.str.extract(r'S2(HH|P|M|A)')[0]; em['win']=em.job.str[-1]
ar=pd.read_csv(D+'artu_trades.csv',parse_dates=['d'])
SC={'A':(0,0),'M':(0.975,0.16),'B':(1.95,0.32),'C':(4.286,0.745)}; DEP=80000.0
WIN={'2020-26':('B','2020-01-01','2026-11-01','2020-01','2025-05'),'2013-15':('A','2013-01-01','2015-12-31','2013-01','2014-06')}
def serie(pf,w,sc,rr):
    wc,a,b,_,_=WIN[w]; se,sx=SC[sc]
    g=em[(em.prof==pf)&(em.win==wc)]
    cost=np.maximum(se-g.tsl,0)*g.lot*93+np.where(g.sl,sx*g.lot*93,0)
    es=pd.Series((g.net-cost).values/DEP*100,index=g.x.dt.normalize().values).groupby(level=0).sum()
    d=ar[(ar.d>=a)&(ar.d<=b)]
    R=d.R-(se+np.where(d.kind=='sl',sx,0))/d.sl
    as_=pd.Series((R*rr).values,index=d.d.values).groupby(level=0).sum()
    t=pd.concat([es.rename('e'),as_.rename('a')],axis=1).fillna(0)
    t['s']=t.e+t.a
    t['act']=(es.reindex(t.index).notna())|(as_.reindex(t.index).notna())
    days=pd.date_range(a,b,freq='D'); t=t.reindex(days,fill_value=0); t['act']=t['act'].fillna(False).astype(bool)
    return t
def run(t,start):
    s=t.loc[start:]; idx=s.index
    out={}; i=0; res='non finita'; t1=t2=None
    for ph,(tg,key) in enumerate(((10.0,'p1'),(5.0,'p2'))):
        cum=0.0; nd=0; done=False
        while i<len(s):
            v=s.s.iloc[i]; cum+=v; nd+=int(s.act.iloc[i]); 
            if v<=-4.7 or cum<=-9.5: return 'fallita',t1,t2,idx[i]
            i+=1
            if cum>=tg and nd>=4: done=True; break
        if not done: return 'non finita',t1,t2,None
        if ph==0: t1=(idx[i-1]-pd.Timestamp(start)).days
        else: t2=(idx[i-1]-pd.Timestamp(start)).days
    return 'completata',t1,t2,None
rows=[]
for pf,pn in (('P','PROP'),('M','MEDIO')):
  for w,(wc,a,b,s0,s1) in WIN.items():
    starts=pd.date_range(s0+'-01',pd.Period(s1).end_time.normalize(),freq='MS')
    for sc in SC:
      for rr in (0.9,1.0):
        t=serie(pf,w,sc,rr); n={'completata':0,'fallita':0,'non finita':0}; T1=[];T2=[]
        for st in starts:
            r,t1,t2,_=run(t,st); n[r]+=1
            if t1 is not None: T1.append(t1)
            if r=='completata': T2.append(t2)
        N=len(starts); yrs=(pd.Timestamp(b)-pd.Timestamp(a)).days/365.25
        rows.append((pn,w,sc,rr,N,n['completata'],n['fallita'],n['non finita'],len(T1),int(np.median(T1)) if T1 else None,int(np.median(T2)) if T2 else None,round(t.s.sum()/yrs,1)))
o=pd.DataFrame(rows,columns=['Emily','finestra','slip','Artu%','partenze','complete','fallite','nonfin','fase1_ok','med_gg_F1','med_gg_tot','rend_annuo%'])
pd.set_option('display.width',220); print(o.to_string(index=False)); o.to_csv('/home/user/GITHUB/report/STIMA_TEMPI_ARTU_EMILYXAU_DATI_2026-12-27.csv',index=False)
