#!/usr/bin/env python3
"""R70: il trailing TP di GoldenEmily aiuta o peggiora? Set GoldenEmily_MEDIO_F (= R25, byte identico: venerdi 20:30, hard SL, StartLots 0,41, Exit_TrailTP_Start 800 / size 225).
Varianti: C0 controllo, OF trailing TP spento (Exit_TrailTP_Start=99999), S4 Start 400, S12 Start 1200; finestre A 1 minuto 2013-2015, B 1 minuto 2020-2026.10 (8 passate);
tick reali 2025-01..2026-11-13 (T) e 1 minuto stessa finestra (U) per C0 e OF (4 passate). Totale 12."""
Z = 'UBS_R70_SET.zip'; FN = 'GoldenEmily_MEDIO_F.set'
V = [('C0', ''), ('OF', 'Exit_TrailTP_Start=99999:i'), ('S4', 'Exit_TrailTP_Start=400:i'), ('S12', 'Exit_TrailTP_Start=1200:i')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for v, imp in V:
    for w, an, fi in (('A', '2013', '2016.01.01'), ('B', '2020', '2026.11.01')):
        out.append(';'.join((v + w, Z, FN, 'XAUUSD', 'H1', an, fi, 'R70_' + v, imp, '1')))
for v, imp in V[:2]:
    out.append(';'.join((v + 'T', Z, FN, 'XAUUSD', 'H1', '2025', '2026.11.13', 'R70_' + v, imp, '4')))
    out.append(';'.join((v + 'U', Z, FN, 'XAUUSD', 'H1', '2025', '2026.11.13', 'R70_' + v, imp, '1')))
assert len(out) - 1 == 12
open('../report/UBS_NOTTE/JOBS_R70.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
