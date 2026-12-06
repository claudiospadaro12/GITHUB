#!/usr/bin/env python3
"""R29: set NOSTRI del Dow (variante V5 di US30_VOL_M15_g, magic 984011/12/13, commento provvisorio 'DowNostro PROP/MEDIO/ALTO'): set di PROVA per UBS_R29_SET.zip.
Lotti v1 provvisori 2,5 / 4,0 / 5,0 (DD 950 EUR per lotto misurato su g; peggior giorno chiuso V5 620 per lotto -> <= 3,9% a 5 lotti): da correggere con R29 come R23->R24."""
import os, re, zipfile
SRC = '/home/user/GITHUB/forward_demo/DOW_NOSTRO_VARIANTI/DowNostro_V5.set'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
b = open(SRC, 'rb').read(); assert b[:2] == b'\xff\xfe'; T0 = b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
def build(lots, magic, comment, hard=None, friday=None):
    t = setv(T0, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', comment); t = setv(t, 'StartLots', '%g' % lots)
    if hard: t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % hard)
    if friday:
        t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', friday)
    return t
PR = {'PROP': (2.5, 984011), 'MEDIO': (4.0, 984012), 'ALTO': (5.0, 984013)}
V = {  # nome file -> (profilo, hard, friday)
 'DowNostro_CTRL': ('CTRL', None, None), 'DowNostro_MEDIO_N': ('MEDIO', None, None),
 'DowNostro_MEDIO_H60': ('MEDIO', 60000, None), 'DowNostro_MEDIO_H90': ('MEDIO', 90000, None),
 'DowNostro_MEDIO_F0': ('MEDIO', None, '20:30'), 'DowNostro_MEDIO_F60': ('MEDIO', 60000, '20:30'),
 'DowNostro_PROP_F60': ('PROP', 60000, '20:30'), 'DowNostro_ALTO_F60': ('ALTO', 60000, '20:30')}
d = '/tmp/claude-0/r29/sets'; os.makedirs(d, exist_ok=True)
for n, (pf, hard, fri) in V.items():
    lots, magic = (0.1, 984010) if pf == 'CTRL' else PR[pf]
    t = build(lots, magic, 'DowNostro ' + pf, hard, fri); open('%s/%s.set' % (d, n), 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
with zipfile.ZipFile('report/UBS_R29_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(d)): z.write(os.path.join(d, f), f)
print(sorted(os.listdir(d)))
