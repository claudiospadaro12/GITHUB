#!/usr/bin/env python3
"""R63: ScalpTommy v2 (StartLots 3,9 / 7,8 / 13,0) nel tester, deposito 80000. 4 set x 3 finestre = 12 passate (stesse finestre di R62)."""
Z = 'UBS_R63_SET.zip'; rows = []
for j in ('PROP_F', 'MEDIO_F', 'ALTO_F', 'MEDIO_F21'):
    t = j.replace('_', '')
    for w, sym, anno, fine, mod in (('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')):
        rows.append(';'.join((t + w, Z, 'ScalpTommy_%s.set' % j, sym, 'H1', anno, fine, 'R63_' + j, '', mod)))
with open('../report/UBS_NOTTE/JOBS_R63.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
