#!/usr/bin/env python3
"""R62: set di prova ScalpTommy -> report/UBS_R62_SET.zip. PROP_F/MEDIO_F/ALTO_F = i set consegnati (forward_demo/SCALPTOMMY_SET) con venerdi 20:30 + hard SL 3395;
MEDIO_H = MEDIO solo hard SL (senza venerdi); MEDIO_N = MEDIO senza hard SL e senza venerdi (= V5 di R61 a 5,4 lotti)."""
import os, re, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p):
    b = open(p, 'rb').read(); assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
D = 'forward_demo/SCALPTOMMY_SET/'
out = {}
for pf in ('PROP', 'MEDIO', 'ALTO'): out['ScalpTommy_%s_F.set' % pf] = rd(D + 'ScalpTommy_%s.set' % pf)
h = rd(D + 'ScalpTommy_MEDIO.set')
for k, v in (('UseTradingTimeZones', 'false'), ('KillOpen', 'false'), ('FridayEnd', '23:59')): h = setv(h, k, v)
out['ScalpTommy_MEDIO_H.set'] = h
out['ScalpTommy_MEDIO_N.set'] = setv(h, 'VirtualSL_Safety_Hardstop_dist', '0')
os.makedirs('/tmp/claude-0/r62/sets', exist_ok=True)
with zipfile.ZipFile('report/UBS_R62_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n, t in sorted(out.items()): z.writestr(n, b'\xff\xfe' + t.encode('utf-16-le'))
print(sorted(out))
