#!/usr/bin/env python3
"""R66: 10 set Tesla di R65 con chiusura giornaliera, 2 versioni (S = chiude 20:50 BCM, I = chiude 21:50 BCM) x 2 finestre (A 2021-2023, B 2024-2026.12.14) = 40 passate. Zip: UBS_R66_SET.zip."""
SETS = ['BKA', 'BKB', 'BKC', 'BKD', 'V02', 'V07', 'V09', 'V12', 'SH4', 'SD1']
TF = {'SH4': 'H4', 'SD1': 'D1'}
WIN = [('A', '2021', '2024.01.01'), ('B', '2024', '2026.12.14')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for k in SETS:
    for w, anno, fine in WIN:
        for ver in 'SI':
            out.append(';'.join((k + w + ver, 'UBS_R66_SET.zip', 'R66_%s_%s.set' % (k, ver), 'TSLAD_T', TF.get(k, 'H1'), anno, fine, 'R66_' + k, 'StartLots=10:d', '1')))
open('../report/UBS_NOTTE/JOBS_R66.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
