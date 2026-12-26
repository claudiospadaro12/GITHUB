import pandas as pd,numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',80)
rB=pd.read_csv('if_rally_B.csv'); rC=pd.read_csv('if_rally_C.csv'); bB=pd.read_csv('if_bear_B.csv'); bC=pd.read_csv('if_bear_C.csv')
for d in (rB,rC,bB,bC): d['ubs']=d.ubs.fillna(''); d['key']=d.ubs+'|'+d.zoe.astype(str)+'|'+d.artu.astype(str); d.set_index('key',inplace=True)
rC=rC.reindex(rB.index); assert not rC.isna().any().any()
SPLIT={6:0.8,7:0.7,8:0.6,10:0.5}; KS=[0.5,0.75,1.0,1.5,2.0,3.0]
nleg=rB.ubs.apply(lambda s:0 if s=='' else s.count('+')+1); own=(rB.zoe>0)|(rB.artu>0)
sold=rB.ubs.str.contains('Emily|Stefy')
out=[]; best={}
for d,sp in SPLIT.items():
    cand=[]
    for k in KS:
        key='%d_%s'%(d,k)
        ok=(rB['br_'+key]<=0.10)&(rC['br_'+key]<=0.25)
        pay=rB['wd_'+key]*sp
        t=pd.DataFrame({'k':k,'brB':rB['br_'+key],'brC':rC['br_'+key],'pay_med_B':pay,'pay_mean_B':rB['wm_'+key]*sp,'pay_med_C':rC['wd_'+key]*sp,'nleg':nleg,'own':own,'sold':sold,'ok':ok})
        cand.append(t[t.ok])
    c=pd.concat(cand); c['d']=d; c['ubs']=rB.loc[c.index,'ubs'] if False else [i.split('|')[0] for i in c.index]; c['key']=c.index
    out.append(c)
    print('\n=== DD %d%% (split %d%%): ammesse (combo x k) %d'%(d,sp*100,len(c)))
    for lab,m in (('migliore assoluta',slice(None)),('con >=1 EA nostro (Zoe/Artu)',c.own),('senza Emily/Stefy',~c.sold),('con >=1 nostro e senza Emily/Stefy',c.own&~c.sold)):
        x=c[m] if not isinstance(m,slice) else c
        x=x.sort_values(['pay_med_B','brB'],ascending=[False,True]).head(3)
        print(' --',lab)
        for i,r in x.iterrows():
            bk=bB.index.isin([i]).any()
            bear='n/d' if i not in bB.index else '%.0f%% viol, med %.1f%%'%(100*bB.loc[i,'br_%d_%s'%(d,r.k)],bB.loc[i,'wd_%d_%s'%(d,r.k)]*sp)
            print('   k=%.2f  %-62s | pay med B %.1f%% C %.1f%% (medio B %.1f%%) viol B %.0f%% C %.0f%% | calo: %s'%(r.k,r.name,r.pay_med_B,r.pay_med_C,r.pay_mean_B,100*r.brB,100*r.brC,bear))
pd.concat(out).to_csv('if_ammesse.csv',index=False)
