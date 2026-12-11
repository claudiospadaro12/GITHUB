#!/usr/bin/env python3
"""Set della flotta reale FTMO a rischio x1,15 (K115) e in ritirata (x0,575 = meta del livello K115, regola R76).
Parte dai set FTMO gia in uso (FTMO_COMBO_7EA_RIGA4 + FTMO_AGGIUNTA_STEFY_NASLORY). Cambia SOLO il rischio/lotto (e un commento di testa per i set nostri): magic, commento EA, simbolo, venerdi, Guardian invariati."""
import os, re, csv
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'forward_demo')
OUT = os.path.join(ROOT, 'FTMO_FLOTTA_K115'); os.makedirs(OUT, exist_ok=True)
# (file sorgente, chiave, nome corto, decimali, tipo)
S = [('FTMO_COMBO_7EA_RIGA4/1_GoldenZoe_FTMO_rischio0.5.set', 'InpRiskPercent', '1_GoldenZoe', 4, 'nostro'),
     ('FTMO_COMBO_7EA_RIGA4/2_GoldenArtu_FTMO_rischio0.9.set', 'InpRiskPercent', '2_GoldenArtu', 4, 'nostro'),
     ('FTMO_COMBO_7EA_RIGA4/3_ClauBigben_FTMO_rischio0.5.set', 'InpShRiskPct', '3_ClauBigben', 4, 'nostro'),
     ('FTMO_COMBO_7EA_RIGA4/4_GoldichiClau_FTMO_rischio0.15.set', 'InpRiskPercent', '4_GoldichiClau', 4, 'nostro'),
     ('FTMO_COMBO_7EA_RIGA4/6_GoldenEmily_MEDIO_FTMO.set', 'StartLots', '6_GoldenEmily_MEDIO', 2, 'ubs'),
     ('FTMO_COMBO_7EA_RIGA4/7_YenZoe_MEDIO_FTMO.set', 'StartLots', '7_YenZoe_MEDIO', 2, 'ubs'),
     ('FTMO_COMBO_7EA_RIGA4/8_DowCla_MEDIO_FTMO.set', 'StartLots', '8_DowCla_MEDIO', 2, 'ubs'),
     ('FTMO_AGGIUNTA_STEFY_NASLORY/9_StefyGold_PROP_FTMO.set', 'StartLots', '9_StefyGold_PROP', 2, 'ubs'),
     ('FTMO_AGGIUNTA_STEFY_NASLORY/12_NasLory_MEDIO_FTMO.set', 'StartLots', '12_NasLory_MEDIO', 2, 'ubs')]
K = {'K115': 1.15, 'K115_RIT': 0.575}
rows = []
def fmt(v, d): return ('%.*f' % (d, v)).rstrip('0').rstrip('.') if d else str(v)
for src, key, nm, dec, tipo in S:
    b = open(os.path.join(ROOT, src), 'rb').read()
    assert b[:2] == b'\xff\xfe'
    t = b.decode('utf-16')
    m = re.search(r'^' + key + r'=([0-9.]+)', t, re.M); assert m, (src, key)
    base = float(m.group(1))
    rec = {'set': nm, 'chiave': key, 'base': m.group(1)}
    for tag, k in K.items():
        nv = round(base * k, dec)
        eff = nv / base
        line_old = m.group(0)
        t2 = t[:m.start()] + key + '=' + fmt(nv, dec) + t[m.end():]
        if tipo == 'nostro':
            t2 = '; ' + ('K1,15 flotta reale (rischio base x1,15)' if tag == 'K115' else 'RITIRATA R76 (meta del livello K1,15 = x0,575)') + ': solo il rischio cambia rispetto al set della riga 4; magic e il resto invariati\r\n' + t2
        out = os.path.join(OUT, '%s_FTMO_%s.set' % (nm, tag))
        open(out, 'wb').write(b'\xff\xfe' + t2.encode('utf-16-le'))
        rec[tag] = fmt(nv, dec); rec[tag + '_fattore_effettivo'] = '%.3f' % eff
    rows.append(rec)
with open(os.path.join(OUT, 'RIEPILOGO.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=';'); w.writeheader(); w.writerows(rows)
for r in rows: print(r)
