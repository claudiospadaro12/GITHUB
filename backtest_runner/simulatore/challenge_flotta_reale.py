"""Flotta reale FTMO 80k da START_BAL: moltiplicatore K del rischio e regola di ritirata. Uso: START_BAL=77452 python3 challenge_flotta_reale.py out.csv"""
import os,sys
os.environ.setdefault('START_BAL','77452')
src=open('/home/user/GITHUB/backtest_runner/simulatore/challenge_3nuovi.py').read()
head=src.split("OUTCSV=sys.argv[1]")[0]
def rep(a,b):
    global head
    assert head.count(a)==1,(head.count(a),a[:70]); head=head.replace(a,b)
rep("Bc=START; eq_prev=START; oz=0.0;","Bc=START; eq_prev=START; mfac=1.0; oz=0.0;")
rep("        if n_>CAP: return 'timeout',dy,mx,mdd\n","        if n_>CAP: return 'timeout',dy,mx,mdd\n        if RET_LO>0:\n            if eq_prev<=RET_LO: mfac=RET_F\n            elif eq_prev>=RET_HI: mfac=1.0\n")
rep("oz=Bc*rz/100.0/t['risk']","oz=Bc*rz*mfac/100.0/t['risk']")
rep("rk=Bc*ra/100.0","rk=Bc*ra*mfac/100.0")
rep("gsz[k]=Bc*rg/100.0","gsz[k]=Bc*rg*mfac/100.0")
rep("isz[k]=Bc*ri/100.0","isz[k]=Bc*ri*mfac/100.0")
rep("xmin+=em_; xend+=fe_; xp+=rl_","xmin+=em_*mfac; xend+=fe_*mfac; xp+=rl_*mfac")
head=head.replace("print('GBPUSD_H op'","pass #print('GBPUSD_H op'",1) if False else head
exec(head,globals())
import numpy as np,pandas as pd
RET_LO=0.0; RET_HI=0.0; RET_F=0.5
GUARD_D=0.047; GUARD_T=0.095; GUARD_GAP=0.99; GUARD_OV=0.0
B0=80000.0
START=float(os.environ['START_BAL'])
NAMES_B=['GoldenEmily:MEDIO','YenZoe:MEDIO','DowNostro:MEDIO','StefyGold:PROP']
NAMES_A=NAMES_B+['NasLory:MEDIO']
SBA=[str(x.date()) for x in pd.date_range('2024-10-07','2025-06-30',freq='W-MON')]
b1=(0.5,0.9,0.5,0.15)
RES=[]
for fl,names,starts in (('A con NasLory',NAMES_A,SBA),('B senza NasLory',NAMES_B,SB)):
    for K in (1.0,1.15,1.25,1.5):
        KK=K; XD=build_xd(names)
        for lab,lo in (('nessuna',0.0),('R76',76000.0),('R75',75000.0)):
            RET_LO=lo; RET_HI=START; NK[0]=0
            a=run(starts,*[round(x*K,4) for x in b1]); a.update(flotta=fl,K=K,ritirata=lab,chiusure_guardiano=NK[0]); RES.append(a); print(a,flush=True)
            pd.DataFrame(RES).to_csv(sys.argv[1],index=False)
