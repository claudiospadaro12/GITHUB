#!/usr/bin/env python3
"""Set NOSTRI di hangsan_JPYc (USDJPY D1, set community 9637059; provvisorio 'HangsanJPY'): magic 983011/12/13, commento 'HangsanJPY PROP/MEDIO/ALTO',
hard SL (VirtualSL_Safety_Hardstop_dist = 0,5 x Exit_stop, minimo 500 punti, stessa regola dei 6 Golden R25), chiusura del venerdi (UseTradingTimeZones, KillOpen,
FridayEnd 20:30 server BCM / 21:30 server FTMO). Lotti v1 provvisori da DD obiettivo 3/6/10% su 80.000 (DD 6,83% a 0,1 lotti nel W1 di R22): StartLots 0,04 / 0,09 / 0,15,
da correggere con la misura del tester (come R23 -> R24). Sorgente: set originale in /tmp/claude-0/r22set (non nel repo: e' di terzi)."""
import os, re, zipfile
SRC = '/tmp/claude-0/r22set/R22_04_USDJPY_D1_9637059_hangsan_JPYc.set'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
b = open(SRC, 'rb').read(); assert b[:2] == b'\xff\xfe'; T0 = b[2:].decode('utf-16-le')
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
def get(t, key): return re.search(r'^' + re.escape(key) + r'=([^|\r\n]*)', t, re.M).group(1)
def wr(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
stop = float(get(T0, 'Exit_stop')); assert get(T0, 'useVirtualStops') == '1'
DIST = max(500, int(round(stop * 0.5 / 50.0) * 50))
PROF = (('PROP', 0.04, 983011), ('MEDIO', 0.09, 983012), ('ALTO', 0.15, 983013))
def build(prof, lots, magic, friday=None, hard=True):
    t = setv(T0, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', 'HangsanJPY ' + prof); t = setv(t, 'StartLots', '%g' % lots)
    if hard: t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % DIST)
    if friday:
        t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', friday)
        assert get(t, 'KillPending') == 'true' and get(t, 'Time_Source') == '2'
    return t
out = 'forward_demo/HANGSAN_SET_NOSTRI'; test = '/tmp/claude-0/r27/sets'; os.makedirs(test, exist_ok=True)
for prof, lots, magic in PROF:
    wr('%s/HangsanJPY_%s.set' % (out, prof), build(prof, lots, magic, '20:30'))
    wr('%s/FTMO/HangsanJPY_%s.set' % (out, prof), build(prof, lots, magic, '21:30'))
    wr('%s/HangsanJPY_%s_F.set' % (test, prof), build(prof, lots, magic, '20:30'))
wr('%s/HangsanJPY_MEDIO_H.set' % test, build('MEDIO', 0.09, 983012, None))
wr(test + '/R22_04_USDJPY_D1_9637059_hangsan_JPYc.set', T0)
with zipfile.ZipFile('/tmp/claude-0/r27/UBS_R27_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(test)): z.write(os.path.join(test, f), f)
print('hard SL dist', DIST, 'file', sorted(os.listdir(test)))
