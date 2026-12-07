#!/usr/bin/env python3
"""Set NOSTRI di nas100_H1_L (USTEC H1, Nasdaq; set di Wim, famiglia promossa in R31): NOME PROVVISORIO 'Nas100L' (da decidere PRIMA dell'uso: commento e magic non si cambiano a set attivo).
Cambiano rispetto all'originale NaL_N.set solo: EA_MagicNumber 985011/12/13, EA_Comment 'Nas100L PROP/MEDIO/ALTO', StartLots v1 provvisorio 2,8 / 5,7 / 9,5 (DD obiettivo 3/6/10% su 80.000 da DD 84,2 USD a 0,1 lotti nel W di R31:
0,105% di 80.000), VirtualSL_Safety_Hardstop_dist = 1,5 x Exit_stop (34500 punti: protezione da disastro, NON stringe lo stop virtuale: lezione del Dow R29), chiusura del venerdi
(UseTradingTimeZones, KillOpen, FridayEnd 20:30 server BCM / 21:30 server FTMO). Sorgente /tmp/claude-0/r31set/NaL_N.set (di terzi, non nel repo)."""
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
PROF = (('PROP', 2.8, 985011), ('MEDIO', 5.7, 985012), ('ALTO', 9.5, 985013))
def build(prof, lots, magic, friday=None, hard=True):
    t = setv(T0, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', 'Nas100L ' + prof); t = setv(t, 'StartLots', '%g' % lots)
    if hard: t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % DIST)
    if friday:
        t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', friday)
        assert get(t, 'KillPending') == 'true' and get(t, 'Time_Source') == '2'
    return t
out = 'forward_demo/NAS100L_SET_NOSTRI'; test = '/tmp/claude-0/r32/sets'; os.makedirs(test, exist_ok=True)
for prof, lots, magic in PROF:
    wr('%s/Nas100L_%s.set' % (out, prof), build(prof, lots, magic, '20:30'))
    wr('%s/FTMO/Nas100L_%s.set' % (out, prof), build(prof, lots, magic, '21:30'))
    wr('%s/Nas100L_%s_F.set' % (test, prof), build(prof, lots, magic, '20:30'))
wr('%s/Nas100L_MEDIO_H.set' % test, build('MEDIO', 5.7, 985012, None))
wr('%s/Nas100L_MEDIO_F21.set' % test, build('MEDIO', 5.7, 985012, '21:30'))
with zipfile.ZipFile('/tmp/claude-0/r32/UBS_R32_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(test)): z.write(os.path.join(test, f), f)
print('hard SL dist', DIST, sorted(os.listdir(test)))
