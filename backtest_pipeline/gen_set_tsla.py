#!/usr/bin/env python3
"""Set nostri Tesla PROP/MEDIO/ALTO (v1 provvisorio, non provati nel tester con questi valori) dai set R66 provati.
Famiglie: KiraTsla = BK_TSLA D (R66_BKD, magic 995011-13), ArtùTsla = TSV07 (R66_V07, 995021-23), JackTsla = SR_H4 (R66_SH4, 995031-33).
Dal set R66 cambiano SOLO: magic, commento, StartLots 0.1 -> 10 (come l'override provato `StartLots=10:d`), MaxLots (= azioni fisse del profilo),
chiusura giornaliera (FTMO: tutti i giorni 22:50 server = 15:50 New York tutto l'anno; BCM prova: S 20:50 ora legale USA / I 21:50), ForceSymbol TSLA per FTMO.
Azioni = 99 x obiettivo DD (3/6/10% di 80.000) / DD equity massimo a 99 azioni nelle passate R66 (BKD 3491, V07 4425, SH4 3076 USD).
Uso: python3 -I gen_set_tsla.py <dir_set_r66> <out_dir>"""
import sys,os,re
src,out=sys.argv[1:3]
FAM=[('KiraTsla','ArtuTsla_x','BKD',995011,'KiraTsla',3491.0),('ArtuTsla','','V07',995021,'ArtùTsla',4425.0),('JackTsla','','SH4',995031,'JackTsla',3076.0)]
FAM[1]=('ArtuTsla','','V07',995021,'ArtùTsla',4425.0)
PROF=[('PROP',2400.0),('MEDIO',4800.0),('ALTO',8000.0)]
def rd(p): return open(p,'rb').read().decode('utf-16','replace').replace('\r','').split('\n')
def wr(p,L):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(b'\xff\xfe'+'\r\n'.join(L).encode('utf-16-le'))
def setv(L,key,val):
    n=0
    for i,l in enumerate(L):
        if l.startswith(key+'='):
            rest=l.split('=',1)[1]; tail='||'+rest.split('||',1)[1] if '||' in rest else ''
            L[i]='%s=%s%s'%(key,val,tail); n+=1
    assert n==1,(key,n)
rows=[]
for fn,_,k,mg,com,dd in FAM:
    for pi,(pn,tgt) in enumerate(PROF):
        sh=max(1,round(99*tgt/dd)); rows.append((fn,pn,sh))
        for ver,end,dest in (('S','20:50','BCM_PROVA'),('I','21:50','BCM_PROVA'),('F','22:50','FTMO')):
            L=rd(os.path.join(src,'R66_%s_%s.set'%(k,'S' if ver in 'SF' else 'I')))
            setv(L,'EA_MagicNumber',mg+pi); setv(L,'EA_Comment','%s %s'%(com,pn))
            setv(L,'StartLots','10'); setv(L,'MaxLots',sh); setv(L,'Risk','0')
            for d in ('Monday','Tuesday','Wednesday','Thursday','Friday'): setv(L,d+'End',end)
            if ver=='F': setv(L,'ForceSymbol','TSLA')
            name='%s_%s%s.set'%(fn,pn,'' if ver=='F' else '_'+ver)
            wr(os.path.join(out,dest,name),L)
for r in rows: print(r)
