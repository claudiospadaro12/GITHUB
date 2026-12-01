#!/usr/bin/env python3
"""R10: perturbazioni +-20% (un parametro alla volta) + 6 varianti congiunte per EURUSD J008 e USDJPY J037 (Daytrade Pro singola coppia). Hold-out 2005-12 a 1 minuto. Seed fisso."""
import re, random, zipfile, csv
SETS = {'E': ('J008_EURUSD_D1_DaytradePro_EURUSD.set', 'EURUSD'), 'U': ('J037_USDJPY_D1_DaytradePro_USDJPY.set', 'USDJPY')}
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_Expiration_hours'}
z = zipfile.ZipFile('/tmp/claude-0/UBS_NOTTE_SET.zip')
def params(fn):
    b = z.read(fn); t = b.decode('utf-16') if b[:2] == b'\xff\xfe' else b.decode('utf-8', 'replace'); out = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|Y$', l.strip())
        if m: out[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(5)))
    return out
def fmt(k, v): return '%s=%s:%s' % (k, int(round(v)) if k in INT else ('%g' % round(v, 1)), 'i' if k in INT else 'd')
def clamp(k, v, lo, hi):
    v = min(max(v, lo), hi); return round(v) if k in INT else round(v, 1)
rows = []; rng = random.Random(20261201)
for tag, (fn, sym) in SETS.items():
    P = params(fn); n = 0
    rows.append(('Q%s00A' % tag, fn, sym, 'R10_BASE_%s' % tag, ''))
    for k, (v, lo, hi) in P.items():
        if v == 0: continue
        for lab, f in (('m', 0.8), ('p', 1.2)):
            nv = clamp(k, v * f, lo, hi)
            if nv == (round(v) if k in INT else round(v, 1)): continue
            n += 1; rows.append(('Q%s%02dA' % (tag, n), fn, sym, 'R10_PERT_%s_%s' % (k, lab), fmt(k, nv)))
    for j in range(1, 7):
        while True:
            imp = []; ch = 0
            for k, (v, lo, hi) in P.items():
                if v == 0: continue
                nv = clamp(k, v * (1 + rng.uniform(-0.2, 0.2)), lo, hi)
                if nv != (round(v) if k in INT else round(v, 1)): ch += 1
                imp.append(fmt(k, nv))
            if ch >= 6: break
        rows.append(('Q%sJ%dA' % (tag, j), fn, sym, 'R10_JOINT_%s_%d' % (tag, j), ';'.join(imp)))
with open('../report/UBS_NOTTE/JOBS_R10.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp\n')
    for job, fn, sym, g, imp in rows: f.write(';'.join((job, 'UBS_NOTTE_SET.zip', fn, sym, 'D1', '2005', '2013.01.01', g, imp)) + '\n')
print(len(rows), {t: sum(r[0][1] == t for r in rows) for t in SETS})
