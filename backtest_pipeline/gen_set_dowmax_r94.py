#!/usr/bin/env python3
"""R94: set di prova DowMax -> report/UBS_R94_SET.zip. PROP_F/MEDIO_F/ALTO_F = i set consegnati (forward_demo/DOWMAX_SET: StartLots 2,81 / 5,62 / 9,36, venerdi 20:30 + KillOpen, hard SL 57987);
MEDIO_H = MEDIO solo hard SL (senza venerdi: UseTradingTimeZones/KillOpen false, FridayEnd 23:59 come l'originale); MEDIO_N = MEDIO senza hard SL e senza venerdi (= V1 di R93 a 5,62 lotti)."""
import os, re, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p):
    b = open(p, 'rb').read(); assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
D = 'forward_demo/DOWMAX_SET/'
out = {}
for pf in ('PROP', 'MEDIO', 'ALTO'): out['DowMax_%s_F.set' % pf] = rd(D + 'DowMax_%s.set' % pf)
h = rd(D + 'DowMax_MEDIO.set')
for k, v in (('UseTradingTimeZones', 'false'), ('KillOpen', 'false'), ('FridayEnd', '23:59')): h = setv(h, k, v)
out['DowMax_MEDIO_H.set'] = h
out['DowMax_MEDIO_N.set'] = setv(h, 'VirtualSL_Safety_Hardstop_dist', '0')
with zipfile.ZipFile('report/UBS_R94_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n, t in sorted(out.items()): z.writestr(n, b'\xff\xfe' + t.encode('utf-16-le'))
print(sorted(out))
