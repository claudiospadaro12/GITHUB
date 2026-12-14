#!/usr/bin/env python3
"""R58: LoryXau (G50561) e EmilyXau (longterm_O) PROP/MEDIO/ALTO nel tester, XAUUSD H1, deposito 80000: per set PROP/MEDIO/ALTO x (A 2013-2015, B 2020-2026.11 a 1 minuto) = 6,
MEDIO_H (solo hard SL, senza venerdi) x (A, B) = 2, MEDIO a tick reali 2025-01..2026-11-13 = 1: 9 passate per set, 18 in tutto."""
Z = 'UBS_R58_SET.zip'
SETS = [('LoryXau', 'H1'), ('EmilyXau', 'H1')]
rows = []
for i, (n, tf) in enumerate(SETS, 1):
    for p in ('PROP', 'MEDIO', 'ALTO'):
        for w, anno, fine in (('A', '2013', '2016.01.01'), ('B', '2020', '2026.11.01')):
            rows.append(';'.join(('S%d%s%s' % (i, p[:1], w), Z, '%s_%s.set' % (n, p), 'XAUUSD', tf, anno, fine, 'R58_%s_%s' % (n, p), '', '1')))
    for w, anno, fine in (('A', '2013', '2016.01.01'), ('B', '2020', '2026.11.01')):
        rows.append(';'.join(('S%dHH%s' % (i, w), Z, 'TEST_%s_MEDIO_H.set' % n, 'XAUUSD', tf, anno, fine, 'R58_%s_MEDIOH' % n, '', '1')))
    rows.append(';'.join(('S%dMT' % i, Z, '%s_MEDIO.set' % n, 'XAUUSD', tf, '2025', '2026.11.13', 'R58_%s_MEDIO' % n, '', '4')))
assert len(rows) == 18 and len(set(r.split(';')[0] for r in rows)) == 18
with open('../report/UBS_NOTTE/JOBS_R58.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
