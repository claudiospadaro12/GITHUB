#!/usr/bin/env python3
"""ScalpTommy v2: dai set v1 (forward_demo/SCALPTOMMY_SET, provati in R62) cambia SOLO StartLots: x1,45 (R62: DD 0,54-0,68x gli obiettivi 3/6/10% con 2,7/5,4/9,0)
-> 3,9 / 7,8 / 13,0. Magic 994011/12/13 e commento invariati. Scrive forward_demo/SCALPTOMMY_SET_V2 (+ FTMO/)."""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p):
    b = open(p, 'rb').read(); assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
LOTS = {'PROP': '3.9', 'MEDIO': '7.8', 'ALTO': '13'}
for sub in ('', '/FTMO'):
    d1 = 'forward_demo/SCALPTOMMY_SET' + sub; d2 = 'forward_demo/SCALPTOMMY_SET_V2' + sub; os.makedirs(d2, exist_ok=True)
    for pf, L in LOTS.items():
        t = setv(rd('%s/ScalpTommy_%s.set' % (d1, pf)), 'StartLots', L)
        open('%s/ScalpTommy_%s.set' % (d2, pf), 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
print('ok')
