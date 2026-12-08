#!/usr/bin/env python3
"""R37: 8 set oro utilizzabili di R34A (set NOSTRI PROP/MEDIO/ALTO v1) nel tester, XAUUSD, deposito 80000: per set PROP/MEDIO/ALTO x (A 2013-2015, B 2020-2026.11 a 1 minuto) = 6,
MEDIO_H (solo hard SL, senza venerdi) x (A, B) = 2, MEDIO a tick reali 2025-2026.11 = 1: 9 passate per set, 72 in tutto."""
Z = 'UBS_R37_SET.zip'
SETS = [('ArtuGolden', 'D1'), ('GoldNewC', 'D1'), ('StefyGold', 'H1'), ('LiveportD', 'D1'), ('MaxGold', 'H1'), ('ClauOro', 'D1'), ('GoldReap05', 'H1'), ('DtpMain', 'D1')]
rows = []
for i, (n, tf) in enumerate(SETS, 1):
    for p in ('PROP', 'MEDIO', 'ALTO'):
        for w, anno, fine in (('A', '2013', '2016.01.01'), ('B', '2020', '2026.11.01')):
            rows.append(';'.join(('S%d%s%s' % (i, p[:1], w), Z, '%s_%s.set' % (n, p), 'XAUUSD', tf, anno, fine, 'R37_%s_%s' % (n, p), '', '1')))
    for w, anno, fine in (('A', '2013', '2016.01.01'), ('B', '2020', '2026.11.01')):
        rows.append(';'.join(('S%dHH%s' % (i, w), Z, 'TEST_%s_MEDIO_H.set' % n, 'XAUUSD', tf, anno, fine, 'R37_%s_MEDIOH' % n, '', '1')))
    rows.append(';'.join(('S%dMT' % i, Z, '%s_MEDIO.set' % n, 'XAUUSD', tf, '2025', '2026.11.13', 'R37_%s_MEDIO' % n, '', '4')))
assert len(rows) == 72 and len(set(r.split(';')[0] for r in rows)) == 72
with open('../report/UBS_NOTTE/JOBS_R37.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
