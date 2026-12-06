#!/usr/bin/env python3
"""R31: varianti NOSTRE di nas100_H1_L (USTEC H1, Nasdaq, set di Wim; unico set di R30 che passa i cancelli): controllo + 6 varianti congiunte +-20% sui 10 parametri del motore S/R (stessa lista di R19/R22d), seed 20261207.
Finestre: W 1 minuto 2024.01.01-2026.11.13 (clone NASUSD_T, dati dal 26/09/2024), T tick reali 2025.01.01-2026.11.13 (NASUSD_T), L 1 minuto 2015.01.01-2020.01.01 su NASUSD_EXT_T (storico lungo FUORI dall'IS di Wim 2020-23; spread 0: confronto solo RELATIVO fra variante e controllo). 7 x 3 = 21 passate.
Il set e' NaL_N.set dentro UBS_R30_SET.zip (gia sul Desktop dopo R30: nessun file nuovo)."""
import re, random
FN = 'NaL_N.set'
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
b = open('/tmp/claude-0/r31set/' + FN, 'rb').read(); t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)\s*=\s*(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))  # valore, start, passo
assert set(P) == set(ATT), set(ATT) - set(P)
def snap(k, v, st, step):
    v = st + round((v - st) / step) * step if step else v
    return int(round(v)) if k in INT else round(v, 2)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
rng = random.Random(20261207); V = []
for j in range(6):
    while True:
        imp = []; ch = 0
        for k, (v, st, step) in P.items():
            nv = snap(k, v * (1 + rng.uniform(-0.2, 0.2)), st, step)
            if nv != (int(round(v)) if k in INT else round(v, 2)): ch += 1
            imp.append(fmt(k, nv))
        if ch >= 6: break
    V.append('|'.join(imp))
# (finestra, anno, fine, modello, simbolo)
W = (('W', '2024', '2026.11.13', '1', 'NASUSD_T'), ('T', '2025', '2026.11.13', '4', 'NASUSD_T'), ('L', '2015', '2020.01.01', '1', 'NASUSD_EXT_T'))
with open('../report/UBS_NOTTE/JOBS_R31.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n')
    for v in range(7):
        for w, anno, fine, mod, sym in W:
            f.write(';'.join(('N%d%s' % (v, w), 'UBS_R30_SET.zip', FN, sym, 'H1', anno, fine, 'R31_V%d' % v, '' if v == 0 else V[v - 1], mod)) + '\n')
print('controllo =', {k: P[k][0] for k in P})
for j, imp in enumerate(V, 1): print(' V%d' % j, imp)
