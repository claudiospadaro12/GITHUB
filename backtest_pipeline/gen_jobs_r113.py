#!/usr/bin/env python3
"""R113: petrolio P19, P24, P35, hard SL stretto (f x Exit_stop, f = 0,5/0,75/1,0/1,25) sui blocchi d (2021-08/2024) e k (09/2024-11/2026), a partire dai set F di R112.
Crea report/UBS_R113_SET.zip (12 set) e report/UBS_NOTTE/JOBS_R113.csv (24 passate)."""
import os, re, zipfile, hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
R112 = zipfile.ZipFile('report/UBS_R112_SET.zip')
SETS = [('19', 'H1', 100), ('24', 'H1', 90), ('35', 'D1', 180)]
FR = [('A', 0.5), ('B', 0.75), ('C', 1.0), ('D', 1.25)]
BLK = [('d', '2021', '2024.08.31', '2021.01.01'), ('k', '2024', '2026.11.13', '2024.09.01')]
EA = 'Ultimate_Breakout_EA_WSC_V9.5.ex5'
def rd(b): assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def wr(t): return b'\xff\xfe' + t.encode('utf-16-le')
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M); assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
out = {}; rows = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea;deposito;da']
for k, tf, es in SETS:
    F = rd(R112.read('R112_P%s_F.set' % k)); assert re.search(r'^Exit_stop=%d\|' % es, F, re.M)
    assert re.search(r'^VirtualSL_Safety_Hardstop_dist=0\|', F, re.M)
    for c, f in FR:
        hv = int(es * f)
        out['R113_P%s_%s.set' % (k, c)] = wr(setv(F, 'VirtualSL_Safety_Hardstop_dist', str(hv)))
        for blk, anno, fine, da in BLK:
            rows.append('W%s%s%s;UBS_R113_SET.zip;R113_P%s_%s.set;USOILD_T;%s;%s;%s;R113_P%s;;1;%s;100000;%s' % (k, c, blk, k, c, tf, anno, fine, k, EA, da))
        print('P%s %s hard=%d' % (k, c, hv))
with zipfile.ZipFile('report/UBS_R113_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n in sorted(out): z.writestr(n, out[n])
for n in sorted(out): print(n, hashlib.sha256(out[n]).hexdigest()[:16].upper(), len(out[n]))
open('report/UBS_NOTTE/JOBS_R113.csv', 'w', newline='').write('\r\n'.join(rows) + '\r\n')
print(len(rows) - 1, 'passate')
