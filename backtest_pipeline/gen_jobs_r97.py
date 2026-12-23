#!/usr/bin/env python3
"""R97: 7 set ORB Master x 2 versioni di orologio (A = -1 h, B = -2 h) x (1 minuto 2024.01.01-2026.11.13 + tick reali 2025.01.01-2026.11.13) = 28 passate. Deposito 80000, lotto 0,1 (come R30)."""
SETS = [('DAXf', 'D30EUR_T'), ('US5a', 'SPXUSD_T'), ('US5d', 'SPXUSD_T'), ('UTEg', 'NASUSD_T'), ('US3c', 'U30USD_T'), ('US3f', 'U30USD_T'), ('US3h', 'U30USD_T')]
rows = []
for k, sym in SETS:
    for v in ('A', 'B'):
        f = '%s_%s.set' % (k, v)
        rows.append(';'.join((k + v + 'M', 'UBS_R97_SET.zip', f, sym, 'M15', '2024', '2026.11.13', 'R97_' + k + v, '', '1')))
        rows.append(';'.join((k + v + 'T', 'UBS_R97_SET.zip', f, sym, 'M15', '2025', '2026.11.13', 'R97_' + k + v + '_T', '', '4')))
with open('../report/UBS_NOTTE/JOBS_R97.csv', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); fh.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
