#!/usr/bin/env python3
"""R121: DAX ORB Master (DAX_M15_a, _c, _f) x 2 versioni di orologio (A = -1 h con ora solare USA, B = -2 h con ora legale USA)
x 3 finestre = 18 passate a 1 minuto, deposito 80000, lotto 0,1:
  L = DAXD_T (storico Dukascopy 2019-2025), Y = DAXD14_T (2014), C = D30EUR_T nativo BCM 2024-2025 (controllo di validita del feed)."""
SETS = ['DAXa', 'DAXc', 'DAXf']
rows = []
for k in SETS:
    for v in ('A', 'B'):
        f = '%s_%s.set' % (k, v)
        rows.append(';'.join((k + v + 'L', 'UBS_R121_SET.zip', f, 'DAXD_T', 'M15', '2019', '2025.12.31', 'R121_' + k + v + '_L', '', '1')))
        rows.append(';'.join((k + v + 'Y', 'UBS_R121_SET.zip', f, 'DAXD14_T', 'M15', '2014', '2014.12.31', 'R121_' + k + v + '_Y', '', '1')))
        rows.append(';'.join((k + v + 'C', 'UBS_R121_SET.zip', f, 'D30EUR_T', 'M15', '2024', '2025.12.31', 'R121_' + k + v + '_C', '', '1')))
with open('../report/UBS_NOTTE/JOBS_R121.csv', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); fh.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
