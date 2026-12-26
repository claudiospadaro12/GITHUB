import pandas as pd,numpy as np
exec(open('an4.py').read().split("A=load('res.csv')")[0])
R={t:load(f) for t,f in (('A','res.csv'),('B','res_B.csv'),('C','res_C.csv'))}
combos=[('Lory:PROP+DowCla:PROP+Tommy:MEDIO+Emily:MEDIO+YenZoe:MEDIO',0.9,0.0),
('Lory:PROP+DowCla:PROP+Tommy:MEDIO+YenZoe:PROP',0.9,0.9),
('Lory:PROP+DowCla:PROP+Tommy:MEDIO+Emily:MEDIO+YenZoe:MEDIO',1.3,0.0),
('Lory:PROP+DowCla:PROP+DowMax:MEDIO+Tommy:MEDIO',1.3,0.9),
('Lory:PROP+DowCla:PROP+Tommy:MEDIO+YenZoe:MEDIO',1.3,0.9),
('Lory:MEDIO+DowCla:PROP+Tommy:MEDIO+Emily:MEDIO+YenZoe:MEDIO',1.3,0.0),
('Nas:PROP+DowCla:MEDIO+Tommy:MEDIO+YenZoe:MEDIO',0.9,0.9),
('Lory:PROP+DowCla:PROP+Tommy:ALTO+Artu:PROP',1.3,0.9),
('Lory:PROP+Tommy:MEDIO+Jack:PROP+Artu:PROP',0.9,0.5),
('DowCla:PROP+Emily:PROP+YenZoe:PROP+Stefy:PROP',0.0,0.5),
('',1.3,0.9)]
rows=[]
for u,z,a in combos:
    k=u+'|'+str(z)+'|'+str(a); row={'combo':u or 'solo Zoe+Artu','zoe':z,'artu':a}
    for t in 'ABC':
        x=R[t][R[t].k==k].iloc[0]
        row[t]='%s (p90 %s) %d/%d%s'%( 'n/d' if np.isnan(x.G_med) else int(x.G_med),'n/d' if np.isnan(x.G_p90) else int(x.G_p90),x.G_pass,x.G_n,'' if x.adm else ' NON AMM.')
        row['wl'+t]=round(x.wl,2); row['dd'+t]=round(x.dd,2)
    rows.append(row)
T=pd.DataFrame(rows); pd.set_option('display.width',300); pd.set_option('display.max_colwidth',80)
print(T[['combo','zoe','artu','A','B','C','wlA','wlB','wlC','ddB','ddC']].to_string())
T.to_csv('tab_conf.csv',index=False)
for t in 'BC':
    a=R[t][R[t].adm]; print(t,'ammesse',len(a),'di',len(R[t]))
    for cap in (1.5,2.0,2.4):
        c=a[(a.wl<=cap)&(a.nea<=6)].sort_values(['G_med','dd'])
        n=c[~c.ubs.str.contains('Emily|Stefy|ALTO')]
        print(t,cap,len(c)); 
# salva top
out=[]
for t in 'BC':
    a=R[t][R[t].adm]
    for cap in (1.5,2.0,2.4):
        c=a[(a.wl<=cap)&(a.nea<=6)].sort_values(['G_med','dd']).head(40).copy(); c['scenario']=t; c['banda']=cap; out.append(c)
o=pd.concat(out)[['scenario','banda','ubs','zoe','artu','nea','G_med','G_p90','pass_all','n_all','wl','dd','pnl']]
o.columns=['scenario_slippage','banda_giorno_peggiore_pct','gambe_UBS','Zoe_pct','Artu_pct','n_EA','giorni_mediani','giorni_p90','partenze_passate_tutte','partenze_totali','giorno_peggiore_pct','DD_chiuso_max_pct','profitto_pct_80k']
o.to_csv('/home/user/GITHUB/report/CHALLENGE_1STEP_80K_SLIPPAGE_DATI_2026-12-26.csv',index=False)
# frazione fallite in C per gli ammessi A e B
for t in 'BC': print(t,'passano 100% senza fallite tra le ammesse A:', (R[t][R['A'].adm.values]).adm.mean())
