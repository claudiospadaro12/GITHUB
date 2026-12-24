#!/usr/bin/env python3
"""R105: AAPP07 con orologio corretto: 2 versioni (A -1 h ora solare USA, B -2 h ora legale USA) x 2 spread x 3 blocchi 2017-2026, 1 minuto = 12 passate."""
import os
Z = 'UBS_R105_SET.zip'
J = []
for sp, sym in (('5', 'AAPLS5_T'), ('10', 'AAPLS10_T')):
    for b, a, f in (('A', '2017', '2020.01.01'), ('B', '2020', '2023.01.01'), ('C', '2023', '2026.12.22')):
        for v in ('A', 'B'):
            J.append(('P%s%s%s' % (sp, b, v), 'AAPP07_%s.set' % v, sym, 'H1', a, f, 'R105_S%s_%s' % (sp, v)))
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod'] + [';'.join((j, Z, f, s, tf, a, fi, g, '', '1')) for j, f, s, tf, a, fi, g in J]
d = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d, '../report/UBS_NOTTE/JOBS_R105.csv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(J), 'job')
