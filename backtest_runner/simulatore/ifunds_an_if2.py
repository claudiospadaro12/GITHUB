import pandas as pd,numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',80)
rB=pd.read_csv('if_rally_B.csv'); rC=pd.read_csv('if_rally_C.csv'); bB=pd.read_csv('if_bear_B.csv'); bC=pd.read_csv('if_bear_C.csv')
for d in (rB,rC,bB,bC): d['ubs']=d.ubs.fillna(''); d['key']=d.ubs+'|'+d.zoe.astype(str)+'|'+d.artu.astype(str); d.set_index('key',inplace=True)
rC=rC.reindex(rB.index); bC=bC.reindex(bB.index)
SPLIT={6:0.8,7:0.7,8:0.6,10:0.5}; KS=[0.5,0.75,1.0,1.5,2.0,3.0]
common=bB.index.intersection(rB.index); print('combinazioni comuni rialzo/calo',len(common))
R=[]
for d,sp in SPLIT.items():
    rows=[]
    for k in KS:
        key='%d_%s'%(d,k)
        t=pd.DataFrame({'k':k,'brB':rB.loc[common,'br_'+key],'brC':rC.loc[common,'br_'+key],'pay_B':rB.loc[common,'wd_'+key]*sp,'pay_C':rC.loc[common,'wd_'+key]*sp,
           'bear_brB':bB.loc[common,'br_'+key],'bear_brC':bC.loc[common,'br_'+key],'bear_payB':bB.loc[common,'wd_'+key]*sp,'bear_payC':bC.loc[common,'wd_'+key]*sp})
        t['d']=d; rows.append(t)
    t=pd.concat(rows); t['key']=t.index; R.append(t)
T=pd.concat(R)
adm=(T.brB<=0.10)&(T.brC<=0.25)
print('ammesse nel rialzo (combinazioni senza Nasdaq):',adm.sum(),' di cui con calo <=33% in B e C:',(adm&(T.bear_brB<=0.34)&(T.bear_brC<=0.34)).sum())
for d in SPLIT:
    x=T[(T.d==d)]; a=x[(x.brB<=0.10)&(x.brC<=0.25)]; s=a[(a.bear_brB<=0.34)&(a.bear_brC<=0.34)]
    print('\n== DD %d%%: ammesse rialzo %d, sopravvivono anche al calo (<=2 violazioni su 6 in B e C) %d'%(d,len(a),len(s)))
    print('   frazione ammesse con calo 100%% violazioni B: %.2f'%((a.bear_brB==1.0).mean()))
    if len(s):
        top=s.sort_values('pay_B',ascending=False).head(4)
        for i,r in top.iterrows(): print('   k=%.2f %-62s rialzo: pay B %.1f%% C %.1f%% viol %.0f%%/%.0f%% | calo: viol %.0f%%/%.0f%% pay B %.1f%% C %.1f%%'%(r.k,r.key,r.pay_B,r.pay_C,100*r.brB,100*r.brC,100*r.bear_brB,100*r.bear_brC,r.bear_payB,r.bear_payC))
    # miglior k per tutte le combinazioni (solo i k ammessi nel calo)
    print('   k piu alto che sopravvive al calo (viol<=34%% B e C): ',sorted(s.k.unique())[-3:] if len(s) else 'nessuno')
T.to_csv('if_T.csv',index=False)
