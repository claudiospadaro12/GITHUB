import pandas as pd,numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',100)
r=pd.read_csv('res.csv'); r['ubs']=r.ubs.fillna('')
r['nleg']=r.ubs.apply(lambda s:0 if s=='' else s.count('+')+1); r['own']=(r.zoe>0).astype(int)+(r.artu>0).astype(int); r['nea']=r.nleg+r.own
f=lambda t:(r[t+'_fail']==0)&(r[t+'_pass']==r[t+'_n'])
okG=f('G'); okGAP=f('GAP'); okN=f('NOG'); gs=r.gs_med<=0.05*r.G_med*5/7
own_ok=(r.zoe>0)|(r.artu>0)
print('G ok',okG.sum(),'GAP ok',okGAP.sum(),'riduzione',1-okGAP.sum()/okG.sum(),'adm',(okG&okGAP&okN&gs).sum())
print('senza vincolo own: ',(okG&okGAP&okN&gs).sum(),' con own',(okG&okGAP&okN&gs&own_ok).sum())
print('own-only admitted:',r[(r.nleg==0)&okG&okGAP&okN][['zoe','artu','G_med']].to_string())
adm=okG&okGAP&okN&gs&own_ok
a=r[adm].copy(); a['wl']=a.worst_loss/800; a['dd']=a.maxdd_close/800; a['pnl']=a.pnl_tot/800
gold={'Emily','Stefy'}; 
def comp(s):
    L=[x.split(':')[0] for x in s.split('+')] if s else []
    return sum(l in gold for l in L), sum(l not in gold for l in L)
a[['ng','nn']]=a.ubs.apply(lambda s:pd.Series(comp(s)))
a['alto']=a.ubs.str.contains('ALTO')
print('fastest 3 ALTO?',a.sort_values('G_med').head(3).alto.tolist(),' ammesse con ALTO',a.alto.mean())
print('ammesse con >=3 UBS',(a.nleg>=3).sum(),'; 6 EA',(a.nea>=6).sum())
div=a[(a.nn>=3)&(a.ng<=1)&(a.nea<=6)&(~a.alto)]
for cap in (1.5,2.0,2.4):
    print('\n--- DIVERSIFICATE (>=3 gambe non-oro UBS, <=1 gamba oro UBS, no ALTO, <=6 EA), giorno peggiore <=%.1f%%'%cap)
    b=div[div.wl<=cap].sort_values(['G_med','dd']); print(len(b)); print(b.head(5)[['ubs','zoe','artu','nea','G_med','G_p90','pass_all','n_all','wl','dd','pnl']].to_string())
print('\n--- ESEMPI con 2 EA nostri (Zoe+Artu) e giorno peggiore<=2%')
b=a[(a.zoe>0)&(a.artu>0)&(a.wl<=2.0)&(a.nea<=6)].sort_values('G_med'); print(b.head(5)[['ubs','zoe','artu','nea','G_med','G_p90','wl','dd']].to_string())
# distribuzione: mediane per numero di EA ecc
print(a[a.wl<=2.0].groupby('nea').G_med.agg(['count','min','median']))
a.to_csv('adm3.csv',index=False); div.to_csv('div.csv',index=False)
