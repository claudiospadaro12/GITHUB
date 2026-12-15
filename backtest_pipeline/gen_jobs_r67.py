#!/usr/bin/env python3
"""R67: set nostri Tesla PROP/MEDIO/ALTO (KiraTsla=BKD, ArtuTsla=V07, JackTsla=SH4) cosi come consegnati (BCM_PROVA, versioni S e I), 2 finestre a 1 minuto = 36 passate. Zip: UBS_R67_SET.zip (18 file). Nessun override di StartLots/MaxLots."""
import zipfile,os
FAM=[('KIR','KiraTsla','H1'),('ART','ArtuTsla','H1'),('JAC','JackTsla','H4')]
PR=[('P','PROP'),('M','MEDIO'),('H','ALTO')]
WIN=[('A','2021','2024.01.01'),('B','2024','2026.12.14')]
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for c,n,tf in FAM:
    for pc,pn in PR:
        for w,anno,fine in WIN:
            for ver in 'SI':
                out.append(';'.join((c+pc+w+ver,'UBS_R67_SET.zip','%s_%s_%s.set'%(n,pn,ver),'TSLAD_T',tf,anno,fine,'R67_'+n+'_'+pn,'','1')))
open('../report/UBS_NOTTE/JOBS_R67.csv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
src='../forward_demo/TSLA_SET_NOSTRI/BCM_PROVA'
with zipfile.ZipFile('../report/UBS_R67_SET.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(src)): z.write(os.path.join(src,f),f)
print(len(out)-1,'job')
