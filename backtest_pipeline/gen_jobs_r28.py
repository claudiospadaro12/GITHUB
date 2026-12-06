#!/usr/bin/env python3
"""R28: YenZoe MEDIO con chiusura del venerdi 19:30 e 21:30 (BCM) x W1 2013-19 e W2 2020-26, 1 minuto, deposito 80000 = 4 passate."""
Z = 'UBS_R28_SET.zip'; rows = []
for tag in ('F19', 'F21'):
    for w, (a, b) in (('W1', ('2013', '2020.01.01')), ('W2', ('2020', '2026.11.01'))):
        job = '%s%s' % (tag, w); rows.append(';'.join((job, Z, 'YenZoe_MEDIO_%s.set' % tag, 'USDJPY', 'D1', a, b, 'R28_' + job[:-2], '', '1')))
with open('../report/UBS_NOTTE/JOBS_R28.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
