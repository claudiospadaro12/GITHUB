#!/usr/bin/env python3
"""R58: zip per il tester dei set R57 (+ controlli MEDIO_H solo hard SL). Derivato da gen_set_r57.py: set NOSTRI PROP/MEDIO/ALTO di G50561 e Zairex_MT5_longterm_O (oro H1, promossi da R56/R57).
Uso: python3 backtest_pipeline/gen_set_r57.py [NOME_G50561] [NOME_LONGTERM_O]   (default: nomi PROVVISORI; Claudio sceglie PRIMA dell'uso)
Cambiano SOLO: EA_MagicNumber, EA_Comment, Risk=0 (lotto manuale = come nel tester), StartLots (v1 = 0,1 x obiettivo 3/6/10% / DD massimo misurato a 0,1 lotti riportato a 80.000),
VirtualSL_Safety_Hardstop_dist (1,5 x Exit_stop, a 50), UseTradingTimeZones/KillPending/KillOpen = true e FridayEnd 20:30 (BCM) / 21:30 (cartella FTMO). Originali in /tmp/claude-0/r34/s/ (UBS_R34_SET.zip)."""
import csv, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
S = os.environ.get('SETDIR', '/tmp/claude-0/r34/s/')
N1 = sys.argv[1] if len(sys.argv) > 1 else 'LoryXau'; N2 = sys.argv[2] if len(sys.argv) > 2 else 'EmilyXau'
# (nome, file originale, base magic, DD massimo a 0,1 lotti su 100.000 [max blocchi A,B R56 + C,T R34C])
SETS = [(N1, 'XAUUSD_G50561', 993010, max(1.63204, 1.16898, 0.77646, 0.73554)),
        (N2, 'XAUUSD_Zairex_MT5_longterm_O', 993020, max(2.34791, 1.66917, 1.31167, 0.34666))]
OUT = 'forward_demo/R57_SET_NOSTRI'; TEST = '/tmp/claude-0/r58set'
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M); assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + str(val), t)
def get(t, key): return re.search(r'^' + re.escape(key) + r'=([^|\r\n]*)', t, re.M).group(1)
def wr(p, t): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
rows = []
for nome, f, mb, ddm in SETS:
    t = open(S + f + '.set', 'rb').read().decode('utf-16')
    assert get(t, 'useVirtualStops') == '1' and get(t, 'Time_Source') == '2' and get(t, 'ForceSymbol') == 'XAUUSD'
    hard = int(round(float(get(t, 'Exit_stop')) * 1.5 / 50.0) * 50); dd80 = ddm * 100000 / 80000.0
    for j, (prof, tgt) in enumerate((('PROP', 3), ('MEDIO', 6), ('ALTO', 10)), 1):
        lots = max(round(0.1 * tgt / dd80, 2), 0.01)
        x = setv(t, 'EA_MagicNumber', mb + j); x = setv(x, 'EA_Comment', '%s %s' % (nome, prof)); x = setv(x, 'Risk', '0')
        x = setv(x, 'StartLots', '%.2f' % lots); x = setv(x, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % hard)
        for k in ('UseTradingTimeZones', 'KillPending', 'KillOpen'): x = setv(x, k, 'true')
        wr('%s/%s_%s.set' % (OUT, nome, prof), setv(x, 'FridayEnd', '20:30'))
        wr('%s/FTMO/%s_%s.set' % (OUT, nome, prof), setv(x, 'FridayEnd', '21:30'))
        if prof == 'MEDIO':   # controllo: solo hard SL, senza chiusura del venerdi (le altre regole come l'originale)
            h = setv(t, 'EA_MagicNumber', mb + j); h = setv(h, 'EA_Comment', '%s %s' % (nome, prof)); h = setv(h, 'Risk', '0')
            h = setv(h, 'StartLots', '%.2f' % lots); h = setv(h, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % hard)
            wr('%s/TEST_%s_MEDIO_H.set' % (TEST, nome), h)
        rows.append((nome, prof, mb + j, '%.2f' % lots, hard, round(dd80, 3)))
import zipfile
zp = 'report/UBS_R58_SET.zip'
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, *_ in SETS:
        for p in ('PROP', 'MEDIO', 'ALTO'): z.write('%s/%s_%s.set' % (OUT, n, p), '%s_%s.set' % (n, p))
        z.write('%s/TEST_%s_MEDIO_H.set' % (TEST, n), 'TEST_%s_MEDIO_H.set' % n)
print(len(rows), 'set; zip', zp)
