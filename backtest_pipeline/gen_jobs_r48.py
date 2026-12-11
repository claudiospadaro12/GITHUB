#!/usr/bin/env python3
"""R48: varianti NOSTRE di JP225 H1 C11 e C15 (Ba Sa, motore S/R): per ciascun set controllo (V0) + 6 varianti congiunte +-20% sui 10 parametri del motore (stessa lista di R31), seed 20261211.
Valori entro il range dell'ottimizzatore del set (start..stop del file .set). Finestre come R47: A 1 minuto 2024.01.01-2026.11.13 (225JPY), T tick 2025.01.01-2026.11.13 (225JPY), X 1 minuto 2019.01.01-2021.01.01 (225JPY_EXT, solo relativo). 2 set x 7 x 3 = 42 passate.
I set sono dentro UBS_R47_SET.zip (gia sul Desktop dopo R47: nessun file nuovo). StartLots=1 come R47."""
import re, random
SETS = {'C11': 'JP225_H1_SupRes_C11.set', 'C15': 'JP225_H1_SupRes_C15.set'}
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = set(ATT) - {'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size'}
INT = set(ATT)  # nei set JP225 tutti i valori sono interi (punti)
rng = random.Random(20261211); rows = []; out = []
for tag, fn in SETS.items():
    b = open('/tmp/claude-0/r47set/' + fn, 'rb').read(); t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
    P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)\s*=\s*(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|', l.strip())
        if m and m.group(1) in ATT: P[m.group(1)] = tuple(float(m.group(i)) for i in (2, 3, 4, 5))  # valore, start, passo, stop
    assert set(P) == set(ATT), (tag, set(ATT) - set(P))
    def snap(v, st, step, sp):
        v = st + round((v - st) / step) * step if step else v
        return int(round(min(max(v, st), sp)))
    V = []
    for j in range(6):
        while True:
            imp = []; ch = 0
            for k, (v, st, step, sp) in P.items():
                nv = snap(v * (1 + rng.uniform(-0.2, 0.2)), st, step, sp)
                if nv != int(round(v)): ch += 1
                imp.append('%s=%d:i' % (k, nv))
            if ch >= 6: break
        V.append('|'.join(imp))
    out.append((tag, {k: int(P[k][0]) for k in P}, V))
    W = (('A', '2024', '2026.11.13', '1', '225JPY'), ('T', '2025', '2026.11.13', '4', '225JPY'), ('X', '2019', '2021.01.01', '1', '225JPY_EXT'))
    for v in range(7):
        for w, anno, fine, mod, sym in W:
            imp = 'StartLots=1:d' + ('' if v == 0 else '|' + V[v - 1])
            rows.append(';'.join(('%s%d%s' % (tag[1:], v, w), 'UBS_R47_SET.zip', fn, sym, 'H1', anno, fine, 'R48_%s_V%d' % (tag, v), imp, mod)))
with open('../report/UBS_NOTTE/JOBS_R48.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'job')
for tag, c, V in out:
    print(tag, 'controllo', c)
    for j, imp in enumerate(V, 1): print('  V%d' % j, imp)
