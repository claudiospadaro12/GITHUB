#!/usr/bin/env python3
"""R39 PILOTA su NasLory: controllo (NasLory MEDIO v2, R33) + 12 varianti STRUTTURALI (non +-20%: pivot, countback, timeframe della struttura, offset di ingresso), una sola finestra W
1 minuto 2024.01.01-2026.11.13 sul clone NASUSD_T, deposito 80000 = 13 passate. Obiettivo: ingressi in comune con l'originale (stessa direzione, entro 5 minuti) <= 30%."""
Z = 'UBS_R33_SET.zip'; FN = 'NasLory_MEDIO.set'
# valori del set: L 27, R 25, countback 190, MinDist 60, UpDiff 1640, DownDiff -760, timeframe struttura 16385 (H1); H2 = 16386, H4 = 16388
V = [
 ('L/R x0,5', {'ST1_HL_strength_L': 14, 'ST1_HL_strength_R': 12}),
 ('L/R x1,5', {'ST1_HL_strength_L': 40, 'ST1_HL_strength_R': 37}),
 ('countback 100', {'ST1_countback': 100}),
 ('countback 300', {'ST1_countback': 300}),
 ('timeframe struttura H2', {'ST1_Timeframe': 16386}),
 ('timeframe struttura H4', {'ST1_Timeframe': 16388}),
 ('offset ingresso x0,5', {'ST1_UpDiff': 820, 'ST1_DownDiff': -380}),
 ('offset ingresso x2', {'ST1_UpDiff': 3280, 'ST1_DownDiff': -1520}),
 ('MinDist_to_HL x3', {'ST1_MinDist_to_HL': 180}),
 ('combinata A (L/R x0,6, countback 100, offset x0,6)', {'ST1_HL_strength_L': 16, 'ST1_HL_strength_R': 15, 'ST1_countback': 100, 'ST1_UpDiff': 984, 'ST1_DownDiff': -456}),
 ('combinata B (L/R x1,4, countback 300, offset x1,5, MinDist x2)', {'ST1_HL_strength_L': 38, 'ST1_HL_strength_R': 35, 'ST1_countback': 300, 'ST1_UpDiff': 2460, 'ST1_DownDiff': -1140, 'ST1_MinDist_to_HL': 120}),
 ('combinata C (H2, L/R x0,7, offset x1,3)', {'ST1_Timeframe': 16386, 'ST1_HL_strength_L': 19, 'ST1_HL_strength_R': 18, 'ST1_UpDiff': 2132, 'ST1_DownDiff': -988}),
]
assert len(V) == 12
rows = ['N0W;%s;%s;NASUSD_T;H1;2024;2026.11.13;R39_V0;;1' % (Z, FN)]
with open('../report/UBS_NOTTE/R39_VARIANTI_2026-12-07.csv', 'w', newline='\n') as fv:
    fv.write('variante;descrizione;parametri\n'); fv.write('V0;controllo NasLory MEDIO v2;\n')
    for i, (d, p) in enumerate(V, 1):
        imp = '|'.join('%s=%s:i' % (k, v) for k, v in p.items())
        rows.append('N%dW;%s;%s;NASUSD_T;H1;2024;2026.11.13;R39_V%d;%s;1' % (i, Z, FN, i, imp))
        fv.write('V%d;%s;%s\n' % (i, d, imp))
with open('../report/UBS_NOTTE/JOBS_R39.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
