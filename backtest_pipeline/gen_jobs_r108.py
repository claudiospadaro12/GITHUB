#!/usr/bin/env python3
"""R108: BK_TSLA_VOL_D1ATR su TSLAS83_T (spread proporzionale 0,0825% = mediana FTMO 16/12), M15, 1 minuto, deposito 80000, 3 versioni (N come consegnato, S/I chiusura giornaliera) x 3 finestre (P 2017-2019, A 2020-2022, B 2023-2026.12.14) = 9 passate."""
import os
WIN = [('P', '2017', '2020.01.01'), ('A', '2020', '2023.01.01'), ('B', '2023', '2026.12.14')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for w, anno, fine in WIN:
    for ver in 'NSI':
        out.append(';'.join(('V%s%s' % (w, ver), 'UBS_R108_SET.zip', 'R108_VOLD1_%s.set' % ver, 'TSLAS83_T', 'M15', anno, fine, 'R108_VOLD1', 'StartLots=10:d', '1')))
d = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d, '../report/UBS_NOTTE/JOBS_R108.csv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
