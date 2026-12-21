#!/usr/bin/env python3
import pickle,re,sys,collections,csv,itertools
import numpy as np, pandas as pd
d=pickle.load(open(sys.argv[1],'rb')); out=sys.argv[2]
J=pd.read_csv('report/UBS_NOTTE/JOBS_R77.csv',sep=';')
MUL=93.22
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>[-\d. ]+</td><td>([^<]*)</td>')
num=lambda x:float(x.replace(' ',''))
SC={'A':(0,0),'B':(1.95,0.32),'C':(4.286,0.745)}
GOLD=['GoldenCla','GoldenTommy','GoldenLory','GoldenNiky','GoldenMax','GoldenEmily','ArtuGolden','ZoeGoldie','StefyGold','GoldHarbor','MaxGold','ClauOro','GinoLeoPro','ReapKiraGold','MaxBotOro']
FAM={g:'K0xx' for g in GOLD[:6]}; FAM.update({g:'R37' for g in GOLD[6:12]}); FAM.update({'GinoLeoPro':'Gino','ReapKiraGold':'Reaper','MaxBotOro':'MaxBotOro'})
T=[]  # trades
for _,r in J.iterrows():
    nm=r['gruppo'].replace('R77_','')
    if nm not in GOLD: continue
    t=d.get(r['job'])
    if t is None: continue
    ins=[];outs=[]
    for m in row.finditer(t):
        ts,sym,ty,io,vol,c,sw,pp,cm=m.groups()
        (ins if io=='in' else outs).append((ts,float(vol),num(c)+num(sw)+num(pp),cm.strip(),num(c)+num(sw)))
    # pair by order (FIFO per direction not needed: net per out; slippage uses the in volume of same count)
    # open positions net = out profit; entry slippage cost per 'in' volume; exit sl cost per out volume
    for ts,vol,net,cm,_ in outs:
        T.append(dict(gamba=nm,anno=int(r['anno']),ts=ts,day=ts[:10],vol=vol,net=net,sl=cm.startswith('sl'),kind='out'))
    for ts,vol,net,cm,_ in ins:
        T.append(dict(gamba=nm,anno=int(r['anno']),ts=ts,day=ts[:10],vol=vol,net=0.0,sl=False,kind='in'))
T=pd.DataFrame(T)
for s,(e,x) in SC.items():
    T['cost_'+s]=np.where(T.kind=='in',T.vol*MUL*e,np.where(T.sl,T.vol*MUL*x,0.0))
    T['pl_'+s]=T.net-T['cost_'+s]
# per-day per gamba
def stats(df,s):
    day=df.groupby('day')['pl_'+s].sum().sort_index()
    cum=day.cumsum(); dd=(cum.cummax()-cum).max() if len(cum) else 0
    tr=df[df.kind=='out']
    gp=day[day>0].sum(); gl=-day[day<0].sum()
    return dict(net=day.sum(),dd=max(dd,0),worst=day.min() if len(day) else 0,n=len(tr),pf=(gp/gl if gl>0 else np.nan))
rows=[]
for gname in GOLD:
    for a in (2020,2025):
        df=T[(T.gamba==gname)&(T.anno==a)]
        tr=df[df.kind=='out']
        base=dict(gamba=gname,anno=a,avg_gain_A=(tr.net.mean() if len(tr) else 0),avg_cost_B=(df.cost_B.sum()/max(len(tr),1)))
        for s in 'ABC':
            st=stats(df,s); base.update({f'{k}_{s}':v for k,v in st.items()})
        rows.append(base)
R=pd.DataFrame(rows); R.to_csv(out+'_GAMBE.csv',sep=';',index=False,float_format='%.2f')
pd.set_option('display.width',250)
print(R[['gamba','anno','n_A','net_A','net_B','net_C','dd_B','worst_B','pf_B','avg_gain_A','avg_cost_B']].round(1).to_string(index=False))
# classifica
keep=[]; rank={}
for g in GOLD:
    x=R[R.gamba==g].set_index('anno')
    ok=(x.net_B>0).all()
    ratio=min(x.loc[a,'net_B']/max(x.loc[a,'dd_B'],1.0) for a in (2020,2025))
    rank[g]=ratio
    if ok: keep.append(g)
print('DA TENERE (netto B>0 in entrambi gli anni):',keep)
ks=sorted(keep,key=lambda g:-rank[g]); print('classifica',[(g,round(rank[g],2)) for g in ks])
# portafogli
def port(legs,label):
    res={}
    for a in (2020,2025):
        df=T[(T.gamba.isin(legs))&(T.anno==a)]
        for s in 'ABC':
            st=stats(df,s); res.update({f'{k}_{s}{a}':v for k,v in st.items()})
        # max posizioni simultanee
        ev=[]
        for _,r in T[(T.gamba.isin(legs))&(T.anno==a)&(T.kind!='')].iterrows(): ev.append((r.ts,1 if r.kind=='in' else -1))
        ev.sort(); c=0;mx=0
        for _,v in ev: c+=v; mx=max(mx,c)
        res[f'maxpos{a}']=mx
    res['label']=label; res['legs']=','.join(legs)
    return res
def pick(n):
    sel=[];fam=set()
    for g in ks:
        if FAM[g] in fam: continue
        sel.append(g);fam.add(FAM[g])
        if len(sel)==n: break
    for g in ks:
        if len(sel)==n: break
        if g not in sel: sel.append(g)
    return sel
P=[port(GOLD,'tutte15')]
for n in (3,5,8): P.append(port(pick(n),f'top{n}'))
P.append(port(ks,'da_tenere'))
Pd=pd.DataFrame(P); Pd.to_csv(out+'_PORTAFOGLI.csv',sep=';',index=False,float_format='%.2f')
for p in P:
    print(p['label'],p['legs'])
    for a in (2020,2025):
        print(' ',a,'A net %.0f'%p[f'net_A{a}'],'B net %.0f dd %.0f worst %.0f n %d pf %.2f'%(p[f'net_B{a}'],p[f'dd_B{a}'],p[f'worst_B{a}'],p[f'n_B{a}'],p[f'pf_B{a}']),'C net %.0f dd %.0f'%(p[f'net_C{a}'],p[f'dd_C{a}']),'maxpos',p[f'maxpos{a}'])
# correlazione giornaliera
D=T.groupby(['day','gamba'])['pl_A'].sum().unstack('gamba').fillna(0)
cor=D[GOLD].corr().values; iu=np.triu_indices(len(GOLD),1)
print('corr giornaliera mediana',np.median(cor[iu]).round(2),'media',cor[iu].mean().round(2))
pd.DataFrame(D[GOLD].corr(),index=GOLD,columns=GOLD).to_csv(out+'_CORR.csv',sep=';',float_format='%.2f')
