import pandas as pd,numpy as np,sys,os
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',100)
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'; WIN=sys.argv[1]
def L(t):
    r=pd.read_csv(H+'c1t_%s_%s.csv'%(WIN,t)); r['ubs']=r.ubs.fillna(''); r['k']=r.ubs+'|'+r.zoe.astype(str)+'|'+r.artu.astype(str)
    r['wl']=r.worst_loss/800; r['dd']=r.maxdd_close/800; r['nleg']=r.ubs.apply(lambda s:0 if s=='' else s.count('+')+1); r['nea']=r.nleg+(r.zoe>0)+(r.artu>0); return r.set_index('k')
D={t:L(t) for t in 'ABC'}; n=D['A']['S_n'].iloc[0]; out=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.append(s)
def adm(r,full=True):  # 0 fallite statico in G, GAP, NOG
    ok=(r.S_fail==0)&(r.Sgap_fail==0)&(r.Snog_fail==0)
    if WIN=='rally': ok&=(r.S_pass==r.S_n)&(r.Sgap_pass==r.Sgap_n)&(r.Snog_pass==r.Snog_n)
    return ok
def admTC(r):
    ok=(r.TC_fail==0)&(r.TCgap_fail==0)&(r.TCnog_fail==0)
    if WIN=='rally': ok&=(r.TC_pass==r.TC_n)
    return ok
P('finestra',WIN,'partenze',n,'varianti',len(D['A']))
sA=adm(D['A'])&adm(D['B'])&adm(D['C']); tA=admTC(D['A'])&admTC(D['B'])&admTC(D['C'])
sA2=(D['A'].S_fail==0)&(D['A'].Snog if False else True)
# S ammesse come nel test del 27/12 (G, GAP, NOG tutti 0 fallite non disponibili per S: uso solo G; indicare)
P('ammesse (0 fallite in A,B,C): S(statico, G+GAP+NOG) %d | TC (G,GAP,NOG) %d | rapporto %.2f'%(sA.sum(),tA.sum(),tA.sum()/max(1,sA.sum())))
for tag in ('S','T','C','TC'):
    a=pd.concat([D[t][tag+'_pass']/n for t in 'ABC'],axis=1); f=pd.concat([D[t][tag+'_fail'] for t in 'ABC'],axis=1)
    P(' %-3s media completate A/B/C %.3f/%.3f/%.3f | media fallite %.2f/%.2f/%.2f | varianti con 0 fallite in A,B,C %d'%((tag,)+tuple(a.mean())+tuple(f.mean())+(int((f==0).all(axis=1).sum()),)))
P('quasi-bloccate (obiettivo raggiunto ma non passato) medie TC A/B/C: %.2f %.2f %.2f su %d partenze'%(D['A'].TC_stuck.mean(),D['B'].TC_stuck.mean(),D['C'].TC_stuck.mean(),n))
# effetto medio su tutte le varianti con 0 fallite in S in C
base=D['C'][D['C'].S_fail==0]
P('Su varianti con 0 fallite statiche in C (%d): completate S %.3f -> T %.3f, C %.3f, TC %.3f; fallite TC media %.2f'%(len(base),(base.S_pass/n).mean(),(base.T_pass/n).mean(),(base.C_pass/n).mean(),(base.TC_pass/n).mean(),base.TC_fail.mean()))
P('  effetto trailing da solo %.3f ; consistency da sola %.3f (punti di quota completata, media)'%((base.S_pass-base.T_pass).mean()/n,(base.S_pass-base.C_pass).mean()/n))
# robuste del rialzo e migliore
R=[('R1 Lory P+DowCla P+DowMax M+Tommy A 1,3/0,9','Lory:PROP+DowCla:PROP+DowMax:MEDIO+Tommy:ALTO|1.3|0.9'),
 ('R2 Lory P+DowCla P+Tommy A+Jack P 1,3/0,9','Lory:PROP+DowCla:PROP+Tommy:ALTO+Jack:PROP|1.3|0.9'),
 ('R3 Lory P+DowCla P+Tommy M+Jack M+Artu P 0,9/0','Lory:PROP+DowCla:PROP+Tommy:MEDIO+Jack:MEDIO+Artu:PROP|0.9|0.0'),
 ('R4 Lory P+DowCla P+Tommy M+Jack M 0,9/0,9','Lory:PROP+DowCla:PROP+Tommy:MEDIO+Jack:MEDIO|0.9|0.9'),
 ('Migliore 27/12 Lory P+Tommy A+Yen P+Jack M 0/0,9','Lory:PROP+Tommy:ALTO+YenZoe:PROP+Jack:MEDIO|0.0|0.9')]
P('\n=== combinazioni di riferimento: passate/non finite/fallite su %d (S statico -> TC), mediana giorni'%n)
for nm,k in R:
    for t in 'ABC':
        if k in D[t].index:
            r=D[t].loc[k]
            P(' %-52s %s S %2d/%2d/%2d med %5s | TC %2d/%2d/%2d med %5s p90 %5s stuck %d | T %2d/%2d/%2d C %2d/%2d/%2d'%(nm,t,r.S_pass,r.S_open,r.S_fail,r.S_med if r.S_pass else '-',r.TC_pass,r.TC_open,r.TC_fail,r.TC_med if r.TC_pass else '-',r.TC_p90 if r.TC_pass else '-',r.TC_stuck,r.T_pass,r.T_open,r.T_fail,r.C_pass,r.C_open,r.C_fail))
        else: P(nm,t,'non presente')
# classifica TC con giorno peggiore <=2,5 e 2,0
for cap,ddcap in ((2.5,99),(2.0,5.0)):
    c=D['C']; ok=tA&(c.wl<=cap)&(c.dd<=ddcap)
    P('\n=== ammesse in TC con giorno peggiore <= %.1f%%, DD chiuso <= %s%%: %d (in S con lo stesso cap: %d)'%(cap,ddcap,ok.sum(),(sA&(c.wl<=cap)&(c.dd<=ddcap)).sum()))
    t=c[ok].copy(); t['comp']=t.TC_pass/n; t['compB']=D['B'].loc[t.index,'TC_pass']/n
    t=t.sort_values(['comp','TC_med'],ascending=[False,True])
    for k,r in t.head(8).iterrows(): P('  %-78s EA %d completate C %.0f%% B %.0f%% giorni C %s (p90 %s) B %s | quasi-bloccate C %d | giorno peggiore %.2f%% DD %.1f%%'%(k,r.nea,100*r.comp,100*r.compB,r.TC_med,r.TC_p90,D['B'].loc[k,'TC_med'],r.TC_stuck,r.wl,r.dd))
    t0=c[(sA&(c.wl<=cap)&(c.dd<=ddcap))].copy(); t0['comp']=t0.S_pass/n; t0=t0.sort_values(['comp','S_med'],ascending=[False,True])
    P('  riferimento statico (stesso cap): migliori %s'%', '.join('%.0f%% (%s gg)'%(100*r.comp,r.S_med) for _,r in t0.head(3).iterrows()))
# migliori in assoluto
ok=tA&(D['C'].wl<=2.5)
t=D['C'][ok]
# top 300
tt=D['C'][tA&(D['C'].wl<=2.5)].copy(); tt['comp']=tt.TC_pass/n; tt=tt.sort_values(['comp','TC_med'],ascending=[False,True]).head(300)
tt[['nea','TC_pass','TC_open','TC_fail','TC_med','TC_p90','TC_stuck','S_pass','S_med','wl','dd']].to_csv('/home/user/GITHUB/report/CHALLENGE_1STEP_80K_TRAILING_%s_TOP300_2026-12-27.csv'%WIN.upper())
# Lory vs Nas vs senza
P('\n=== effetto dei set Nasdaq nelle ammesse TC con giorno peggiore <= 2,5%')
c=D['C']; ok=tA&(c.wl<=2.5)
for lab,mask in (('con LoryDaq',c.ubs.str.contains('Lory')),('con NasLory',c.ubs.str.contains('Nas:')),('senza Nasdaq',~c.ubs.str.contains('Lory|Nas:'))):
    t=c[ok&mask]
    if len(t): P('  %-14s ammesse %5d | completate C mediana %.0f%% massimo %.0f%%'%(lab,len(t),100*(t.TC_pass/n).median(),100*(t.TC_pass/n).max()))
open('/home/user/GITHUB/report/CHALLENGE_1STEP_80K_TRAILING_%s_OUTPUT_2026-12-27.txt'%WIN.upper(),'w').write('\n'.join(out))
