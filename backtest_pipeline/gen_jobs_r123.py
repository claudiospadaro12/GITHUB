#!/usr/bin/env python3
"""R123: DaxZoe (DAX_M15_a di Wim, ORB Master DAX), set MEDIO di R122 (DaxA_M_A/B, byte identici a R122): si puo migliorare? Leve UNA ALLA VOLTA.
9 parametri numerici a -20% e +20% (override -Imposti) + la FINE della finestra oraria a -30 e +30 minuti (set dedicati nello zip) = 10 parametri, 20 leve.
Versioni A (orari -1 h, ora solare USA) e B (-2 h, ora legale USA) sulla stessa finestra; in analisi si tiene la versione giusta per data d'ingresso.
Finestra L: DAXD_T (Dukascopy) 1 minuto 2019-2025. Piu 2 controlli (C0A, C0B) = 42 passate."""
import os, re, zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def rd(b): assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def wr(t): return b'\xff\xfe' + t.encode('utf-16-le')
zin = zipfile.ZipFile('../report/UBS_R122_SET.zip')
base = {v: zin.read('DaxA_M_%s.set' % v) for v in 'AB'}
Z = 'UBS_R123_SET.zip'
ATT = ['ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start', 'Exit_TrailTP_size']
INT = {'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
P = {}
t = rd(base['A'])
for l in t.splitlines():
    m = re.match(r'(\w+)=(-?[\d.]+)(\|\|.*)?\s*$', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = float(m.group(2))
assert set(P) == set(ATT), (set(ATT) - set(P))
def shift_end(b, minutes):
    tx = rd(b)
    def f(m):
        h, mi = int(m.group(2)[:2]), int(m.group(2)[3:]); tot = h * 60 + mi + minutes
        return '%s%02d:%02d' % (m.group(1), tot // 60, tot % 60)
    tx2, n = re.subn(r'^((?:Monday|Tuesday|Wednesday|Thursday|Friday)End=)(\d\d:\d\d)', f, tx, flags=re.M); assert n == 5, n
    return wr(tx2)
files = {'DaxA_M_A.set': base['A'], 'DaxA_M_B.set': base['B']}
for v in 'AB':
    files['DaxA_M_%s_Em30.set' % v] = shift_end(base[v], -30)
    files['DaxA_M_%s_Ep30.set' % v] = shift_end(base[v], +30)
with zipfile.ZipFile('../report/' + Z, 'w', zipfile.ZIP_DEFLATED) as zo:
    for n in sorted(files): zo.writestr(n, files[n])
SIM, ANNO, FINE, TF = 'DAXD_T', '2019', '2025.12.31', 'M15'
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']; MAP = []
for v in 'AB': out.append(';'.join(('C0' + v, Z, 'DaxA_M_%s.set' % v, SIM, TF, ANNO, FINE, 'R123_C0', '', '1')))
n = 0
for k in ATT:
    for d in (-0.2, 0.2):
        val = P[k] * (1 + d); nv = int(round(val)) if k in INT else round(val, 2)
        n += 1; lid = 'L%02d' % n; MAP.append((lid, k, '%+.0f%%' % (d * 100), P[k], nv))
        for v in 'AB':
            out.append(';'.join(('%s%s' % (lid, v), Z, 'DaxA_M_%s.set' % v, SIM, TF, ANNO, FINE, 'R123_' + lid, '%s=%s:%s' % (k, nv, 'i' if k in INT else 'd'), '1')))
for sfx, lab in (('Em30', 'fine finestra -30 min'), ('Ep30', 'fine finestra +30 min')):
    n += 1; lid = 'L%02d' % n; MAP.append((lid, 'FineFinestra', lab, '', sfx))
    for v in 'AB':
        out.append(';'.join(('%s%s' % (lid, v), Z, 'DaxA_M_%s_%s.set' % (v, sfx), SIM, TF, ANNO, FINE, 'R123_' + lid, '', '1')))
assert len(out) - 1 == 42, len(out) - 1
open('../report/UBS_NOTTE/JOBS_R123.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
open('../report/UBS_NOTTE/LEVE_R123.csv', 'w', encoding='utf-8', newline='\n').write('leva;parametro;delta;controllo;valore\n' + '\n'.join('%s;%s;%s;%s;%s' % m for m in MAP) + '\n')
print(len(out) - 1, 'job'); [print(m) for m in MAP]; print(sorted(files)); print({k: P[k] for k in ATT})
