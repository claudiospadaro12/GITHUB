#!/usr/bin/env python3
"""R103: set di prova LoryDaq (B27, Nasdaq H1) -> report/UBS_R103_SET.zip. PROP_F/MEDIO_F/ALTO_F = i set consegnati (forward_demo/B27_SET_NOSTRI: StartLots 1,6/3,2/5,3, venerdi 20:30 + KillOpen, hard SL 43500);
MEDIO_H = MEDIO solo hard SL (UseTradingTimeZones/KillOpen false, FridayEnd 23:59 come l'originale); MEDIO_F21 = MEDIO con FridayEnd 21:30."""
import os, re, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p):
    b = open(p, 'rb').read(); assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
D = 'forward_demo/B27_SET_NOSTRI/'
out = {}
for pf in ('PROP', 'MEDIO', 'ALTO'): out['LoryDaq_%s_F.set' % pf] = rd(D + 'LoryDaq_%s.set' % pf)
m = rd(D + 'LoryDaq_MEDIO.set')
h = m
for k, v in (('UseTradingTimeZones', 'false'), ('KillOpen', 'false'), ('FridayEnd', '23:59')): h = setv(h, k, v)
out['LoryDaq_MEDIO_H.set'] = h
out['LoryDaq_MEDIO_F21.set'] = setv(m, 'FridayEnd', '21:30')
with zipfile.ZipFile('report/UBS_R103_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n, t in sorted(out.items()): z.writestr(n, b'\xff\xfe' + t.encode('utf-16-le'))
print(sorted(out))
