#!/usr/bin/env python3
"""R106: 5 passate mancanti dell'allineamento per regime: LoryDaq MEDIO_F (R103) su NASUSD_F_T nelle stesse finestre di NasLory (R44/R86)."""
import os
Z='UBS_R103_SET.zip'
J=[('LD13','2013','2016.01.01'),('LD16','2016','2017.01.01'),('LD18','2018','2019.01.01'),('LD20','2020','2022.01.01'),('LD22','2022','2023.01.01')]
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']+[';'.join((j,Z,'LoryDaq_MEDIO_F.set','NASUSD_F_T','H1',a,f,'R106_LoryDaq','','1')) for j,a,f in J]
d=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d,'../report/UBS_NOTTE/JOBS_R106.csv'),'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(J),'job')
