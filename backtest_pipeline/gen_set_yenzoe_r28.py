#!/usr/bin/env python3
"""R28: YenZoe MEDIO con chiusura del venerdi a 19:30 (= FTMO 21:30 con ora legale USA) e 21:30 (il file FTMO letto cosi com'e dal tester BCM). Altro identico a YenZoe_MEDIO."""
import os, re, zipfile
SRC = '/tmp/claude-0/r22set/R22_04_USDJPY_D1_9637059_hangsan_JPYc.set'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
T0 = open(SRC, 'rb').read()[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
def build(fri):
    t = setv(T0, 'EA_MagicNumber', '983012'); t = setv(t, 'EA_Comment', 'YenZoe MEDIO'); t = setv(t, 'StartLots', '0.09')
    t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '600.00000000')
    t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', fri); return t
d = '/tmp/claude-0/r28/sets'; os.makedirs(d, exist_ok=True)
for n, f in (('F19', '19:30'), ('F21', '21:30')):
    open('%s/YenZoe_MEDIO_%s.set' % (d, n), 'wb').write(b'\xff\xfe' + build(f).encode('utf-16-le'))
# controllo: F21 deve essere identico al file FTMO nel repo
a = open('forward_demo/HANGSAN_SET_NOSTRI/FTMO/YenZoe_MEDIO.set', 'rb').read(); b = open(d + '/YenZoe_MEDIO_F21.set', 'rb').read()
assert a == b, 'F21 diverso dal file FTMO'
with zipfile.ZipFile('report/UBS_R28_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(d)): z.write(os.path.join(d, f), f)
print('ok', sorted(os.listdir(d)))
