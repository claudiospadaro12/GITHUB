#!/usr/bin/env python3
"""IU03 (UBS-US30-D1-IU03_Short-1, D1, solo short) variante V1 di R93 (seed 20261223), set PROP/MEDIO/ALTO, magic 996011/12/13.
Uso: gen_set_iu03.py [NOME]   (NOME definitivo 'DowMax' (Claudio, 23/12): Claudio lo sceglie PRIMA dell'uso; cambia solo il commento e i nomi file)
Scelta della variante (regola scritta DOPO aver visto R93, dichiarata): massimo del PF minimo fra W1, W2, tick; a parita il DD equity massimo piu basso.
V1 1,54 (DD 85,47), V2 1,54 (DD 117,20), V5 1,45, controllo 1,41 -> V1.
Lotti v1 = 0,1 x obiettivo DD 3/6/10% di 80.000 / DD equity massimo di V1 a 0,1 lotti (85,47 USD, il peggiore fra W1 80,42, W2 85,47, tick 50,49): 2,81 / 5,62 / 9,36.
Lotto fisso (Risk=0), NON provato con questi lotti (serve R94: il lotto reale puo scalare col prezzo, vedi ScalpTommy 0,63-0,90 x StartLots).
Hard SL = 1,5 x Exit_stop (57987); venerdi: UseTradingTimeZones/KillPending/KillOpen true, FridayEnd 20:30 BCM / 21:30 FTMO."""
import os, re, sys, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
NOME = sys.argv[1] if len(sys.argv) > 1 else 'DowMax'
z = zipfile.ZipFile('report/UBS_R92_SET.zip'); b = z.read('UBS-US30-D1-IU03_Short-1.set'); assert b[:2] == b'\xff\xfe'
T0 = b[2:].decode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
V1 = {'ST1_HL_strength_L': '1', 'ST1_HL_strength_R': '5', 'ST1_countback': '19', 'ST1_MinDist_to_HL': '4370', 'ST1_UpDiff': '-673', 'ST1_DownDiff': '-1186',
      'Exit_stop': '38658', 'Exit_limit': '14844', 'Exit_TrailSL_size': '8042', 'Exit_TrailSL_Start': '4874'}
PR = {'PROP': (2.81, 996011), 'MEDIO': (5.62, 996012), 'ALTO': (9.36, 996013)}
def build(pf, ftmo):
    lots, magic = PR[pf]; t = T0
    for k, v in V1.items(): t = setv(t, k, v)
    t = setv(t, 'EA_MagicNumber', str(magic)); t = setv(t, 'EA_Comment', NOME + ' ' + pf); t = setv(t, 'StartLots', '%g' % lots)
    t = setv(t, 'VirtualSL_Safety_Hardstop_dist', '57987.00000000')
    t = setv(t, 'UseTradingTimeZones', 'true'); t = setv(t, 'KillPending', 'true'); t = setv(t, 'KillOpen', 'true')
    t = setv(t, 'FridayEnd', '21:30' if ftmo else '20:30'); t = setv(t, 'ForceSymbol', 'US30.cash' if ftmo else 'U30USD')
    return t
for ftmo in (False, True):
    d = 'forward_demo/DOWMAX_SET' + ('/FTMO' if ftmo else ''); os.makedirs(d, exist_ok=True)
    for pf in PR: open('%s/%s_%s.set' % (d, NOME, pf), 'wb').write(b'\xff\xfe' + build(pf, ftmo).encode('utf-16-le'))
print('ok')
