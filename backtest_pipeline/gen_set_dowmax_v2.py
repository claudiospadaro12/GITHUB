#!/usr/bin/env python3
"""DowMax v2: dai set v1 (forward_demo/DOWMAX_SET, provati in R94) cambia SOLO StartLots: x1,10 (R94: DD 0,85x gli obiettivi 3/6/10% nel 2020-23 ma 0,67-0,68x nel 2024-26;
il lotto scala col prezzo; x1,10 e un compromesso dichiarato fra il DD del 2024-26 e il peggior giorno ALTO del 2020-23) -> 3,09 / 6,18 / 10,30.
Magic 996011/12/13 e commento invariati. Scrive forward_demo/DOWMAX_SET_V2 (+ FTMO/)."""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p):
    b = open(p, 'rb').read(); assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
LOTS = {'PROP': '3.09', 'MEDIO': '6.18', 'ALTO': '10.3'}
for sub in ('', '/FTMO'):
    d1 = 'forward_demo/DOWMAX_SET' + sub; d2 = 'forward_demo/DOWMAX_SET_V2' + sub; os.makedirs(d2, exist_ok=True)
    for pf, L in LOTS.items():
        t = setv(rd('%s/DowMax_%s.set' % (d1, pf)), 'StartLots', L)
        open('%s/DowMax_%s.set' % (d2, pf), 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
print('ok')
