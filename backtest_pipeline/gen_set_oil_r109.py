#!/usr/bin/env python3
"""R109: crea report/UBS_R109_SET.zip (P19, P20, P35 di R91 byte-identici + versioni F con chiusura del venerdi) e report/UBS_NOTTE/JOBS_R109.csv."""
import os, re, zipfile, hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SRC = zipfile.ZipFile('report/UBS_R91_SET.zip')
SETS = {'19': 'P19_ubs-xti-h1-c-fixedlotMOD02.set', '20': 'P20_ubs-xti-h1-f-fixedMODH1.set', '35': 'P35_XTIUSD_DAILY_n.set'}
TF = {'19': 'H1', '20': 'H1', '35': 'D1'}
def rd(b): assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def wr(t): return b'\xff\xfe' + t.encode('utf-16-le')
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M); assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
out = {}; orig = {}
for k, n in SETS.items():
    b = SRC.read(n); orig[k] = b; out[n] = b
    t = rd(b)
    # variante F: chiusura del venerdi 20:30 BCM (stesse 3 righe di R25/R37; KillPending era gia true) 
    for key, val in (('UseTradingTimeZones', 'true'), ('KillPending', 'true'), ('KillOpen', 'true'), ('FridayEnd', '20:30')): t = setv(t, key, val)
    out['R109_P%s_F.set' % k] = wr(t)
with zipfile.ZipFile('report/UBS_R109_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n in sorted(out): z.writestr(n, out[n])
rows = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for k, n in SETS.items():
    tf = TF[k]; g = 'R109_P' + k
    rows.append('C%s;UBS_R109_SET.zip;%s;USOIL;%s;2024;2026.11.13;%s;;1' % (k, n, tf, g))   # controllo = R91 (1 minuto 2024-26)
    rows.append('T%s;UBS_R109_SET.zip;%s;USOIL;%s;2025;2026.11.13;%s;;4' % (k, n, tf, g))   # tick reali
    rows.append('U%s;UBS_R109_SET.zip;%s;USOIL;%s;2025;2026.11.13;%s;;1' % (k, n, tf, g))   # 1 minuto stessa finestra
    rows.append('F%s;UBS_R109_SET.zip;R109_P%s_F.set;USOIL;%s;2025;2026.11.13;%s;;4' % (k, k, tf, g))  # venerdi, tick
open('report/UBS_NOTTE/JOBS_R109.csv', 'w', newline='').write('\r\n'.join(rows[:1] + sorted(rows[1:], key=lambda r: r.split(';')[0][0] + r.split(';')[0][1:])) + '\r\n')
for n in sorted(out): print(n, hashlib.sha256(out[n]).hexdigest()[:16].upper(), len(out[n]))
