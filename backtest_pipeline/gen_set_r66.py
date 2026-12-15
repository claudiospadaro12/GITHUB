#!/usr/bin/env python3
"""R66: 10 set Tesla promossi in R65 con CHIUSURA GIORNALIERA: UseTradingTimeZones/KillPending/KillOpen = true e fine sessione lun-ven alle 20:50 (versione S = 15:50 NY con ora legale USA)
oppure 21:50 (versione I = 15:50 NY con ora solare USA), orologio BCM (GMT+1 fisso). Il resto del set e' quello consegnato (come R65)."""
import os, re, zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = '/tmp/claude-0/r66/x/'
SETS = [('BKA', '9637008_BK_TSLA_A_1H'), ('BKB', '9637009_BK_TSLA_B_1H'), ('BKC', '9637010_BK_TSLA_C_1H'), ('BKD', '9637011_BK_TSLA_D_1H'),
        ('V02', '9637027_Till_UBS-TSLA.NAS-H1-TSV02'), ('V07', '9637028_Till_UBS-TSLA.NAS-H1-TSV07'), ('V09', '9637030_Till_UBS-TSLA.NAS-H1-TSV09'),
        ('V12', '9637031_Till_UBS-TSLA.NAS-H1-TSV12'), ('SH4', '9637012_BK_TSLA_SR_H4'), ('SD1', '9637013_BK_TSLA_SR_D1')]
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
zp = '../report/UBS_R66_SET.zip'
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for k, f in SETS:
        t = open(SRC + f + '.set', 'rb').read().decode('utf-16')
        assert 'UseTradingTimeZones=false' in t and 'Time_Source=2' in t
        for ver, end in (('S', '20:50'), ('I', '21:50')):
            x = t
            for kk in ('UseTradingTimeZones', 'KillPending', 'KillOpen'): x = setv(x, kk, 'true')
            for d in ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'): x = setv(x, d + 'End', end)
            z.writestr('R66_%s_%s.set' % (k, ver), b'\xff\xfe' + x.encode('utf-16-le'))
print(len(SETS) * 2, 'set nello zip')
