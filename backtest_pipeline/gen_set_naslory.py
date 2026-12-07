#!/usr/bin/env python3
"""NasLory = set NOSTRI di nas100_H1_L (USTEC H1, Nasdaq; set di Wim, famiglia promossa in R31). Nome scelto da Claudio il 07/12/2026.
v2 (lotti corretti dopo R32): StartLots 2,1 / 4,2 / 7,0 (v1 2,8 / 5,7 / 9,5 davano DD x1,31-1,34 gli obiettivi 3/6/10% su 80.000). Il lotto reale scala col PREZZO del Nasdaq.
Rispetto all'originale NaL_N.set cambiano solo: magic 985011/12/13, commento 'NasLory PROP/MEDIO/ALTO', StartLots, hard SL 34500 (1,5 x Exit_stop), chiusura venerdi 20:30 BCM (FTMO/: 21:30)."""
import os, re, zipfile
SRC = '/tmp/claude-0/r31set/NaL_N.set'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
b = open(SRC, 'rb').read(); assert b[:2] == b'\xff\xfe'; T0 = b[2:].decode('utf-16-le')
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
def get(t, key): return re.search(r'^' + re.escape(key) + r'=([^|\r\n]*)', t, re.M).group(1)
def wr(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
stop = float(get(T0, 'Exit_stop')); assert get(T0, 'useVirtualStops') == '1' and stop == 23000
DIST = int(round(stop * 1.5 / 50.0) * 50)
PROF = (('PROP', 2.1, 985011), ('MEDIO', 4.2, 985012), ('ALTO', 7.0, 985013))
def build(prof, lots, magic, friday):
    t = setv(T0, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', 'NasLory ' + prof); t = setv(t, 'StartLots', '%g' % lots)
    t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % DIST)
    t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', friday)
    assert get(t, 'KillPending') == 'true' and get(t, 'Time_Source') == '2'
    return t
out = 'forward_demo/NASLORY_SET_NOSTRI'; test = '/tmp/claude-0/r33/sets'; os.makedirs(test, exist_ok=True)
for prof, lots, magic in PROF:
    wr('%s/NasLory_%s.set' % (out, prof), build(prof, lots, magic, '20:30'))
    wr('%s/FTMO/NasLory_%s.set' % (out, prof), build(prof, lots, magic, '21:30'))
    wr('%s/NasLory_%s.set' % (test, prof), build(prof, lots, magic, '20:30'))
with zipfile.ZipFile('/tmp/claude-0/r33/UBS_R33_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(test)): z.write(os.path.join(test, f), f)
print('hard SL', DIST, sorted(os.listdir(test)))
