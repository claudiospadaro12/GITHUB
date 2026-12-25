#!/usr/bin/env python3
"""R107: 5 passate mancanti dell'allineamento per regime: LoryDaq MEDIO_F (R103) su NASUSD_F_T nelle stesse finestre di NasLory (R44/R86)."""
import os
Z='UBS_R103_SET.zip'
J=[('LK13','2013','2016.01.01','NASUSD_K55_T'),('LK16','2016','2017.01.01','NASUSD_K55_T'),('LK18','2018','2019.01.01','NASUSD_K35_T'),('LK20','2020','2022.01.01','NASUSD_K20_T'),('LK22','2022','2023.01.01','NASUSD_K15_T')]
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']+[';'.join((j,Z,'LoryDaq_MEDIO_F.set',sy,'H1',a,f,'R107_LoryDaq','','1')) for j,a,f,sy in J]
d=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d,'../report/UBS_NOTTE/JOBS_R107.csv'),'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(J),'job')
