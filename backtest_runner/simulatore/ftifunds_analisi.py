import pandas as pd,numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',80)
def L(p):
    d=pd.read_csv(p); d['ubs']=d.ubs.fillna(''); d['key']=d.ubs+'|'+d.zoe.astype(str)+'|'+d.artu.astype(str); return d.set_index('key')
fR={t:L('ft_rally_%s.csv'%t) for t in 'BC'}; fB={t:L('ft_bear_%s.csv'%t) for t in 'BC'}
iR={t:L('if_rally_%s.csv'%t) for t in 'BC'}; iB={t:L('if_bear_%s.csv'%t) for t in 'BC'}
KS=[0.5,0.75,1.0,1.5,2.0,3.0]; SP={6:0.8,7:0.7,8:0.6,10:0.5}
def row(key,k,d):
    o={}
    for w,f,i in (('rally',fR,iR),('bear',fB,iB)):
        for t in 'BC':
            fk=f[t].loc[key]; ik=i[t].loc[key]
            o[(w,t)]=dict(ft_br=fk['ftbr_%s'%k],ft_fund=fk['ftfund_%s'%k],ft_first=fk['ftfirst_%s'%k],ft_pay=fk['ftpay_%s'%k],ft_paym=fk['ftpaym_%s'%k],
                          if_br=ik['br_%d_%s'%(d,k)],if_pay=ik['wd_%d_%s'%(d,k)]*SP[d],if_paym=ik['wm_%d_%s'%(d,k)]*SP[d])
    return o
print('=== (A) stessa combinazione e k')
cases=[('DowCla:MEDIO+DowMax:PROP+Tommy:ALTO+YenZoe:MEDIO|0.0|0.9',1.0,6),('DowCla:PROP+Tommy:ALTO+YenZoe:MEDIO|0.0|0.9',2.0,10),('DowCla:PROP+Tommy:ALTO+YenZoe:MEDIO|0.0|0.9',1.5,8)]
for key,k,d in cases:
    print('\n',key,'k',k,'(iFunds DD %d%%)'%d)
    o=row(key,k,d)
    for (w,t),v in o.items():
        print('  %s %s | FTMO: arriva al funded %.0f%%, violazioni %.0f%%, primo incasso giorno %s, incasso mediano %.1f%% medio %.1f%% | iFunds: violazioni %.0f%%, incasso mediano %.1f%% medio %.1f%%'%(w,t,100*v['ft_fund'],100*v['ft_br'],'n/d' if np.isnan(v['ft_first']) else int(v['ft_first']),v['ft_pay'],v['ft_paym'],100*v['if_br'],v['if_pay'],v['if_paym']))
# (B) migliori per piattaforma con la regola di robustezza
common=fB['B'].index.intersection(fR['B'].index)
rows=[]
for k in KS:
    kk=str(k)
    t=pd.DataFrame({'k':k,'brB':fR['B'].loc[common,'ftbr_'+kk],'brC':fR['C'].loc[common,'ftbr_'+kk],'bB':fB['B'].loc[common,'ftbr_'+kk],'bC':fB['C'].loc[common,'ftbr_'+kk],
      'payB':fR['B'].loc[common,'ftpay_'+kk],'payC':fR['C'].loc[common,'ftpay_'+kk],'first':fR['B'].loc[common,'ftfirst_'+kk],'fund':fR['B'].loc[common,'ftfund_'+kk],
      'bpayB':fB['B'].loc[common,'ftpay_'+kk],'bpayC':fB['C'].loc[common,'ftpay_'+kk],'bfund':fB['B'].loc[common,'ftfund_'+kk],'nown':(fR['B'].loc[common,'zoe']>0)|(fR['B'].loc[common,'artu']>0)})
    rows.append(t)
T=pd.concat(rows); T['key']=T.index
adm=(T.brB<=0.10)&(T.brC<=0.25)&(T.bB<=0.34)&(T.bC<=0.34)
print('\n=== (B) FTMO 2 Step: ammesse robuste',adm.sum(),'su',len(T))
x=T[adm].sort_values('payB',ascending=False).head(5)
for i,r in x.iterrows(): print('  k=%.2f %-60s rialzo: funded %.0f%% primo incasso g%s pay B %.1f%% C %.1f%% | calo: funded %.0f%% pay B %.1f%% C %.1f%%'%(r.k,r.key,100*r.fund,'n/d' if np.isnan(r['first']) else int(r['first']),r.payB,r.payC,100*r.bfund,r.bpayB,r.bpayC))
print('FTMO: ammesse con payout rialzo B > 0: %d'%((adm)&(T.payB>0)).sum())
print('FTMO: migliori senza vincolo calo (rialzo B<=10%, C<=25%):')
a2=(T.brB<=0.10)&(T.brC<=0.25)
for i,r in T[a2].sort_values('payB',ascending=False).head(3).iterrows(): print('  k=%.2f %-60s rialzo pay B %.1f%% C %.1f%% funded %.0f%% | calo viol %.0f%%/%.0f%% pay %.1f/%.1f'%(r.k,r.key,r.payB,r.payC,100*r.fund,100*r.bB,100*r.bC,r.bpayB,r.bpayC))
T.to_csv('ft_T.csv',index=False)
