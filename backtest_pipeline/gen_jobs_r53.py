#!/usr/bin/env python3
"""R53: plateau di ST1_HL_strength_R su US100_4 (USTEC H1, pacchetto TMGM). R50 ha trovato 26 -> 21 migliorativo (T 1,53 / W 1,87), controllo 26 (T 1,13 / W 1,43), 31 peggiore.
Valori nuovi: 17,18,19,20,22,23,24,25 (21 = ripetizione di verifica), altri parametri invariati; finestre W 1 minuto 2024.01-2026.11.13 e T tick 2025.01-2026.11.13 su NASUSD_T; lotto 0,1, deposito 100000.
9 valori x 2 finestre = 18 passate. Il set e NAS100_US100_4.set in UBS_R34_SET.zip (gia sul Desktop)."""
FN = 'NAS100_US100_4.set'
VAL = [17, 18, 19, 20, 21, 22, 23, 24, 25]
WIN = [('W', '2024', '2026.11.13', '1'), ('T', '2025', '2026.11.13', '4')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for v in VAL:
    for w, an, fi, mod in WIN:
        out.append(';'.join(('P%d%s' % (v, w), 'UBS_R34_SET.zip', FN, 'NASUSD_T', 'H1', an, fi, 'R53_P%d' % v, 'ST1_HL_strength_R=%d:i' % v, mod)))
open('../report/UBS_NOTTE/JOBS_R53.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
