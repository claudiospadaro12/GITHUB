#!/usr/bin/env python3
"""R72: i 3 EA Tesla (MEDIO, cosi come consegnati: UBS_R67_SET.zip) su cloni di TSLAD_T con spread PROPORZIONALE 0,0825% e 0,1216% del prezzo (TSLAS83_T, TSLAS122_T): 3 EA x A/B x S/I x 2 spread = 24 passate, piu 3 controlli PROP su TSLA13_T (spread fisso 13, finestra A, versione S) che devono riprodurre R67 = 27 passate."""
import os
FAM=[('KIR','KiraTsla','H1'),('ART','ArtuTsla','H1'),('JAC','JackTsla','H4')]
ZIPN='UBS_R67_SET.zip'
WIN=[('A','2021','2024.01.01'),('B','2024','2026.12.14')]
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for c,n,tf in FAM:
    for sp in ('83','122'):
        for w,anno,fine in WIN:
            for ver in 'SI':
                out.append(';'.join((c+'M'+sp+w+ver,ZIPN,'%s_MEDIO_%s.set'%(n,ver),'TSLAS%s_T'%sp,tf,anno,fine,'R72_'+n+'_'+sp,'','1')))
    out.append(';'.join((c+'P13AS',ZIPN,'%s_PROP_S.set'%n,'TSLA13_T',tf,'2021','2024.01.01','R72_'+n+'_13','','1')))
d=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d,'../report/UBS_NOTTE/JOBS_R72.csv'),'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(out)-1,'job')
