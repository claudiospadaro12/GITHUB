#!/usr/bin/env python3
"""R122: DaxA (DAX_M15_a di Wim) nel tester BCM, deposito 80000, lotti dei set. Versioni A (orari -1 h, ora solare USA) e B (-2 h, ora legale USA), scelta per data in analisi.
T = tick reali D30EUR_T 2025-01..2026-11-13 (N, P, M, H, K); L = 1 minuto DAXD_T (Dukascopy) 2019-2025 (P, M, H, K). N = originale (controllo = R75)."""
Z = 'UBS_R122_SET.zip'; rows = []
def add(p, v, w):
    f = 'DaxA_%s_%s.set' % (p, v)
    if w == 'T': rows.append(';'.join(('%s%sT' % (p, v), Z, f, 'D30EUR_T', 'M15', '2025', '2026.11.13', 'R122_%s%s_T' % (p, v), '', '4')))
    else: rows.append(';'.join(('%s%sL' % (p, v), Z, f, 'DAXD_T', 'M15', '2019', '2025.12.31', 'R122_%s%s_L' % (p, v), '', '1')))
for v in 'AB':
    for p in 'NPMHK': add(p, v, 'T')
    for p in 'PMHK': add(p, v, 'L')
with open('../report/UBS_NOTTE/JOBS_R122.csv', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); fh.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
