#!/usr/bin/env python3
"""R46: 7 passate. MaxBotOro MEDIO v3 (MaxRiskPerStrategy 1,4): 4 anni interi a 1 minuto + tick 2025-01..2026-11 = 5; piu confronto a finestra UGUALE (1 minuto 2025-01..2026-11) per Phantom MEDIO v2 e MaxBotOro MEDIO v2 = 2."""
Z = 'UBS_R46_SET.zip'
GB = 'Goldbot One MT5.ex5'; PH = 'The Gold Phantom.ex5'
rows = []
for anno in (2013, 2018, 2020, 2025):
    rows.append(';'.join(('BXV3_%d' % anno, Z, 'MaxBotOro_MEDIO_V3.set', 'XAUUSD', 'D1', str(anno), '%d.01.01' % (anno + 1), 'R46_BX_V3', 'STANDALONE', '1', GB)))
rows.append(';'.join(('BXV3T', Z, 'MaxBotOro_MEDIO_V3.set', 'XAUUSD', 'D1', '2025', '2026.11.13', 'R46_BX_V3', 'STANDALONE', '4', GB)))
rows.append(';'.join(('PXML', Z, 'TommyPhantom_MEDIO.set', 'XAUUSD', 'H1', '2025', '2026.11.13', 'R46_PX_MEDIO', 'STANDALONE', '1', PH)))
rows.append(';'.join(('BXML', Z, 'MaxBotOro_MEDIO.set', 'XAUUSD', 'D1', '2025', '2026.11.13', 'R46_BX_MEDIO', 'STANDALONE', '1', GB)))
assert len(rows) == 7
with open('../report/UBS_NOTTE/JOBS_R46.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
