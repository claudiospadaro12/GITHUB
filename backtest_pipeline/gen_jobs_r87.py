#!/usr/bin/env python3
"""R87: Tesla 2018 (laterale) con stops level 0 su TSLAS83_T: 3 EA x versioni S e I = 6 passate."""
import os
Z='UBS_R86_SET.zip'
J=[]
for c,n,tf in (('KIR','KiraTsla','H1'),('ART','ArtuTsla','H1'),('JAC','JackTsla','H4')):
    for v in 'SI':
        J.append((c+'18'+v,'%s_MEDIO_%s.set'%(n,v),'TSLAS83_T',tf,'2018','2019.01.01','R87_'+n))
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']+[';'.join((j,Z,f,s,tf,a,fi,g,'','1')) for j,f,s,tf,a,fi,g in J]
d=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d,'../report/UBS_NOTTE/JOBS_R87.csv'),'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(J),'job')
