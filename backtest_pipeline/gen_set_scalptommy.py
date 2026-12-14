#!/usr/bin/env python3
"""ScalpTommy = US30_1H_Scalp_D (Sander) variante V5 di R61 (seed 20261214), set PROP/MEDIO/ALTO, magic 994011/12/13.
Lotti v1 = 0,1 x (obiettivo 3/6/10% di 80.000) / DD equity massimo di V5 a 0,1 lotti (88,82 su tick 2025-26, il peggiore fra W1 75,92, W2 73,45, T 88,82): 2,70 / 5,40 / 9,01. Lotto fisso (Risk=0), da misurare in R62.
Hard SL = 1,5 x Exit_stop (3395); venerdi: UseTradingTimeZones/KillPending/KillOpen true, FridayEnd 20:30 BCM / 21:30 FTMO."""
import os, re, zipfile, io
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
z = zipfile.ZipFile('report/UBS_R60_SET.zip'); b = z.read('US30_1H_Scalp_D.set'); assert b[:2] == b'\xff\xfe'
T0 = b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
V5 = {'ST1_HL_strength_L': '26', 'ST1_HL_strength_R': '11', 'ST1_countback': '155', 'ST1_MinDist_to_HL': '263', 'ST1_UpDiff': '1454', 'ST1_DownDiff': '-329',
      'Exit_stop': '2263', 'Exit_limit': '16935', 'Exit_TrailSL_size': '6067', 'Exit_TrailSL_Start': '10000'}
PR = {'PROP': (2.7, 994011), 'MEDIO': (5.4, 994012), 'ALTO': (9.0, 994013)}
def build(pf, ftmo):
    lots, magic = PR[pf]; t = T0
    for k, v in V5.items(): t = setv(t, k, v)
    t = setv(t, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', 'ScalpTommy ' + pf); t = setv(t, 'StartLots', '%g' % lots)
    t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '3395.00000000')
    t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillPending', 'true'); t = setv(t, 'KillOpen', 'true')
    t = setv(t, 'FridayEnd', '21:30' if ftmo else '20:30'); t = setv(t, 'ForceSymbol', 'US30.cash' if ftmo else 'U30USD')
    return t
for ftmo in (False, True):
    d = 'forward_demo/SCALPTOMMY_SET' + ('/FTMO' if ftmo else ''); os.makedirs(d, exist_ok=True)
    for pf in PR: open('%s/ScalpTommy_%s.set' % (d, pf), 'wb').write(b'\xff\xfe' + build(pf, ftmo).encode('utf-16-le'))
print('ok')
