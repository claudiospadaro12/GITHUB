#!/usr/bin/env python3
"""R38: set nostri PROP/MEDIO/ALTO di 5 EA di Wim nel tester BCM (80000): ReapKiraGold, TommyPhantom (H1), MaxBotOro (D1) a 4 anni 2013/2018/2020/2025 a 1 minuto = 36; GinoLeoPro e GinoLeoRush (UBS D1) in A 2013-15 e B 2020-26 a 1 minuto + T tick 2025-26 = 18; EuroNiky/YenStefy (Daytrade Pro EURUSD V2 e USDJPY V3, set nostri, UBS D1) PROP/MEDIO/ALTO + MEDIO solo hard SL, A/B/T = 24; totale 78."""
Z = 'UBS_R38_SET.zip'
EAS = [('GR', 'The Gold Reaper MT5.ex5', 'H1', 'ReapKiraGold'), ('PH', 'The Gold Phantom.ex5', 'H1', 'TommyPhantom'), ('GB', 'Goldbot One MT5.ex5', 'D1', 'MaxBotOro')]
UBS = 'Ultimate_Breakout_EA_WSC_V9.5.ex5'
rows = []
for sig, ex5, tf, nome in EAS:
    for prof in ('PROP', 'MEDIO', 'ALTO'):
        for anno in (2013, 2018, 2020, 2025):
            rows.append(';'.join(('%s%s%d' % (sig, prof[:1], anno), Z, '%s_%s.set' % (nome, prof), 'XAUUSD', tf, str(anno), '%d.01.01' % (anno + 1), 'R38_%s_%s' % (sig, prof), 'STANDALONE', '1', ex5)))
for nome, sig in (('GinoLeoPro', 'GP'), ('GinoLeoRush', 'GU')):
    for prof in ('PROP', 'MEDIO', 'ALTO'):
        for tag, anno, fine, mod in (('A', 2013, '2016.01.01', '1'), ('B', 2020, '2026.11.01', '1'), ('T', 2025, '2026.11.13', '4')):
            rows.append(';'.join(('%s%s%s' % (sig, prof[:1], tag), Z, '%s_%s.set' % (nome, prof), 'XAUUSD', 'D1', str(anno), fine, 'R38_%s_%s' % (sig, prof), '', mod, UBS)))
for nome, sig, sym in (('EuroNiky', 'DE', 'EURUSD'), ('YenStefy', 'DJ', 'USDJPY')):
    for prof, fn in (('PROP', '%s_PROP.set'), ('MEDIO', '%s_MEDIO.set'), ('ALTO', '%s_ALTO.set'), ('MEDIOH', 'TEST_%s_MEDIO_H.set')):
        for tag, anno, fine, mod in (('A', 2013, '2016.01.01', '1'), ('B', 2020, '2026.11.01', '1'), ('T', 2025, '2026.11.13', '4')):
            rows.append(';'.join(('%s%s%s' % (sig, {'PROP': 'PR', 'MEDIO': 'ME', 'ALTO': 'AL', 'MEDIOH': 'MH'}[prof], tag), Z, fn % nome, sym, 'D1', str(anno), fine, 'R38_%s_%s' % (sig, prof), '', mod, UBS)))
assert len(rows) == 78
with open('../report/UBS_NOTTE/JOBS_R38.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
