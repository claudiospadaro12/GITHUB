#!/usr/bin/env python3
"""R71: BK_TSLA A e B (famiglia 'volatility', Tesla H1) con chiusura giornaliera: SI PUO MIGLIORARE? Leve UNA ALLA VOLTA su 5 parametri (minSize, AtrPeriod, DevFactor, Exit_stop, Exit_limit) a -20%/+20%
(arrotondati al passo del set; AtrPeriod di BKA = 2: valori 1 e 3). Finestra A (2021-2023, la debole di R66: BKA 1,195 e BKB 1,15), versioni S (chiusura 20:50 BCM) e I (21:50) come R66; 4 controlli
(A00S, A00I, B00S, B00I) per riprodurre R66. 2 set x (10 leve + 1 controllo) x 2 versioni = 44 passate. La finestra B 2024-26 NON si usa qui: serve da conferma indipendente (R72) per le leve candidate.
Zip: UBS_R71_SET.zip (4 set byte-identici a UBS_R66_SET.zip)."""
import os, re, zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
Z = 'UBS_R71_SET.zip'
src = zipfile.ZipFile('../report/UBS_R66_SET.zip')
zp = '../report/' + Z
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as zo:
    for k in ('BKA', 'BKB'):
        for v in 'SI':
            n = 'R66_%s_%s.set' % (k, v); zo.writestr(n, src.read(n))
def get(k):
    t = src.read('R66_%s_S.set' % k).decode('utf-16'); d = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)=([^|\r\n]*)', l.strip())
        if m: d[m.group(1)] = m.group(2)
    return d
PAR = [('minSize', 'i', 500), ('AtrPeriod', 'i', 1), ('DevFactor', 'd', None), ('Exit_stop', 'i', 1), ('Exit_limit', 'i', 1)]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']; MAP = []
for key, k in (('A', 'BKA'), ('B', 'BKB')):
    P = get(k)
    for ver in 'SI':
        out.append(';'.join(('%s00%s' % (key, ver), Z, 'R66_%s_%s.set' % (k, ver), 'TSLAD_T', 'H1', '2021', '2024.01.01', 'R71_%s00' % key, 'StartLots=10:d', '1')))
    n = 0
    for p, ty, q in PAR:
        v0 = float(P[p])
        for d in (-0.2, 0.2):
            n += 1; v = v0 * (1 + d)
            if p == 'AtrPeriod' and v0 <= 5: nv = int(v0 + (1 if d > 0 else -1))
            elif ty == 'i': nv = int(round(v / q) * q)
            else: nv = round(v, 1)
            lid = '%s%02d' % (key, n); MAP.append((key, k, lid, p, d, P[p], nv))
            for ver in 'SI':
                out.append(';'.join(('%s%s' % (lid, ver), Z, 'R66_%s_%s.set' % (k, ver), 'TSLAD_T', 'H1', '2021', '2024.01.01', 'R71_' + lid, 'StartLots=10:d|%s=%s:%s' % (p, nv, ty), '1')))
assert len(out) - 1 == 44, len(out)
open('../report/UBS_NOTTE/JOBS_R71.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
open('../report/UBS_NOTTE/LEVE_R71.csv', 'w', encoding='utf-8', newline='\n').write('set;leva;parametro;delta;controllo;valore\n' + '\n'.join('%s;%s;%s;%+.0f%%;%s;%s' % (k, l, p, d * 100, c, nv) for _, k, l, p, d, c, nv in MAP) + '\n')
print(len(out) - 1, 'job'); [print(m) for m in MAP]
