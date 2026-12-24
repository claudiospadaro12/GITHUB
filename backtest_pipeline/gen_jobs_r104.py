#!/usr/bin/env python3
"""R104: AAPP07 (AAPL H1, set di Till/Wim) su AAPLS5_T e AAPLS10_T, 3 blocchi 2017-2026, 1 minuto = 6 passate."""
import os
Z='UBS_R104_SET.zip'
J=[]
for sp,sym in (('5','AAPLS5_T'),('10','AAPLS10_T')):
    for b,a,f in (('A','2017','2020.01.01'),('B','2020','2023.01.01'),('C','2023','2026.12.22')):
        J.append(('A%s%s'%(sp,b),'AAPP07.set',sym,'H1',a,f,'R104_S'+sp))
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']+[';'.join((j,Z,f,s,tf,a,fi,g,'','1')) for j,f,s,tf,a,fi,g in J]
d=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d,'../report/UBS_NOTTE/JOBS_R104.csv'),'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(J),'job')
