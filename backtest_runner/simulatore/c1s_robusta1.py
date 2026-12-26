import pandas as pd,numpy as np
def load(p):
    r=pd.read_csv(p,usecols=['ubs','zoe','artu','worst_loss','maxdd_close','G_pass','G_fail','G_n','G_med','G_p90','GAP_pass','GAP_fail','GAP_n','NOG_pass','NOG_fail','NOG_n','gs_med','pass_all','fail_all','n_all']); r['ubs']=r.ubs.fillna('')
    r['nleg']=r.ubs.apply(lambda s:0 if s=='' else s.count('+')+1); r['nea']=r.nleg+(r.zoe>0).astype(int)+(r.artu>0).astype(int)
    f=lambda t:(r[t+'_fail']==0)&(r[t+'_pass']==r[t+'_n'])
    r['adm']=f('G')&f('GAP')&f('NOG')&(r.gs_med<=0.05*r.G_med*5/7)&(r.fail_all==0)
    r['wl']=r.worst_loss/800; r['dd']=r.maxdd_close/800; r['k']=r.ubs+'|'+r.zoe.astype(str)+'|'+r.artu.astype(str); return r.set_index('k')
A=load('res.csv'); B=load('res_B.csv'); C=load('res_C.csv')
ok=A.adm&B.adm&C.adm&(C.nea<=6)&(C.wl<=2.0)&(C.dd<=5.0)
print('filtro1+2 (+max6EA):',ok.sum())
cand=C[ok]
def loo(row):
    legs=row.ubs.split('+') if row.ubs else []
    if len(legs)<2: return True   # nessuna gamba UBS da togliere / una sola: ridotta = solo own (verificata a parte)
    for i in range(len(legs)):
        sub='+'.join(legs[:i]+legs[i+1:]); k=sub+'|'+str(row.zoe)+'|'+str(row.artu)
        if k not in C.index: return False
        x=C.loc[k]
        if x.G_fail>0 or x.G_pass<0.9*x.G_n or x.fail_all>0: return False
    return True
cand=cand[cand.apply(loo,axis=1)]
print('filtro3 (LOO):',len(cand))
cand=cand.sort_values(['G_med','G_p90']); print(cand.head(15)[['nea','G_med','G_p90','wl','dd']])
cand.head(300).to_csv('short.csv')
