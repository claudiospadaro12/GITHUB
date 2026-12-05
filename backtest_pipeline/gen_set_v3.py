#!/usr/bin/env python3
"""Set nostri V3 = V2 + hard SL (VirtualSL_Safety_Hardstop_dist = 0,5 x Exit_stop, minimo 500 punti) + chiusura del venerdi
(UseTradingTimeZones=true, KillOpen=true, FridayEnd 20:30 server BCM / 21:30 server FTMO). Solo queste 4 righe cambiano."""
import glob, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SRC = 'forward_demo/R20_SET_NOSTRI_V2'
def rd(p):
    b = open(p, 'rb').read(); assert b[:2] == b'\xff\xfe'
    return b[2:].decode('utf-16-le')
def wr(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
def setv(t, key, val, raw=False):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
def get(t, key): return re.search(r'^' + re.escape(key) + r'=([^|\r\n]*)', t, re.M).group(1)
def build(t, friday, hard=True, fri=True):
    stop = float(get(t, 'Exit_stop')); assert get(t, 'useVirtualStops') == '1'
    dist = max(500, int(round(stop * 0.5 / 50.0) * 50))
    if hard: t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % dist)
    if fri:
        t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', friday)
        assert get(t, 'KillPending') == 'true' and get(t, 'Time_Source') == '2'
    return t, dist
rows = []
for f in sorted(glob.glob(SRC + '/*.set')):
    n = os.path.basename(f)[:-4]; t = rd(f)
    b, dist = build(t, '20:30'); wr('forward_demo/R20_SET_NOSTRI_V3/%s.set' % n, b)
    k, _ = build(t, '21:30'); wr('forward_demo/R20_SET_NOSTRI_V3/FTMO/%s.set' % n, k)
    rows.append((n, dist))
    if n == 'GoldenMax_MEDIO':   # variante di controllo: solo hard SL
        h, _ = build(t, '20:30', fri=False); wr('/tmp/claude-0/r25/testsets/GoldenMax_MEDIO_H.set', h)
    if n.endswith('_MEDIO'):
        wr('/tmp/claude-0/r25/testsets/%s_F.set' % n, b)
for n, d in rows: print(n, d)
