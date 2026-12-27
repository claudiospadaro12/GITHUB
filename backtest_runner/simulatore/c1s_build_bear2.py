import sys,os,numpy as np,pandas as pd
SP='/tmp/claude-0/s/543974571352/scratchpad'
sys.argv=['x',SP,'/dev/null']
src=open('/home/user/GITHUB/backtest_runner/simulatore/worstday_flotta_fase3.py').read().split('COMBI=[')[0]
sys.path.insert(0,'/tmp/claude-0/stubs')
SL_B={'US100':(1.275,0.797),'US30':(0.0,1.198),'oro':(1.95,0.32),'TSLA':(0.03,0.01),'JPY':(0.03,0.002)}
SL_C={'US100':(2.605,2.492),'US30':(1.184,1.7),'oro':(4.286,0.745),'TSLA':(0.06,0.02),'JPY':(0.06,0.004)}
TAG=os.environ['TAG']; ZERO={k:(0.0,0.0) for k in SL_B}
SLM={'A':ZERO,'B':SL_B,'C':SL_C}[TAG]
CLS={'Lory':'US100','Nas':'US100','DowCla':'US30','DowMax':'US30','Tommy':'US30','Emily':'oro','Stefy':'oro','YenZoe':'JPY','Jack':'TSLA','Artu':'TSLA'}
def rep(a,b):
    global src
    assert a in src,a[:60]; src=src.replace(a,b)
rep("real[j]+=float(x.netto)","si_,so_=SLM[CLS[CURNM]]; cs=k*(si_+so_)*x.vol*((100000.0/C[e]) if kind=='jpy' else 1.0)*scale\n        real[j]+=float(x.netto)*scale-cs\n        if j>e: fl[e:j]-=cs")
rep("return pd.Series((np.cumsum(real)+fl)*scale,index=idx),ok,n","return pd.Series((np.cumsum(real)+fl),index=idx),ok,n")
rep("fl[e]+=f((C[e]","fl[e]+=scale*f((C[e]"); rep("fl[e+1:j]+=f(","fl[e+1:j]+=scale*f(")
rep("E[nm],ok,n=leg(","global CURNM; CURNM=nm; E[nm],ok,n=leg(")
rep("W_START=pd.Timestamp('2024-09-26')","W_START=pd.Timestamp('2021-10-01')")
rep("Mn=rd(S+'nas/ABTG_M1_NASUSD_T_*.csv'); Md=rd(S+'fl/ABTG_M1_US30F_T_202[456].csv')","Mn=rd(S+'nasf/ABTG_M1_NASUSD_F_T_202[12].csv'); Md=rd(S+'fl/ABTG_M1_US30F_T_202[12].csv')")
rep("Mj=rd(S+'fl/x/ABTG_M1_USDJPY_202[456].csv'); Ms=rd(S+'fl/x/ABTG_M1_TSLAD_T_202[456].csv')","Mj=rd(S+'fl/x/ABTG_M1_USDJPY_202[12].csv'); Ms=rd(S+'fl/x/ABTG_M1_TSLAD_T_202[12].csv')")
rep("g=rd(S+'oro/x/XAU_M1_202[456].csv'); g=g[g.index>=pd.Timestamp('2024-09-01')]","g=rd(S+'oro/x/XAU_M1_202[12].csv'); g=g[g.index>=pd.Timestamp('2021-09-01')]")
rep("    add('Lory',Mn,tr('r103/UBSR103_%sFW_M1_80000_2024/**/report/*.htm'%p),'pts',0.01,0.2)\n","    add('Lory',Mn,pd.concat([tr('r106/x/UBSR106_LD20_M1_80000_2020/**/report/*.htm'),tr('r106/x/UBSR106_LD22_M1_80000_2022/**/report/*.htm')]).reset_index(drop=True),'pts',0.01,0.2)\n")
rep("    add('Nas',Mn,tr('r33/UBSR33_%sFW_M1_80000_2024/**/report/*.htm'%p),'pts',0.01,0.2)\n","    add('Nas',Mn,pd.concat([tr('al2/p9/R44/UBSR44_%s2020_M1_80000_2020/**/report/*.htm'%p),tr('al2/p9/R44/UBSR44_%s2022_M1_80000_2022/**/report/*.htm'%p)]).reset_index(drop=True),'pts',0.01,0.2)\n")
rep("r95/UBSR95_%sFW2_M1_80000_2024","r95/UBSR95_%sFW1_M1_80000_2020"); rep("r63/UBSR63_%sFW2_M1_80000_2024","r63/UBSR63_%sFW1_M1_80000_2020")
rep("tr('r67x/x/UBSR67_%sPB%s_M1_80000_2024/**/report/*.htm'%(e,ver))","tr('r67x/x/UBSR67_%sPA%s_M1_80000_2021/**/report/*.htm'%(e,ver))")
rep("tr('r68z/UBSR68_%s%sB%s_M1_80000_2024/**/report/*.htm'%(e,{'MEDIO':'M','ALTO':'H'}[prof],ver))","tr('r68z/UBSR68_%s%sA%s_M1_80000_2021/**/report/*.htm'%(e,{'MEDIO':'M','ALTO':'H'}[prof],ver))")
exec(src)
Ps={}; u=None
LSC={'PROP':0.5,'MEDIO':1.0,'ALTO':1.656}
for p in ('PROP','MEDIO','ALTO'):
    E,G0=build(p,{'Lory':LSC[p]}); Ps[p]=E; print(p,{k:'%d/%d'%v for k,v in G0.items()},flush=True)
    for nm in E: u=E[nm].index if u is None else u.union(E[nm].index)
off=np.array([2 if usdst(x.date()) else 1 for x in u]); ft=u+pd.to_timedelta(off,unit='h')
m=(ft>=pd.Timestamp('2021-10-01'))&(ft<pd.Timestamp('2023-01-01')); u=u[m]; ft=ft[m]
day=ft.normalize(); days,inv=np.unique(day,return_inverse=True)
out={'days':days.astype('datetime64[D]'),'inv':inv}
for p in Ps:
    for nm,s in Ps[p].items(): out['%s|%s'%(nm,p)]=s.reindex(u).ffill().fillna(0).values.astype('float64')
np.savez(SP+'/c3/bear2_%s.npz'%TAG,**out); print('ok',len(u),len(days))
