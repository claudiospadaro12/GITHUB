#!/usr/bin/env python3
"""R111: petrolio WTI su storico Dukascopy (USOILD_T, 2012-2026): crea report/UBS_R111_SET.zip (set byte-identici di R91 e R88)
e report/UBS_NOTTE/JOBS_R111.csv (6 set x 4 blocchi storici + 6 controlli sulla sovrapposizione con BCM)."""
import os, zipfile, hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
R91 = zipfile.ZipFile('report/UBS_R91_SET.zip'); R88 = zipfile.ZipFile('report/UBS_R88_SET.zip')
SETS = [('P19', R91, 'P19_ubs-xti-h1-c-fixedlotMOD02.set', 'H1'),
        ('P20', R91, 'P20_ubs-xti-h1-f-fixedMODH1.set', 'H1'),
        ('P21', R91, 'P21_ubs-xti-h1-g-MOD01-RISKlot.set', 'H1'),
        ('P24', R91, 'P24_1_.set', 'H1'),
        ('P35', R91, 'P35_XTIUSD_DAILY_n.set', 'D1'),
        ('X2',  R88, 'XTI_H2_XT207.set', 'H1')]
BLK = [('a', '2012', '2014.12.31', '2012.01.02'), ('b', '2015', '2017.12.31', '2015.01.01'),
       ('c', '2018', '2020.12.31', '2018.01.01'), ('d', '2021', '2024.08.31', '2021.01.01'),
       ('k', '2024', '2026.11.13', '2024.09.01')]
EA = 'Ultimate_Breakout_EA_WSC_V9.5.ex5'
rows = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea;deposito;da']
with zipfile.ZipFile('report/UBS_R111_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for tag, src, n, tf in SETS:
        b = src.read(n); z.writestr(n, b)
        print(n, hashlib.sha256(b).hexdigest()[:16].upper(), len(b))
        for blk, anno, fine, da in BLK:
            rows.append('%s%s;UBS_R111_SET.zip;%s;USOILD_T;%s;%s;%s;R111_%s;;1;%s;100000;%s' % (tag, blk, n, tf, anno, fine, tag, EA, da))
open('report/UBS_NOTTE/JOBS_R111.csv', 'w', newline='').write('\r\n'.join(rows) + '\r\n')
print(len(rows) - 1, 'passate')
