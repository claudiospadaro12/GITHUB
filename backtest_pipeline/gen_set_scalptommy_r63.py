#!/usr/bin/env python3
"""R63: set di prova ScalpTommy v2 -> report/UBS_R63_SET.zip: PROP_F/MEDIO_F/ALTO_F = i set v2 consegnati (forward_demo/SCALPTOMMY_SET_V2, BCM, venerdi 20:30 + hard SL 3395);
MEDIO_F21 = MEDIO v2 con FridayEnd 21:30 (orario del file FTMO letto cosi com'e)."""
import os, re, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p):
    b = open(p, 'rb').read(); assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
D = 'forward_demo/SCALPTOMMY_SET_V2/'
out = {}
for pf in ('PROP', 'MEDIO', 'ALTO'): out['ScalpTommy_%s_F.set' % pf] = rd(D + 'ScalpTommy_%s.set' % pf)
out['ScalpTommy_MEDIO_F21.set'] = setv(rd(D + 'ScalpTommy_MEDIO.set'), 'FridayEnd', '21:30')
with zipfile.ZipFile('report/UBS_R63_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n, t in sorted(out.items()): z.writestr(n, b'\xff\xfe' + t.encode('utf-16-le'))
print(sorted(out))
