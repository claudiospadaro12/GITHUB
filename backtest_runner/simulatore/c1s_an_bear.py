import pandas as pd,numpy as np
pd.set_option('display.width',260); pd.set_option('display.max_colwidth',90)
def L(p):
    r=pd.read_csv(p); r['ubs']=r.ubs.fillna(''); r['k']=r.ubs+'|'+r.zoe.astype(str)+'|'+r.artu.astype(str)
    r['nleg']=r.ubs.apply(lambda s:0 if s=='' else s.count('+')+1); r['nea']=r.nleg+(r.zoe>0).astype(int)+(r.artu>0).astype(int)
    r['wl']=r.worst_loss/800; r['dd']=r.maxdd_close/800
    r['fails']=r.G_fail+r.GAP_fail+r.NOG_fail; return r.set_index('k')
R={t:L('res_bear_%s.csv'%t) for t in 'ABC'}
Ry={t:pd.read_csv(f).assign(ubs=lambda d:d.ubs.fillna('')).assign(k=lambda d:d.ubs+'|'+d.zoe.astype(str)+'|'+d.artu.astype(str)).set_index('k') for t,f in (('A','res.csv'),('B','res_B.csv'),('C','res_C.csv'))}
n=R['B'].G_n.iloc[0]; print('partenze',n)
# 1) i tre equivalenti senza LoryDaq
eq=[('DowCla:PROP+DowMax:MEDIO+Tommy:ALTO',1.3,0.9),('DowCla:PROP+Tommy:MEDIO+Jack:MEDIO+Artu:PROP',0.9,0.0),('DowCla:PROP+Tommy:MEDIO+Jack:MEDIO',0.9,0.9),
    ('DowCla:PROP+Tommy:ALTO+Jack:PROP',1.3,0.9)]
print('\nEQUIVALENTI senza LoryDaq: rialzo (12m) vs calo')
for u,z,a in eq:
    k=u+'|'+str(z)+'|'+str(a); print(u,z,a)
    for t in 'ABC':
        y=Ry[t].loc[k]; b=R[t].loc[k]
        print('  %s rialzo: med %s pass %d/%d fail %d | calo: pass %d/%d fail %d open %d med %s p90 %s wl %.2f dd %.2f'%(t,y.G_med,y.G_pass,y.G_n,y.G_fail,b.G_pass,b.G_n,b.G_fail,b.G_open,b.G_med,b.G_p90,b.wl,b.dd))
# 2) ranking nel calo
adm=(R['B'].fails==0)&(R['C'].fails==0)&(R['A'].fails==0)&(R['C'].nea<=6)
print('\nAmmesse nel calo (0 fallite in A,B,C, <=6 EA):',adm.sum(),'su',len(R['C']))
C=R['C'][adm].copy(); B=R['B']
C['compl_C']=C.G_pass/C.G_n; C['compl_B']=B.loc[C.index,'G_pass']/B.loc[C.index,'G_n']; C['med_B']=B.loc[C.index,'G_med']
C=C.sort_values(['compl_C','G_med'],ascending=[False,True])
print(C.head(12)[['nea','compl_B','med_B','compl_C','G_med','G_p90','wl','dd']].to_string())
print('con completamento C >= 90%:',(C.compl_C>=0.9).sum(),' >=75%:',(C.compl_C>=0.75).sum())
nogold=C[~C.index.str.contains('Emily|Stefy')]
print('\nsenza oro UBS, migliori:'); print(nogold.head(6)[['nea','compl_B','med_B','compl_C','G_med','G_p90','wl','dd']].to_string())
# P11, P12
for lab,mask in (('con Emily/Stefy',C.index.str.contains('Emily|Stefy')),('senza',~C.index.str.contains('Emily|Stefy'))):
    print(lab,'ammesse',mask.sum(),'compl_C medio',round(C[mask].compl_C.mean(),3),'open medio',round(C[mask].G_open.mean(),1))
al=C.index.str.contains('Tommy:ALTO'); me=C.index.str.contains('Tommy:MEDIO')
print('Tommy ALTO ammesse',al.sum(),'compl',round(C[al].compl_C.mean(),3),' Tommy MEDIO',me.sum(),round(C[me].compl_C.mean(),3))
# quante di tutte con Tommy ALTO / MEDIO sono ammesse (frazione)
allC=R['C']; fa=allC.index.str.contains('Tommy:ALTO'); fm=allC.index.str.contains('Tommy:MEDIO')
print('frazione ammesse Tommy ALTO',round(adm[fa].mean(),3),'MEDIO',round(adm[fm].mean(),3))
# confronto rialzo: ammesse nel rialzo vs calo (stesse combinazioni senza Nasdaq)
C.to_csv('bear_adm.csv')
# solo own
print('\nsolo own (calo): '); print(R['C'][R['C'].nleg==0][['zoe','artu','G_pass','G_fail','G_open','G_med']].to_string())
