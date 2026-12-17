#!/usr/bin/env python3
"""R75: 4 set ORB Master x 2 versioni di orologio (A = -1 h, B = -2 h) x (1 minuto 2024.01.01-2026.11.13 + tick reali 2025.01.01-2026.11.13) = 16 passate. Deposito 80000, lotto 0,1 (come R30)."""
SETS = [('DAXa', 'D30EUR_T'), ('DAXc', 'D30EUR_T'), ('US5c', 'SPXUSD_T'), ('UTEa', 'NASUSD_T')]
rows = []
for k, sym in SETS:
    for v in ('A', 'B'):
        f = '%s_%s.set' % (k, v)
        rows.append(';'.join((k + v + 'M', 'UBS_R75_SET.zip', f, sym, 'M15', '2024', '2026.11.13', 'R75_' + k + v, '', '1')))
        rows.append(';'.join((k + v + 'T', 'UBS_R75_SET.zip', f, sym, 'M15', '2025', '2026.11.13', 'R75_' + k + v + '_T', '', '4')))
with open('../report/UBS_NOTTE/JOBS_R75.csv', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); fh.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
