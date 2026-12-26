#!/usr/bin/env python3
"""R112: petrolio P19, P24, P35 su USOILD_T con chiusura del venerdi (F) e prova dell'unita dell'hard SL (H = 1,5 x Exit_stop, K = 15 x Exit_stop, stessi numeri del set).
Crea report/UBS_R112_SET.zip (set di R91 byte-identici con le sole righe modificate) e report/UBS_NOTTE/JOBS_R112.csv (21 passate)."""
import os, re, zipfile, hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
R91 = zipfile.ZipFile('report/UBS_R91_SET.zip')
SETS = [('19', 'P19_ubs-xti-h1-c-fixedlotMOD02.set', 'H1', 100), ('24', 'P24_1_.set', 'H1', 90), ('35', 'P35_XTIUSD_DAILY_n.set', 'D1', 180)]
BLK = [('a', '2012', '2014.12.31', '2012.01.02'), ('b', '2015', '2017.12.31', '2015.01.01'), ('c', '2018', '2020.12.31', '2018.01.01'),
       ('d', '2021', '2024.08.31', '2021.01.01'), ('k', '2024', '2026.11.13', '2024.09.01')]
EA = 'Ultimate_Breakout_EA_WSC_V9.5.ex5'
def rd(b): assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def wr(t): return b'\xff\xfe' + t.encode('utf-16-le')
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M); assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
def fri(t):
    for key, val in (('UseTradingTimeZones', 'true'), ('KillPending', 'true'), ('KillOpen', 'true'), ('FridayEnd', '20:30')): t = setv(t, key, val)
    return t
out = {}; rows = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea;deposito;da']
for k, n, tf, es in SETS:
    t = rd(R91.read(n)); assert re.search(r'^Exit_stop=%d\|' % es, t, re.M)
    F = fri(t)
    out['R112_P%s_F.set' % k] = wr(F)
    out['R112_P%s_H.set' % k] = wr(setv(F, 'VirtualSL_Safety_Hardstop_dist', str(int(es * 1.5))))
    out['R112_P%s_K.set' % k] = wr(setv(F, 'VirtualSL_Safety_Hardstop_dist', str(int(es * 15))))
    for blk, anno, fine, da in BLK:
        rows.append('F%s%s;UBS_R112_SET.zip;R112_P%s_F.set;USOILD_T;%s;%s;%s;R112_P%s;;1;%s;100000;%s' % (k, blk, k, tf, anno, fine, k, EA, da))
    for v in 'HK':
        blk, anno, fine, da = BLK[-1]
        rows.append('%s%s%s;UBS_R112_SET.zip;R112_P%s_%s.set;USOILD_T;%s;%s;%s;R112_P%s;;1;%s;100000;%s' % (v, k, blk, k, v, tf, anno, fine, k, EA, da))
with zipfile.ZipFile('report/UBS_R112_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n in sorted(out): z.writestr(n, out[n])
for n in sorted(out): print(n, hashlib.sha256(out[n]).hexdigest()[:16].upper(), len(out[n]))
open('report/UBS_NOTTE/JOBS_R112.csv', 'w', newline='').write('\r\n'.join(rows) + '\r\n')
print(len(rows) - 1, 'passate')
