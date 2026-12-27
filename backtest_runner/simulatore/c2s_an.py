import pandas as pd,numpy as np,sys
pd.set_option('display.width',250)
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'; WIN=sys.argv[1]
def L(pref,t):
    r=pd.read_csv(H+'%s_%s_%s.csv'%(pref,WIN,t)); r['ubs']=r.ubs.fillna(''); r['k']=r.ubs+'|'+r.zoe.astype(str)+'|'+r.artu.astype(str)
    r['wl']=r.worst_loss/800; r['dd']=r.maxdd_close/800; r['nleg']=r.ubs.apply(lambda s:0 if s=='' else s.count('+')+1); r['nea']=r.nleg+(r.zoe>0)+(r.artu>0); return r.set_index('k')
D2={t:L('c2s',t) for t in 'ABC'}; D1={t:L('c1t',t) for t in 'ABC'}; n=D2['A']['G_n'].iloc[0]; out=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.append(s)
def adm2(r):
    ok=(r.G_fail==0)&(r.Gap_fail==0)&(r.Nog_fail==0)
    if WIN=='rally': ok&=(r.G_pass==r.G_n)&(r.Gap_pass==r.Gap_n)&(r.Nog_pass==r.Nog_n)
    return ok
def adm1(r):
    ok=(r.TC_fail==0)&(r.TCgap_fail==0)&(r.TCnog_fail==0)
    if WIN=='rally': ok&=(r.TC_pass==r.TC_n)
    return ok
a2=adm2(D2['A'])&adm2(D2['B'])&adm2(D2['C']); a1=adm1(D1['A'])&adm1(D1['B'])&adm1(D1['C'])
a2=a2.reindex(a1.index).fillna(False); 
P('finestra',WIN,'partenze',n,'varianti',len(D2['A']))
P('ammesse: 1 Step TC %d | 2 Step %d | rapporto 2S/1S %.2f | in entrambe %d | solo 1S %d | solo 2S %d'%(a1.sum(),a2.sum(),a2.sum()/max(1,a1.sum()),(a1&a2).sum(),(a1&~a2).sum(),(~a1&a2).sum()))
for tag in ('G',):
    pa=pd.concat([D2[t][tag+'_pass']/n for t in 'ABC'],axis=1); f=pd.concat([D2[t][tag+'_fail'] for t in 'ABC'],axis=1); p1=pd.concat([D2[t][tag+'_p1']/n for t in 'ABC'],axis=1)
    P(' 2S modo G: media completate A/B/C %.3f/%.3f/%.3f | fase1 passata %.3f/%.3f/%.3f | fallite %.2f/%.2f/%.2f'%(tuple(pa.mean())+tuple(p1.mean())+tuple(f.mean())))
pa=pd.concat([D1[t]['TC_pass']/n for t in 'ABC'],axis=1); f=pd.concat([D1[t]['TC_fail'] for t in 'ABC'],axis=1)
P(' 1S TC     : media completate A/B/C %.3f/%.3f/%.3f | fallite %.2f/%.2f/%.2f'%(tuple(pa.mean())+tuple(f.mean())))
R=[('R1 Lory P+DowCla P+DowMax M+Tommy A 1,3/0,9','Lory:PROP+DowCla:PROP+DowMax:MEDIO+Tommy:ALTO|1.3|0.9'),
 ('R2 Lory P+DowCla P+Tommy A+Jack P 1,3/0,9','Lory:PROP+DowCla:PROP+Tommy:ALTO+Jack:PROP|1.3|0.9'),
 ('R3 Lory P+DowCla P+Tommy M+Jack M+Artu P 0,9/0','Lory:PROP+DowCla:PROP+Tommy:MEDIO+Jack:MEDIO+Artu:PROP|0.9|0.0'),
 ('R4 Lory P+DowCla P+Tommy M+Jack M 0,9/0,9','Lory:PROP+DowCla:PROP+Tommy:MEDIO+Jack:MEDIO|0.9|0.9'),
 ('Migliore 1S Lory P+Tommy A+Yen P+Jack M 0/0,9','Lory:PROP+Tommy:ALTO+YenZoe:PROP+Jack:MEDIO|0.0|0.9')]
P('\n=== combinazioni di riferimento (su %d partenze): passate/non finite/fallite, mediana giorni (p90). 1S = TC; 2S = modo G, fase 1 passata in X'%n)
for nm,k in R:
    for t in 'ABC':
        if k in D2[t].index and k in D1[t].index:
            r=D1[t].loc[k]; q=D2[t].loc[k]
            P(' %-50s %s 1S %2d/%2d/%2d med %5s | 2S %2d/%2d/%2d med %5s p90 %5s (fase1 passata %d, med %s)'%(nm,t,r.TC_pass,r.TC_open,r.TC_fail,r.TC_med if r.TC_pass else '-',q.G_pass,q.G_open,q.G_fail,q.G_med if q.G_pass else '-',q.G_p90 if q.G_pass else '-',q.G_p1,q.G_p1med))
        else: P(nm,t,'non presente')
for cap,ddcap in ((2.5,99),(2.0,5.0)):
    c2=D2['C']; c1=D1['C']; ok=a2&(c2.wl<=cap)&(c2.dd<=ddcap); ok1=a1&(c1.wl<=cap)&(c1.dd<=ddcap)
    P('\n=== cap giorno peggiore <= %.1f%%, DD chiuso <= %s%%: ammesse 2S %d | 1S %d'%(cap,ddcap,ok.sum(),ok1.sum()))
    t=c2[ok].copy(); t['comp']=t.G_pass/n; t=t.sort_values(['comp','G_med'],ascending=[False,True])
    for k,r in t.head(8).iterrows(): P('  2S %-78s EA %d completate C %.0f%% B %.0f%% giorni C %s (p90 %s) B %s | fase1 med %s | gs med %s | giorno peggiore %.2f%% DD %.1f%%'%(k,r.nea,100*r.comp,100*D2['B'].loc[k,'G_pass']/n,r.G_med,r.G_p90,D2['B'].loc[k,'G_med'],r.G_p1med,r.gs_med,r.wl,r.dd))
    u=c1[ok1].copy(); u['comp']=u.TC_pass/n; u=u.sort_values(['comp','TC_med'],ascending=[False,True])
    for k,r in u.head(3).iterrows(): P('  1S %-78s EA %d completate C %.0f%% giorni C %s (p90 %s) giorno peggiore %.2f%% DD %.1f%%'%(k,r.nea,100*r.comp,r.TC_med,r.TC_p90,r.wl,r.dd))
    # stesso insieme di combinazioni ammesse in entrambe: rapporto giorni
    both=ok&ok1
    if both.sum():
        d2=c2.loc[both,'G_med']; d1=c1.loc[both,'TC_med']; P('  combinazioni ammesse in ENTRAMBE: %d | rapporto mediano giorni 2S/1S (C) %.2f (quartili %.2f-%.2f)'%(both.sum(),(d2/d1).median(),(d2/d1).quantile(.25),(d2/d1).quantile(.75)))
# top 300 (cap 2,5)
c2=D2['C']; tt=c2[a2&(c2.wl<=2.5)].copy(); tt['comp']=tt.G_pass/n; tt=tt.sort_values(['comp','G_med'],ascending=[False,True]).head(300)
tt[['nea','G_pass','G_open','G_fail','G_med','G_p90','G_p1med','gs_med','wl','dd']].to_csv('/home/user/GITHUB/report/CONFRONTO_1STEP_2STEP_%s_TOP300_2026-12-27.csv'%WIN.upper())
open('/home/user/GITHUB/report/CONFRONTO_1STEP_2STEP_%s_OUTPUT_2026-12-27.txt'%WIN.upper(),'w').write('\n'.join(out))
