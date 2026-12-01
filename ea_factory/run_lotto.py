#!/usr/bin/env python3
"""Esegue in sequenza (il contatore non e' concorrente) tutte le specifiche di una cartella e riassume. Uso: python3 run_lotto.py specs/lotto1"""
import sys, glob, subprocess, re, os
d = sys.argv[1]; out = []
for f in sorted(glob.glob(os.path.join(d, '*.json'))):
    r = subprocess.run([sys.executable, 'tribunale.py', f], capture_output=True, text=True).stdout
    g = lambda p: (re.search(p, r) or [None, '?'])[1]
    rows = re.findall(r'\| (IS|OOS|HO[^|]*) \| (\d+) \| ([\d.]+|inf) \|', r)
    out.append((os.path.basename(f)[:-5], g(r'ESITO: (\w+)'), [(a[:2], b, c) for a, b, c in rows]))
    print(out[-1], flush=True)
