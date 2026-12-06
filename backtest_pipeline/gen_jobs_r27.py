#!/usr/bin/env python3
"""R27: set NOSTRI di hangsan_JPYc (provvisorio HangsanJPY) nel tester. A (1 minuto, deposito 80000, USDJPY D1): PROP_F, MEDIO_F, ALTO_F (hard SL + chiusura venerdi 20:30) e MEDIO_H (solo hard SL)
x W1 2013-19 e W2 2020-26 = 8 passate. B (TICK reali): controllo (set originale, StartLots 0,1) e MEDIO_H e MEDIO_F su 2022-01..2024-12 (periodo MAI misurato a tick) + MEDIO_F su 2025-01..2026-11 = 4 passate. 12 in tutto."""
Z = 'UBS_R27_SET.zip'; CTRL = 'R22_04_USDJPY_D1_9637059_hangsan_JPYc.set'
rows = []
def add(job, f, anno, fine, mod, imp=''): rows.append(';'.join((job, Z, f, 'USDJPY', 'D1', anno, fine, 'R27_' + job[:-2], imp, mod)))
for s in ('PROP_F', 'MEDIO_F', 'ALTO_F', 'MEDIO_H'):
    f = 'HangsanJPY_%s.set' % s
    add('%sW1' % s.replace('_', ''), f, '2013', '2020.01.01', '1'); add('%sW2' % s.replace('_', ''), f, '2020', '2026.11.01', '1')
add('CTRLT0', CTRL, '2022', '2025.01.01', '4', 'StartLots=0.1:d')
add('MEDIOHT0', 'HangsanJPY_MEDIO_H.set', '2022', '2025.01.01', '4')
add('MEDIOFT0', 'HangsanJPY_MEDIO_F.set', '2022', '2025.01.01', '4')
add('MEDIOFT1', 'HangsanJPY_MEDIO_F.set', '2025', '2026.11.13', '4')
with open('../report/UBS_NOTTE/JOBS_R27.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
