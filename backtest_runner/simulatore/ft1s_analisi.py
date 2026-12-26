import pandas as pd,numpy as np,sys
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',90)
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'
def L(p):
    d=pd.read_csv(p); d['ubs']=d.ubs.fillna(''); d['key']=d.ubs+'|'+d.zoe.astype(str)+'|'+d.artu.astype(str); return d.set_index('key')
O={(w,t):L(H+'ft1s_%s_%s.csv'%(w,t)) for w in('rally','bear') for t in 'BC'}
I={(w,t):L(H+'if_%s_%s.csv'%(w,t)) for w in('rally','bear') for t in 'BC'}
Fm={(w,t):L(H+'ft_%s_%s.csv'%(w,t)) for w in('rally','bear') for t in 'BC'}
KS=[0.5,0.75,1.0,1.5,2.0,3.0]; SP={6:0.8,7:0.7,8:0.6,10:0.5}; MODES=['S0','T','C','TC']
common=O[('rally','B')].index
for x in O.values(): common=common.intersection(x.index)
for x in I.values(): common=common.intersection(x.index)
print('varianti comuni',len(common))
out=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.append(s)
# tabella lunga per ammesse
rows=[]
for k in KS:
    for m in MODES:
        key='%s_%s'%(m,k)
        t=pd.DataFrame({'k':k,'mode':m,'brB':O[('rally','B')].loc[common,'br_'+key],'brC':O[('rally','C')].loc[common,'br_'+key],
          'bB':O[('bear','B')].loc[common,'br_'+key],'bC':O[('bear','C')].loc[common,'br_'+key],
          'payB':O[('rally','B')].loc[common,'pay_'+key],'payC':O[('rally','C')].loc[common,'pay_'+key],
          'bpayB':O[('bear','B')].loc[common,'pay_'+key],'bpayC':O[('bear','C')].loc[common,'pay_'+key],
          'fundB':O[('rally','B')].loc[common,'fund_'+key],'bfundB':O[('bear','B')].loc[common,'fund_'+key]})
        if m in('S0','TC'):
            t['firstB']=O[('rally','B')].loc[common,'first_'+key]; t['passB']=O[('rally','B')].loc[common,'pass_'+key]
            t['delayB']=O[('rally','B')].loc[common,'delay_'+key]; t['stuckB']=O[('rally','B')].loc[common,'stuck_'+key]; t['stuckC']=O[('rally','C')].loc[common,'stuck_'+key]
        rows.append(t)
T=pd.concat(rows); T['key']=T.index; T['nown']=(T.key.str.split('|').str[1].astype(float)>0)|(T.key.str.split('|').str[2].astype(float)>0)
ra=lambda t:(t.brB<=0.10)&(t.brC<=0.25); ca=lambda t:(t.bB<=0.34)&(t.bC<=0.34)
P('=== P1/P4: numero di (combinazione x k) ammesse robuste per modalita')
cnt={}
for m in MODES:
    t=T[T['mode']==m]; cnt[m]=(ra(t).sum(),ca(t).sum(),(ra(t)&ca(t)).sum(),(ra(t)&ca(t)&t.nown).sum())
    P(' %-3s rialzo %7d | calo %7d | rialzo+calo %7d | ... con EA nostro da zero %7d'%((m,)+tuple(cnt[m])))
P(' P1: TC/S0 sul rialzo = %.2f (previsto <=0.70)'%(cnt['TC'][0]/cnt['S0'][0]))
P(' P4: TC/S0 sul calo = %.2f (previsto <0.50)'%(cnt['TC'][1]/cnt['S0'][1]))
# iFunds
ifn={}
for dd in (6,7,8,10):
    c=[];
    for k in KS:
        kk='%d_%s'%(dd,k)
        t=pd.DataFrame({'brB':I[('rally','B')].loc[common,'br_'+kk],'brC':I[('rally','C')].loc[common,'br_'+kk],'bB':I[('bear','B')].loc[common,'br_'+kk],'bC':I[('bear','C')].loc[common,'br_'+kk]})
        c.append((ra(t).sum(),ca(t).sum(),(ra(t)&ca(t)).sum()))
    ifn[dd]=np.sum(c,axis=0); P(' iFunds DD %2d%% rialzo %7d | calo %7d | rialzo+calo %7d'%((dd,)+tuple(ifn[dd])))
P(' P7: calo iFunds (6/8/10) %s contro 1 Step TC %d'%(','.join(str(int(ifn[d][1])) for d in (6,8,10)),cnt['TC'][1]))
P('\n=== P2: effetto sul payout mediano (rialzo B) sulle ammesse-rialzo S0, media su k: S0-T e S0-C')
t0=T[T['mode']=='S0'].set_index(['key','k']); 
ad=ra(T[T['mode']=='S0']); idx=T[T['mode']=='S0'][ad].set_index(['key','k']).index
d={}
for m in ('T','C','TC'):
    tm=T[T['mode']==m].set_index(['key','k']); d[m]=(t0.loc[idx,'payB']-tm.loc[idx,'payB']).mean()
P('  perdita media di incasso (punti %% del conto): solo trailing %.2f, solo consistency %.2f, entrambe %.2f (n=%d)'%(d['T'],d['C'],d['TC'],len(idx)))
P('\n=== P3: giorni per passare la Challenge (rialzo B), rapporto TC/S0 mediano per k')
tS=T[T['mode']=='S0'].set_index(['key','k']); tT=T[T['mode']=='TC'].set_index(['key','k'])
for k in KS:
    ix=[i for i in tS.index if i[1]==k]; a=tS.loc[ix,'passB']; b=tT.loc[ix,'passB']; ok=a.notna()&b.notna()&(a>0)
    P('  k=%.2f combinazioni con passaggio definito %6d | giorni S0 mediano %.0f TC %.0f | rapporto mediano %.2f | quota con quasi-bloccate (stuck TC>0 in B) %.3f'%(k,ok.sum(),a[ok].median(),b[ok].median(),(b[ok]/a[ok]).median(),(tT.loc[ix,'stuckB']>0).mean()))
# skeleton
sk='DowCla:MEDIO+DowMax:PROP+Tommy:ALTO+YenZoe:MEDIO|0.0|0.9'
P('\n=== combinazione-scheletro k=1 (',sk,')')
for w in('rally','bear'):
    for t in 'BC':
        o=O[(w,t)].loc[sk]; f=Fm[(w,t)].loc[sk]; i=I[(w,t)].loc[sk]
        P('  %s %s | 1 Step TC: viol %.0f%% funded %.0f%% incasso med %.1f%% medio %.1f%% passa gg %s ritardo %s | S0: viol %.0f%% incasso %.1f%% | T %.0f%%/%.1f%% | C %.0f%%/%.1f%% | 2 Step: viol %.0f%% incasso %.1f%% | iFunds6: viol %.0f%% incasso %.1f%% iFunds10: %.0f%% %.1f%%'%(w,t,
          100*o['br_TC_1.0'],100*o['fund_TC_1.0'],o['pay_TC_1.0'],o['paym_TC_1.0'],o['pass_TC_1.0'],o['delay_TC_1.0'],100*o['br_S0_1.0'],o['pay_S0_1.0'],100*o['br_T_1.0'],o['pay_T_1.0'],100*o['br_C_1.0'],o['pay_C_1.0'],
          100*f['ftbr_1.0'],f['ftpay_1.0'],100*i['br_6_1.0'],i['wd_6_1.0']*SP[6],100*i['br_10_1.0'],i['wd_10_1.0']*SP[10]))
# migliori robuste (rialzo+calo) per piattaforma
P('\n=== migliori ammesse robuste (rialzo+calo), ordine per incasso mediano rialzo B')
for m in ('TC','S0'):
    t=T[(T['mode']==m)&ra(T)&ca(T)].sort_values('payB',ascending=False)
    P(' 1 Step %s: %d ammesse; migliori 6:'%(m,len(t)))
    for _,r in t.head(6).iterrows(): P('   k=%.2f %-62s rialzo: viol B %.0f%% C %.0f%% incasso B %.1f%% C %.1f%% funded %.0f%% passa gg %s | calo viol %.0f%%/%.0f%% incasso %.1f/%.1f'%(r.k,r.key,100*r.brB,100*r.brC,r.payB,r.payC,100*r.fundB,'n/d' if 'passB' not in r or np.isnan(r.get('passB',np.nan)) else int(r.passB),100*r.bB,100*r.bC,r.bpayB,r.bpayC))
    t2=t[t.nown]
    P('   con EA nostro da zero: %d; migliori 3:'%len(t2))
    for _,r in t2.head(3).iterrows(): P('   k=%.2f %-62s incasso B %.1f%% C %.1f%% calo %.1f/%.1f viol rialzo %.0f/%.0f calo %.0f/%.0f'%(r.k,r.key,r.payB,r.payC,r.bpayB,r.bpayC,100*r.brB,100*r.brC,100*r.bB,100*r.bC))
for dd in (6,8,10):
    rows=[]
    for k in KS:
        kk='%d_%s'%(dd,k)
        t=pd.DataFrame({'k':k,'brB':I[('rally','B')].loc[common,'br_'+kk],'brC':I[('rally','C')].loc[common,'br_'+kk],'bB':I[('bear','B')].loc[common,'br_'+kk],'bC':I[('bear','C')].loc[common,'br_'+kk],
          'payB':I[('rally','B')].loc[common,'wd_'+kk]*SP[dd],'payC':I[('rally','C')].loc[common,'wd_'+kk]*SP[dd],'bpayB':I[('bear','B')].loc[common,'wd_'+kk]*SP[dd],'bpayC':I[('bear','C')].loc[common,'wd_'+kk]*SP[dd]}); t['key']=t.index; rows.append(t)
    t=pd.concat(rows); t=t[ra(t)&ca(t)].sort_values('payB',ascending=False)
    P(' iFunds DD %d%% (split %.0f%%): %d ammesse; migliori 3:'%(dd,100*SP[dd],len(t)))
    for _,r in t.head(3).iterrows(): P('   k=%.2f %-62s rialzo incasso B %.1f%% C %.1f%% | calo %.1f/%.1f viol rialzo %.0f/%.0f calo %.0f/%.0f'%(r.k,r.key,r.payB,r.payC,r.bpayB,r.bpayC,100*r.brB,100*r.brC,100*r.bB,100*r.bC))

P('\n=== dettaglio tempi 1 Step TC sulle prime ammesse robuste e sullo scheletro (rialzo B)')
t=T[(T['mode']=='TC')&ra(T)&ca(T)].sort_values('payB',ascending=False).head(6)
for _,r in t.iterrows(): P('   k=%.2f %-62s passa gg %s primo prelievo gg %s quasi-bloccate B %.0f%% C %.0f%%'%(r.k,r.key,r.passB,r.firstB,100*r.stuckB,100*r.stuckC))
r=T[(T['mode']=='TC')&(T.key==sk)&(T.k==1.0)].iloc[0]; P('   scheletro k=1: passa gg %s primo prelievo gg %s'%(r.passB,r.firstB))
P('\n=== effetto della consistency sul rischio di restare bloccati (quota di partenze con obiettivo raggiunto ma non passato entro 365 giorni, rialzo B, mediana e 90 percentile fra le ammesse)')
for k in KS:
    t=T[(T['mode']=='TC')&(T.k==k)&ra(T)]
    P('   k=%.2f ammesse %6d mediana %.3f p90 %.3f'%(k,len(t),t.stuckB.median(),t.stuckB.quantile(0.9)))
open('/home/user/GITHUB/report/CONFRONTO_1STEP_IFUNDS_OUTPUT_2026-12-26.txt','w').write('\n'.join(out))
pd.concat([T[(T['mode']==m)&ra(T)&ca(T)].sort_values('payB',ascending=False).head(300) for m in ('TC','S0')]).to_csv('/home/user/GITHUB/report/CONFRONTO_1STEP_IFUNDS_TOP300_2026-12-26.csv',index=False)
