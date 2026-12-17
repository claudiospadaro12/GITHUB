#!/usr/bin/env python3
"""R74: secondo giro su F356 (EURUSD D1) e A341 (USDJPY D1), i due storyG di Wim che passano R73. Cosi come consegnati (Risk=0, 0,1 lotti, deposito 100000).
Blocchi a 1 minuto: A 2005-2012, B 2013-2019, C 2020-2024 = 6 passate. Stesso zip dei set di R73 (UBS_R73_SET.zip, gia sul Desktop)."""
SETS = [('Y1', 'storyG_eurusd_f356_d1.set', 'EURUSD', 'D1'), ('Y6', 'storyG_usdjpy_a341_d1.set', 'USDJPY', 'D1')]
W = [('A', '2005', '2013.01.01', '1'), ('B', '2013', '2020.01.01', '1'), ('C', '2020', '2025.01.01', '1')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for tag, fn, sym, tf in SETS:
    for w, an, fi, mod in W:
        out.append(';'.join((tag + w, 'UBS_R73_SET.zip', fn, sym, tf, an, fi, 'R74_' + tag, '', mod)))
open('../report/UBS_NOTTE/JOBS_R74.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
