import pandas as pd,numpy as np
pd.set_option('display.width',280); pd.set_option('display.max_colwidth',100)
def L(p):
    r=pd.read_csv(p); r['ubs']=r.ubs.fillna(''); r['k']=r.ubs+'|'+r.zoe.astype(str)+'|'+r.artu.astype(str)
    r['nleg']=r.ubs.apply(lambda s:0 if s=='' else s.count('+')+1); r['nea']=r.nleg+(r.zoe>0).astype(int)+(r.artu>0).astype(int)
    r['wl']=r.worst_loss/800; r['dd']=r.maxdd_close/800; r['fails']=r.G_fail+r.GAP_fail+r.NOG_fail
    r['compl']=r.G_pass/r.G_n; return r.set_index('k')
R={t:L('res_bear2_%s.csv'%t) for t in 'ABC'}
n=R['B'].G_n.iloc[0]; print('partenze',n,'combinazioni',len(R['A']))
cols=['G_pass','G_fail','G_open','G_med','wl','dd']
rb=[('Lory:PROP+DowCla:PROP+DowMax:MEDIO+Tommy:ALTO',1.3,0.9),('Lory:PROP+DowCla:PROP+Tommy:ALTO+Jack:PROP',1.3,0.9),
    ('Lory:PROP+DowCla:PROP+Tommy:MEDIO+Jack:MEDIO+Artu:PROP',0.9,0.0),('Lory:PROP+DowCla:PROP+Tommy:MEDIO+Jack:MEDIO',0.9,0.9)]
print('\n=== LE 4 PIU ROBUSTE DEL RIALZO, nel calo; sostituzioni')
for u,z,a in rb:
    for lab,uu in (('Lory',u),('Nas',u.replace('Lory','Nas')),('Yen',u.replace('Lory:PROP','YenZoe:PROP')),('senza',u.replace('Lory:PROP+','')),('Lory+Nas',u+'+Nas:PROP')):
        k=uu+'|'+str(z)+'|'+str(a)
        if k not in R['B'].index: print(lab,'n/d',k); continue
        print('%-9s %-72s'%(lab,uu),z,a,' '.join('%s:%d/%d/%d(f%d) med%s wl%.2f dd%.2f'%(t,R[t].loc[k].G_pass,R[t].loc[k].G_open,n,R[t].loc[k].G_fail,R[t].loc[k].G_med,R[t].loc[k].wl,R[t].loc[k].dd) for t in 'BC'))
adm=(R['A'].fails==0)&(R['B'].fails==0)&(R['C'].fails==0)
print('\nammesse (0 fallite A,B,C):',adm.sum(),'su',len(adm))
C=R['C'][adm].copy(); C['compl_B']=R['B'].loc[C.index,'compl']; C['med_B']=R['B'].loc[C.index,'G_med']
C=C.sort_values(['compl','G_med'],ascending=[False,True])
print(C.head(15)[['nea','compl_B','med_B','compl','G_med','G_p90','wl','dd']].to_string())
print('compl C >= 90%:',(C.compl>=0.9).sum(),' >=75%:',(C.compl>=0.75).sum())
top=C.head(10).index; print('nella top 10 con Nasdaq (Lory/Nas):',sum(('Lory' in k or 'Nas' in k) for k in top))
for lab,mask in (('con Lory o Nas',C.index.str.contains('Lory|Nas')),('senza',~C.index.str.contains('Lory|Nas'))):
    print(lab,'ammesse',mask.sum(),'compl C medio %.3f'%C[mask].compl.mean(),'max %.3f'%C[mask].compl.max())
C.to_csv('bear2_adm.csv')
