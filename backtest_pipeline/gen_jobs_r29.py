#!/usr/bin/env python3
"""R29: Dow nostro (V5 di g) nel tester. 8 passate a 1 minuto su US30F_T 2020-01..2026-11 (deposito 80000) + 2 a tick reali su U30USD_T 2025-01..2026-11-13."""
Z = 'UBS_R29_SET.zip'; rows = []
for j in ('CTRL', 'MEDIO_N', 'MEDIO_H60', 'MEDIO_H90', 'MEDIO_F0', 'MEDIO_F60', 'PROP_F60', 'ALTO_F60'):
    rows.append(';'.join((j.replace('_', ''), Z, 'DowNostro_%s.set' % j, 'US30F_T', 'M15', '2020', '2026.11.01', 'R29_' + j, '', '1')))
for j in ('CTRL', 'MEDIO_F60'):
    rows.append(';'.join((j.replace('_', '') + 'T', Z, 'DowNostro_%s.set' % j, 'U30USD_T', 'M15', '2025', '2026.11.13', 'R29_' + j + '_T', '', '4')))
with open('../report/UBS_NOTTE/JOBS_R29.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
