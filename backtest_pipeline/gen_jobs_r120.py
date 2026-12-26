#!/usr/bin/env python3
"""R120: corse CONTINUE 2020-01-01 -> 2026-11-01 a 1 minuto di 9 set MEDIO di Wim/community gia' provati (lotti dei set nostri), deposito 80000, per le simulazioni iFunds fase 2."""
Z='UBS_R120_SET.zip'; UBS='Ultimate_Breakout_EA_WSC_V9.5.ex5'; FINE='2026.11.01'
R=[('GR','ReapKiraGold_MEDIO.set','XAUUSD','H1','STANDALONE','The Gold Reaper MT5.ex5'),
   ('PH','TommyPhantom_MEDIO.set','XAUUSD','H1','STANDALONE','The Gold Phantom.ex5'),
   ('GB','MaxBotOro_MEDIO.set','XAUUSD','D1','STANDALONE','Goldbot One MT5.ex5'),
   ('GP','GinoLeoPro_MEDIO.set','XAUUSD','D1','','%s'%UBS),('GU','GinoLeoRush_MEDIO.set','XAUUSD','D1','',UBS),
   ('DE','TEST_EuroNiky_MEDIO_H.set','EURUSD','D1','',UBS),('DJ','TEST_YenStefy_MEDIO_H.set','USDJPY','D1','',UBS),
   ('LX','LoryXau_MEDIO.set','XAUUSD','H1','',UBS),('EX','EmilyXau_MEDIO.set','XAUUSD','H1','',UBS)]
rows=[';'.join(('%sC'%sig,Z,fn,sym,tf,'2020',FINE,'R120_%s'%sig,imp,'1',ea)) for sig,fn,sym,tf,imp,ea in R]
assert len(rows)==9
open('../report/UBS_NOTTE/JOBS_R120.csv','w',encoding='utf-8',newline='\n').write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea\n'+'\n'.join(rows)+'\n')
print(len(rows),'passate')
