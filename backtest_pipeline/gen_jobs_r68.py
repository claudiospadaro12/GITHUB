#!/usr/bin/env python3
"""R68: stessi set di R67 (zip UBS_R67_SET.zip, nessuna copia nuova) con TSLAD_T a volume massimo 10000: 24 passate MEDIO/ALTO (3 EA x 2 profili x A/B x S/I) + 3 controlli PROP (finestra A versione S) = 27 passate. Nessun override di StartLots/MaxLots."""
import zipfile,os
FAM=[('KIR','KiraTsla','H1'),('ART','ArtuTsla','H1'),('JAC','JackTsla','H4')]
PR=[('P','PROP'),('M','MEDIO'),('H','ALTO')]
ZIPN='UBS_R67_SET.zip'
WIN=[('A','2021','2024.01.01'),('B','2024','2026.12.14')]
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for c,n,tf in FAM:
    for pc,pn in PR:
        for w,anno,fine in WIN:
            for ver in 'SI':
                if pc=='P' and not (w=='A' and ver=='S'): continue   # PROP: solo 1 controllo per EA
                out.append(';'.join((c+pc+w+ver,ZIPN,'%s_%s_%s.set'%(n,pn,ver),'TSLAD_T',tf,anno,fine,'R68_'+n+'_'+pn,'','1')))
open('../report/UBS_NOTTE/JOBS_R68.csv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(out)-1,'job')
