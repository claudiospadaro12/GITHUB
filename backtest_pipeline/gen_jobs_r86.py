#!/usr/bin/env python3
"""R86: 11 passate mancanti dell'allineamento per regime (YenZoe 2008+2010, 3 Tesla 2018 S/I su TSLAS83_T, NasLory 2016, ZoeNikkey EXT 2021+2022)."""
import os
Z='UBS_R86_SET.zip'
J=[]
for a,f in (('2008','2009.01.01'),('2010','2011.01.01')):
    J.append(('YZ'+a[2:],'HangsanJPY_MEDIO_F.set','USDJPY','D1',a,f,'R86_YenZoe'))
for c,n,tf in (('KIR','KiraTsla','H1'),('ART','ArtuTsla','H1'),('JAC','JackTsla','H4')):
    for v in 'SI':
        J.append((c+'18'+v,'%s_MEDIO_%s.set'%(n,v),'TSLAS83_T',tf,'2018','2019.01.01','R86_'+n))
J.append(('NL16','NasLory_MEDIO.set','NASUSD_F_T','H1','2016','2017.01.01','R86_NasLory'))
for a,f in (('2021','2022.01.01'),('2022','2023.01.01')):
    J.append(('ZN'+a[2:],'ZoeNikkey_MEDIO.set','225JPY_EXT','H1',a,f,'R86_ZoeNikkey'))
out=['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']+[';'.join((j,Z,f,s,tf,a,fi,g,'','1')) for j,f,s,tf,a,fi,g in J]
d=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d,'../report/UBS_NOTTE/JOBS_R86.csv'),'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(J),'job')
