#!/usr/bin/env python3
"""Set NOSTRI PROP/MEDIO/ALTO di B27 (ustec basa-2-7702, Nasdaq H1, motore S/R; set di terzi, promosso 6/6 in R102).
Uso: python3 backtest_pipeline/gen_set_b27.py [NOME]   (default provvisorio 'B27Nas': Claudio sceglie il nome PRIMA dell'uso)
Dall'originale B27.set (UBS_R100_SET.zip) cambiano SOLO: magic 997011/12/13, commento '<NOME> PROP/MEDIO/ALTO', StartLots,
hard SL 43500 (1,5 x Exit_stop 29000, stessa convenzione di NasLory), UseTradingTimeZones/KillOpen true, FridayEnd 20:30 BCM (FTMO/: 21:30),
ForceSymbol US100.cash nella cartella FTMO/. Risk=0 e KillPending=true erano gia nell'originale (lotto manuale = StartLots).
StartLots v1 PROVVISORI: 0,1 x obiettivo DD (3/6/10% di 80.000 = 2.400/4.800/8.000) / DD equity a 0,1 lotti stimato 150 USD
(R102: varianti 0,13-0,19% di 100.000, controllo chiuso 127). Il lotto reale puo scalare col prezzo (lezione NasLory): serve R103."""
import os, re, sys, zipfile, io
NOME = sys.argv[1] if len(sys.argv) > 1 else 'B27Nas'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
b = zipfile.ZipFile('report/UBS_R100_SET.zip').read('B27.set'); assert b[:2] == b'\xff\xfe'; T0 = b[2:].decode('utf-16-le')
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
def get(t, key): return re.search(r'^' + re.escape(key) + r'=([^|\r\n]*)', t, re.M).group(1)
def wr(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
stop = float(get(T0, 'Exit_stop')); assert stop == 29000 and get(T0, 'Risk') == '0' and get(T0, 'KillPending') == 'true' and get(T0, 'useVirtualStops') == '1'
DIST = int(round(stop * 1.5 / 50.0) * 50)
DD01 = 150.0
PROF = (('PROP', 0.03, 997011), ('MEDIO', 0.06, 997012), ('ALTO', 0.10, 997013))
def build(prof, ob, magic, friday, sym):
    lots = round(0.1 * ob * 80000 / DD01, 1)
    t = setv(T0, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', '%s %s' % (NOME, prof)); t = setv(t, 'StartLots', '%g' % lots)
    t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % DIST)
    t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', friday); t = setv(t, 'ForceSymbol', sym)
    return t, lots
out = 'forward_demo/B27_SET_NOSTRI'
for prof, ob, magic in PROF:
    t, lots = build(prof, ob, magic, '20:30', 'USTEC'); wr('%s/%s_%s.set' % (out, NOME, prof), t)
    t, _ = build(prof, ob, magic, '21:30', 'US100.cash'); wr('%s/FTMO/%s_%s.set' % (out, NOME, prof), t)
    print(prof, 'StartLots', lots, 'magic', magic)
print('hard SL', DIST)
