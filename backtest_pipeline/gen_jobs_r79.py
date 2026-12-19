#!/usr/bin/env python3
"""R79: GinoLeoPro con KillPending=true (KP1) contro il set identico con false (KP0): MEDIO su A 2013-15, B 2020-26, T tick 2025-26 (80000) + REALE (lotto 0,02) su B con deposito 1409 = 8 passate."""
Z = 'UBS_R79_SET.zip'; UBS = 'Ultimate_Breakout_EA_WSC_V9.5.ex5'; rows = []
for kp in ('0', '1'):
    for tag, anno, fine, mod in (('A', 2013, '2016.01.01', '1'), ('B', 2020, '2026.11.01', '1'), ('T', 2025, '2026.11.13', '4')):
        rows.append(';'.join(('MK%s%s' % (kp, tag), Z, 'GinoLeoPro_MEDIO_KP%s.set' % kp, 'XAUUSD', 'D1', str(anno), fine, 'R79_MK' + kp, '', mod, UBS)))
for kp in ('0', '1'):
    rows.append(';'.join(('RK%sB' % kp, Z, 'GinoLeoPro_REALE_KP%s.set' % kp, 'XAUUSD', 'D1', '2020', '2026.11.01', 'R79_RK' + kp, '', '1', UBS)))
assert len(rows) == 8
with open('../report/UBS_NOTTE/JOBS_R79.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
