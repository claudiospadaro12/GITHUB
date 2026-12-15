#!/usr/bin/env python3
"""R65: 13 set Tesla (volatility breakout / S-R di Wim, community BK e Till) cosi come consegnati su TSLAD_T (storico Dukascopy 2017-2026, prezzi aggiustati per gli split).
3 finestre a 1 minuto: PRE 2017.01.01-2021.01.01 (prezzo 12-230, informativa), A 2021.01.01-2024.01.01, B 2024.01.01-2026.12.14 (cancelli). 13 x 3 = 39 passate. Zip: UBS_R65_SET.zip."""
SETS = [('BKA', '9637008_BK_TSLA_A_1H.set', 'H1'), ('BKB', '9637009_BK_TSLA_B_1H.set', 'H1'),
        ('BKC', '9637010_BK_TSLA_C_1H.set', 'H1'), ('BKD', '9637011_BK_TSLA_D_1H.set', 'H1'),
        ('V01', '9637026_Till_UBS-TSLA.NAS-H1-TSV01.set', 'H1'), ('V02', '9637027_Till_UBS-TSLA.NAS-H1-TSV02.set', 'H1'),
        ('V07', '9637028_Till_UBS-TSLA.NAS-H1-TSV07.set', 'H1'), ('V08', '9637029_Till_UBS-TSLA.NAS-H1-TSV08.set', 'H1'),
        ('V09', '9637030_Till_UBS-TSLA.NAS-H1-TSV09.set', 'H1'), ('V12', '9637031_Till_UBS-TSLA.NAS-H1-TSV12.set', 'H1'),
        ('SH4', '9637012_BK_TSLA_SR_H4.set', 'H4'), ('SD1', '9637013_BK_TSLA_SR_D1.set', 'D1'),
        ('VM1', '9637015_BK_TSLA_VOL_M15.set', 'M15')]
WIN = [('P', '2017', '2021.01.01'), ('A', '2021', '2024.01.01'), ('B', '2024', '2026.12.14')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for k, fn, tf in SETS:
    for w, anno, fine in WIN:
        out.append(';'.join((k + w, 'UBS_R65_SET.zip', fn, 'TSLAD_T', tf, anno, fine, 'R65_' + k, 'StartLots=10:d', '1')))
open('../report/UBS_NOTTE/JOBS_R65.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
