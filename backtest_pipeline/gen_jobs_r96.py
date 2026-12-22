#!/usr/bin/env python3
"""R96: i 43 set del portafoglio 'base 44' dell'app UBS Optimizer (zip UBS 44Strat_live portfolio.zip) -> 37 non-Bitcoin, byte identici, nel tester a tick reali dal 2026-07-01 al 2026-11-13,
con la configurazione del file MainEA live (Risk=123, MaxRiskPerStrategy 3,0, StartLots 0,01), deposito 10000. Uso: gen_jobs_r96.py <cartella con i .set estratti (Sets/)>"""
import os, re, sys, zipfile, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1]
E = {16385: 'H1', 16388: 'H4', 16408: 'D1', 5: 'M5', 15: 'M15'}
SYM = {'XAUUSD': 'XAUUSD', 'EURUSD': 'EURUSD', 'GBPUSD': 'GBPUSD', 'CHFJPY': 'CHFJPY', 'US30': 'U30USD_T', 'USTEC': 'NASUSD_T', 'US500': 'SPXUSD_T'}
def rd(p):
    b = open(p, 'rb').read(); return b[2:].decode('utf-16-le') if b[:2] == b'\xff\xfe' else b.decode('utf-8', 'ignore')
def g(t, k):
    m = re.search(r'^' + k + r'=([^|\r\n]*)', t, re.M); return m.group(1) if m else None
rows = []; skip = []; files = {}
for f in sorted(glob.glob(SRC + '/*.set')):
    n = os.path.basename(f); t = rd(f)
    s = g(t, 'ForceSymbol')
    if s not in SYM: skip.append((n, s)); continue
    rs = g(t, 'Run_Strategy')
    tf = E[int(float(g(t, 'ST1_Timeframe')))] if rs == '1' else E[int(float(g(t, 'VolTimeframe')))]
    job = re.sub(r'[^A-Za-z0-9]', '', n[:-4])
    rows.append(';'.join((job, 'UBS_R96_SET.zip', n, SYM[s], tf, '2026', '2026.11.13', 'R96', '', '4', 'Ultimate_Breakout_EA_FES_V9.99.ex5', '10000', '2026.07.01')))
    files[n] = open(f, 'rb').read()
assert len(rows) == 37 and len(set(r.split(';')[0] for r in rows)) == 37, (len(rows), skip)
assert len(skip) == 6 and all(x[1] == 'BTCUSD' for x in skip), skip
with open('../report/UBS_NOTTE/JOBS_R96.csv', 'w', encoding='utf-8', newline='\n') as fo:
    fo.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod;ea;deposito;da\n'); fo.write('\n'.join(rows) + '\n')
with zipfile.ZipFile('../report/UBS_R96_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n, b in sorted(files.items()): z.writestr(n, b)
print(len(rows), 'passate; esclusi', [x[0] for x in skip])
