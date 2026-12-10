#!/usr/bin/env python3
"""R45: set v2 (lotti corretti) di TommyPhantom (H1) e MaxBotOro (D1): 3 profili x 4 anni interi (2013, 2018, 2020, 2025) a 1 minuto = 24, piu MEDIO a tick reali 2025-01..2026-11 = 2; totale 26."""
Z = 'UBS_R45_SET.zip'
EAS = [('PX', 'The Gold Phantom.ex5', 'H1', 'TommyPhantom'), ('BX', 'Goldbot One MT5.ex5', 'D1', 'MaxBotOro')]
rows = []
for sig, ex5, tf, nome in EAS:
    for prof in ('PROP', 'MEDIO', 'ALTO'):
        for anno in (2013, 2018, 2020, 2025):
            rows.append(';'.join(('%s%s%d' % (sig, prof[:1], anno), Z, '%s_%s.set' % (nome, prof), 'XAUUSD', tf, str(anno), '%d.01.01' % (anno + 1), 'R45_%s_%s' % (sig, prof), 'STANDALONE', '1', ex5)))
    rows.append(';'.join(('%sMT' % sig, Z, '%s_MEDIO.set' % nome, 'XAUUSD', tf, '2025', '2026.11.13', 'R45_%s_MEDIO' % sig, 'STANDALONE', '4', ex5)))
assert len(rows) == 26
with open('../report/UBS_NOTTE/JOBS_R45.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
