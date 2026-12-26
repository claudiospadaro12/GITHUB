import pandas as pd,numpy as np
df=pd.read_csv('artu_trades.csv',parse_dates=['d'])
def adj(df,en,ex):
    R=df.R-(en+np.where(df.kind=='sl',ex,0))/df.sl
    fm=df.fmin-(en+np.where(df.kind=='sl',ex,0))/df.sl
    return R,np.minimum(fm,R)
out=[]
wins={'2004-2026 (23 anni)':('2004-01-01','2026-12-31'),'2013-2015 (ribasso)':('2013-01-01','2015-12-31'),'2020-2026 (rialzo)':('2020-01-01','2026-12-31'),'2024-09..2026-11':('2024-09-01','2026-12-31')}
for wn,(a,b) in wins.items():
    d=df[(df.d>=a)&(df.d<=b)]
    for sc,(en,ex) in {'A senza':(0,0),'B medio':(1.95,.32),'C stress':(4.286,.745)}.items():
        R,fm=adj(d,en,ex)
        dd=d.assign(R=R.values,fm=fm.values)
        for r in (0.5,0.9,1.0):
            pnl=dd.R*r; 
            mon=pnl.groupby(dd.d.dt.to_period('M')).sum()
            # all calendar months incl. zero
            idx=pd.period_range(mon.index.min(),mon.index.max(),freq='M'); mon=mon.reindex(idx,fill_value=0)
            day=(dd.fm*r).groupby(dd.d).sum()
            cum=pnl.cumsum(); ddmax=(cum.cummax()-cum).max()
            pf=R[R>0].sum()/-R[R<0].sum()
            out.append((wn,sc,r,len(d),round(pf,2),round(R.sum()*r/ (len(idx)/12),1) ,round(mon.min(),2),str(mon.idxmin()),round(day.min(),2),round(ddmax,2),round(len(d)/len(idx),2)))
o=pd.DataFrame(out,columns=['finestra','scenario','rischio%','n','PF','rend_%anno_su_80k','peggior_mese%','mese','peggior_giorno%','DD_chiuso%','op_mese'])
pd.set_option('display.width',250); pd.set_option('display.max_columns',20)
print(o.to_string()); o.to_csv('artu_stats.csv',index=False)
