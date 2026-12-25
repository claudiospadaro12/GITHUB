#!/usr/bin/env python3
"""R108: BK_TSLA_VOL_D1ATR (Zairex/BK, set 9637014, volatility H? ATR su D1, lavora sul TF del grafico = M15) in 3 versioni:
N = come consegnato; S = chiusura giornaliera 20:50 BCM (15:50 NY con ora legale USA); I = 21:50 BCM (15:50 NY con ora solare USA). Come R66."""
import os, re, zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = '/tmp/claude-0/r64x/Client sets/BK/9637014_BK_TSLA_VOL_D1ATR.set'
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
t = open(SRC, 'rb').read().decode('utf-16')
assert 'UseTradingTimeZones=false' in t and 'Time_Source=2' in t and 'Run_Strategy=2||' in t and 'ForceSymbol=TSLA.NAS' in t
zp = '../report/UBS_R108_SET.zip'
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('R108_VOLD1_N.set', b'\xff\xfe' + t.encode('utf-16-le'))
    for ver, end in (('S', '20:50'), ('I', '21:50')):
        x = t
        for kk in ('UseTradingTimeZones', 'KillPending', 'KillOpen'): x = setv(x, kk, 'true')
        for d in ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'): x = setv(x, d + 'End', end)
        z.writestr('R108_VOLD1_%s.set' % ver, b'\xff\xfe' + x.encode('utf-16-le'))
print('3 set nello zip')
