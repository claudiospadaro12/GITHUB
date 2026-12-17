#!/usr/bin/env python3
"""R77: i 17 set del profilo P3 per il conto reale (1.409 EUR, lotti fissi) nel tester BCM con deposito 1409,28: 2020 e 2025 interi a 1 minuto = 34 passate. Misura lotto reale, DD, giorno peggiore e PF."""
import csv
Z = 'UBS_R77_SET.zip'
UBS = 'Ultimate_Breakout_EA_WSC_V9.5.ex5'
rows = []
for r in csv.DictReader(open('../report/UBS_NOTTE/CONTO_REALE_P3_ELENCO.csv', encoding='utf-8'), delimiter=';'):
    nome, sym, tf, mot = r['nome'], r['simbolo'], r['tf'], r['motore']
    ea = UBS if mot == 'UBS' else ('The Gold Reaper MT5.ex5' if nome == 'ReapKiraGold' else 'Goldbot One MT5.ex5')
    imp = '' if mot == 'UBS' else 'STANDALONE'
    for anno, fine in ((2020, '2021.01.01'), (2025, '2026.01.01')):
        s = sym
        if nome == 'DowCla': s = 'US30F_T' if anno == 2020 else 'U30USD_T'
        job = 'RC%s%d' % (''.join(c for c in nome if c.isupper()) + str(len(nome)), anno)
        rows.append(';'.join((job, Z, nome + '_REALE.set', s, tf, str(anno), fine, 'R77_' + nome, imp, '1', ea)))
assert len(rows) == 34 and len(set(x.split(';')[0] for x in rows)) == 34
with open('../report/UBS_NOTTE/JOBS_R77.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
