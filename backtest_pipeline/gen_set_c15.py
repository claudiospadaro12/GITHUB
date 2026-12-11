#!/usr/bin/env python3
"""Set NOSTRI PROP/MEDIO/ALTO di JP225 H1 C15 (Ba Sa, motore S/R; famiglia promossa 5/6 in R48). NOME DEFINITIVO ZoeNikkey (Claudio, 11/12/2026): commento e magic non si cambiano piu a set attivo.
Rispetto all'originale cambiano solo: magic 986011/12/13, commento '<NAME> PROP/MEDIO/ALTO', StartLots (v1 provvisorio da DD R47: 0,41% su 80.000 a StartLots 1 -> obiettivo 3/6/10% = 7,3 / 14,6 / 24,4),
Risk=0 (lotto manuale come nelle passate di R47; l'originale ha Risk=123 = max risk per strategy), ForceSymbol (BCM 225JPY; FTMO/ JP225.cash da verificare), hard SL 1200 punti BCM / 120000 punti FTMO (circa 1,5 x lo stop reale 1,21% del prezzo a 66.000: protezione da disastro),
UseTradingTimeZones/KillOpen true e FridayEnd 20:30 BCM (FTMO/: 21:30). NON provati nel tester con questi valori (R49 da fare). Il lotto reale scala col prezzo (0,4-1,0 a StartLots 1)."""
import os, re, sys
NAME = sys.argv[1] if len(sys.argv) > 1 else 'ZoeNikkey'
SRC = '/tmp/claude-0/r47set/JP225_H1_SupRes_C15.set'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
b = open(SRC, 'rb').read(); assert b[:2] == b'\xff\xfe'; T0 = b[2:].decode('utf-16-le')
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + val, t)
def get(t, key): return re.search(r'^' + re.escape(key) + r'=([^|\r\n]*)', t, re.M).group(1)
def wr(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
stop = float(get(T0, 'Exit_stop')); assert get(T0, 'useVirtualStops') == '1' and stop == 40000
# Misura R47 (11/12): lo stop reale e l'1,21% del prezzo (472 punti-indice a 39.000, 805 a 66.000), NON 40000 punti. Hard SL = circa 1,5 x lo stop a 66.000 = 1.200 punti-indice:
# BCM 225JPY point 1,0 -> 1200; FTMO JP225.cash point 0,01 -> 120000 (unita del parametro da confermare in R49).
DIST = {'225JPY': 1200, 'JP225.cash': 120000}
PROF = (('PROP', 7.3, 986011), ('MEDIO', 14.6, 986012), ('ALTO', 24.4, 986013))
def build(prof, lots, magic, friday, sym):
    t = setv(T0, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', NAME + ' ' + prof); t = setv(t, 'StartLots', '%g' % lots)
    t = setv(t, 'Risk', '0'); t = setv(t, 'ForceSymbol', sym)
    t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % DIST[sym])
    t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillOpen', 'true'); t = setv(t, 'FridayEnd', friday)
    assert get(t, 'KillPending') == 'true' and get(t, 'Time_Source') == '2'
    return t
out = 'forward_demo/C15_SET_NOSTRI'
for prof, lots, magic in PROF:
    wr('%s/%s_%s.set' % (out, NAME, prof), build(prof, lots, magic, '20:30', '225JPY'))
    wr('%s/FTMO/%s_%s.set' % (out, NAME, prof), build(prof, lots, magic, '21:30', 'JP225.cash'))
print('hard SL', DIST, sorted(os.listdir(out)))
