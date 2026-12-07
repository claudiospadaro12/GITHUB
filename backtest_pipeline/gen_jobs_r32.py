#!/usr/bin/env python3
"""R32: set NOSTRI di nas100_H1_L (provvisorio 'Nas100L', USTEC H1) nel tester. W (1 minuto 2024.01.01-2026.11.13 sul clone NASUSD_T, deposito 80000): PROP_F, MEDIO_F, ALTO_F (hard SL + chiusura venerdi 20:30),
MEDIO_H (solo hard SL) e MEDIO_F21 (venerdi 21:30, versione FTMO letta cosi com'e) = 5 passate. T (TICK reali 2025.01.01-2026.11.13): MEDIO_H e MEDIO_F = 2 passate. 7 in tutto.
Controlli = R31 (N0W 198 op PF 1,64; N0T 171 op PF 1,25 a 0,1 lotti), non rifatti."""
Z = 'UBS_R32_SET.zip'
rows = []
def add(job, f, anno, fine, mod): rows.append(';'.join((job, Z, f, 'NASUSD_T', 'H1', anno, fine, 'R32_' + job[:-1], '', mod)))
for s in ('PROP_F', 'MEDIO_F', 'ALTO_F', 'MEDIO_H', 'MEDIO_F21'):
    add('%sW' % s.replace('_', ''), 'Nas100L_%s.set' % s, '2024', '2026.11.13', '1')
for s in ('MEDIO_H', 'MEDIO_F'):
    add('%sT' % s.replace('_', ''), 'Nas100L_%s.set' % s, '2025', '2026.11.13', '4')
with open('../report/UBS_NOTTE/JOBS_R32.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
