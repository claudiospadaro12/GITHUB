#!/usr/bin/env python3
"""R73: 9 set storyG di Wim (EURUSD x5, USDJPY x4, D1/H4, pacchetto 'Nuovo Archivio WinRAR ZIP 2') cosi come consegnati (Risk=0, 0,1 lotti, deposito 100000).
Per set: T = tick reali 2025-01..2026-11-13 (mod 4) e T1 = 1 minuto stessa finestra (mod 1, per il rapporto tick/1 minuto) = 18 passate. Zip dei set: UBS_R73_SET.zip."""
SETS = [('Y1', 'storyG_eurusd_f356_d1.set', 'EURUSD', 'D1'), ('Y2', 'storyG_eurusd_g357_d1.set', 'EURUSD', 'D1'), ('Y3', 'storyG_eurusd_h368_h4.set', 'EURUSD', 'H4'),
        ('Y4', 'storyG_eurusd_o3515_d1.set', 'EURUSD', 'D1'), ('Y5', 'storyG_eurusd_p3516_d1.set', 'EURUSD', 'D1'), ('Y6', 'storyG_usdjpy_a341_d1.set', 'USDJPY', 'D1'),
        ('Y7', 'storyG_usdjpy_d343_d1.set', 'USDJPY', 'D1'), ('Y8', 'storyG_usdjpy_e345_d1.set', 'USDJPY', 'D1'), ('Y9', 'storyG_usdjpy_g347_d1.set', 'USDJPY', 'D1')]
W = [('T', '2025', '2026.11.13', '4'), ('T1', '2025', '2026.11.13', '1')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for tag, fn, sym, tf in SETS:
    for w, an, fi, mod in W:
        out.append(';'.join((tag + w, 'UBS_R73_SET.zip', fn, sym, tf, an, fi, 'R73_' + tag, '', mod)))
open('../report/UBS_NOTTE/JOBS_R73.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
