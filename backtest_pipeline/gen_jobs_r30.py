#!/usr/bin/env python3
"""R30: 8 set di indici di Wim sui cloni SPXUSD_T / NASUSD_T / D30EUR_T. Per ogni versione (W/S per i 4 set con orari; N per gli altri 4): 1 minuto 2024.01.01-2026.11.13 (storico dei cloni dal 26/09/2024) e tick reali 2025.01.01-2026.11.13. 24 passate."""
import importlib.util, sys
spec = importlib.util.spec_from_file_location('g', 'gen_set_indici_r30.py'); src = open('gen_set_indici_r30.py').read(); ns = {}
exec(src.split("def rd(p):")[0], ns); SETS = ns['SETS']
Z = 'UBS_R30_SET.zip'; rows = []
for k, (p, sym, tf, g) in SETS.items():
    for v in (('W', 'S') if g else ('N',)):
        rows.append(';'.join((k + v + 'M', Z, '%s_%s.set' % (k, v), sym, tf, '2024', '2026.11.13', 'R30_' + k + v, '', '1')))
        rows.append(';'.join((k + v + 'T', Z, '%s_%s.set' % (k, v), sym, tf, '2025', '2026.11.13', 'R30_' + k + v + '_T', '', '4')))
with open('../report/UBS_NOTTE/JOBS_R30.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
