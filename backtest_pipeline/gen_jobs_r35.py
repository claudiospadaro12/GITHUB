#!/usr/bin/env python3
"""R35 (A/B/C): varianti NOSTRE dei set oro utilizzabili di R34A (pacchetto TMGM di malek). Per ogni set: 6 varianti congiunte +-20% (seed 20261207+indice) sui 10 parametri del motore S/R (stessa lista di R19/R22d/R31), finestre A 1 minuto 2004-2011, B 1 minuto 2012-2019, T tick reali 2025-01..2026-11; il controllo si rilancia solo su T (verifica di riproduzione), A e B del controllo = R34A (stesse condizioni: deposito 100000, 0,1 lotti).
Uso: python3 gen_jobs_r35.py   -> JOBS_R35A/B/C.csv (zip dei set: UBS_R34_SET.zip, gia sul Desktop da R34)"""
import re, random
Z = 'UBS_R34_SET.zip'
SETS = {'A': [('S1', 'XAUUSD_H1_ndre_h', 'H1'), ('S2', 'XAUUSD_H1_up2k_kp_goldreaper_8006', 'H1'), ('S3', 'XAUUSD_D1_up2k_kp_goldnew_a_32401', 'D1'), ('S4', 'XAUUSD_D1_v7_liveport_d', 'D1')],
        'B': [('S5', 'XAUUSD_D1_22y2k_goldtradepro_a_9001', 'D1'), ('S6', 'XAUUSD_Zairex_c', 'D1')],
        'C': [('S7', 'XAUUSD_D1_22y2k_kp_goldnew_c_32403', 'D1'), ('S8', 'XAUUSD_D1_v7_goldtradepro_a', 'D1'), ('S9', 'XAUUSD_H1_22y2k_kp_goldreaper_8005', 'H1'), ('S10', 'XAUUSD_D1_daytradepro_main', 'D1')]}
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
def load(name):
    b = open('/tmp/claude-0/r34/s/' + name + '.set', 'rb').read()
    t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
    P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)=(-?[\d.]+)\s*$', l.strip())
        if m and m.group(1) in ATT: P[m.group(1)] = float(m.group(2))
    assert set(P) == set(ATT), (name, set(ATT) - set(P))
    return P
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
def val(k, v): return int(round(v)) if k in INT else round(v, 2)
W = (('A', '2004', '2012.01.01', '1'), ('B', '2012', '2020.01.01', '1'), ('T', '2025', '2026.11.13', '4'))
for tag, lst in SETS.items():
    rows = []; log = []
    for si, (sid, fn, tf) in enumerate(lst):
        P = load(fn); rng = random.Random(20261207 + 100 * ord(tag) + si)
        V = []
        for j in range(6):
            while True:
                imp = []; ch = 0
                for k in ATT:
                    nv = val(k, P[k] * (1 + rng.uniform(-0.2, 0.2)))
                    if nv != val(k, P[k]): ch += 1
                    imp.append(fmt(k, nv))
                if ch >= 5: break
            V.append('|'.join(imp))
        for v in range(7):
            for w, anno, fine, mod in W:
                if v == 0 and w != 'T': continue
                rows.append(';'.join(('%sV%d%s' % (sid, v, w), Z, fn + '.set', 'XAUUSD', tf, anno, fine, 'R35%s_%s_V%d' % (tag, sid, v), '' if v == 0 else V[v - 1], mod)))
        log.append((sid, fn, {k: P[k] for k in ATT}, V))
    with open('../report/UBS_NOTTE/JOBS_R35%s.csv' % tag, 'w', encoding='utf-8', newline='\n') as f:
        f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
    print('R35%s: %d passate' % (tag, len(rows)))
    for sid, fn, P, V in log:
        print(' ', sid, fn, P)
        for j, imp in enumerate(V, 1): print('    V%d' % j, imp)
