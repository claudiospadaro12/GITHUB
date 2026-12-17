#!/usr/bin/env python3
"""Set per il CONTO REALE BCM 10105439 (1.409 EUR), profilo P3 (17/12/2026): partono dai set MEDIO gia provati nel tester; cambiano SOLO i parametri del lotto
(Risk=0 = lotto manuale, StartLots = lotto fisso del profilo, AdjustLotsizeToVariableValues=false). Magic, commento, simbolo, orari e uscite restano quelli provati.
Uso: python3 gen_set_reale_p3.py   -> forward_demo/CONTO_REALE_P3/<Nome>_REALE.set + report/UBS_NOTTE/CONTO_REALE_P3_ELENCO.csv"""
import os, re, csv
BASE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(BASE)
FD = os.path.join(ROOT, 'forward_demo'); OUT = os.path.join(FD, 'CONTO_REALE_P3'); os.makedirs(OUT, exist_ok=True)
# nome, file sorgente, lotto, simbolo, tf, motore
SETS = [
 ('GoldenCla', 'R20_SET_NOSTRI_V3/GoldenCla_MEDIO.set', 0.01, 'XAUUSD', 'H1', 'UBS'),
 ('GoldenTommy', 'R20_SET_NOSTRI_V3/GoldenTommy_MEDIO.set', 0.01, 'XAUUSD', 'H4', 'UBS'),
 ('GoldenLory', 'R20_SET_NOSTRI_V3/GoldenLory_MEDIO.set', 0.01, 'XAUUSD', 'H1', 'UBS'),
 ('GoldenNiky', 'R20_SET_NOSTRI_V3/GoldenNiky_MEDIO.set', 0.01, 'XAUUSD', 'H4', 'UBS'),
 ('GoldenMax', 'R20_SET_NOSTRI_V3/GoldenMax_MEDIO.set', 0.02, 'XAUUSD', 'H1', 'UBS'),
 ('GoldenEmily', 'R20_SET_NOSTRI_V3/GoldenEmily_MEDIO.set', 0.02, 'XAUUSD', 'H1', 'UBS'),
 ('ArtuGolden', 'R37_SET_NOSTRI/ArtuGolden_MEDIO.set', 0.01, 'XAUUSD', 'D1', 'UBS'),
 ('ZoeGoldie', 'R37_SET_NOSTRI/ZoeGoldie_MEDIO.set', 0.01, 'XAUUSD', 'D1', 'UBS'),
 ('StefyGold', 'R37_SET_NOSTRI/StefyGold_MEDIO.set', 0.01, 'XAUUSD', 'H1', 'UBS'),
 ('GoldHarbor', 'R37_SET_NOSTRI/GoldHarbor_MEDIO.set', 0.01, 'XAUUSD', 'D1', 'UBS'),
 ('MaxGold', 'R37_SET_NOSTRI/MaxGold_MEDIO.set', 0.01, 'XAUUSD', 'H1', 'UBS'),
 ('ClauOro', 'R37_SET_NOSTRI/ClauOro_MEDIO.set', 0.01, 'XAUUSD', 'D1', 'UBS'),
 ('YenZoe', 'HANGSAN_SET_NOSTRI/YenZoe_MEDIO.set', 0.14, 'USDJPY', 'D1', 'UBS'),
 ('DowCla', 'DOWCLA_SET/DowCla_MEDIO.set', 0.2, 'U30USD', 'M15', 'UBS'),
 ('GinoLeoPro', 'GTP_SET_NOSTRI/GinoLeoPro_MEDIO.set', 0.02, 'XAUUSD', 'D1', 'UBS'),
 ('ReapKiraGold', 'REAPER_SET_NOSTRI/ReapKiraGold_MEDIO.set', 0.02, 'XAUUSD', 'H1', 'WIM'),
 ('MaxBotOro', 'GOLDBOT_SET_NOSTRI_V2/MaxBotOro_MEDIO.set', 0.01, 'XAUUSD', 'D1', 'WIM'),
]
def leggi(p):
    b = open(p, 'rb').read()
    if b[:2] in (b'\xff\xfe', b'\xfe\xff'): return b.decode('utf-16'), 'utf-16'
    return b.decode('ascii'), 'ascii'
def scrivi(p, t, enc):
    if enc == 'utf-16': open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
    else: open(p, 'wb').write(t.encode('ascii'))
def setval(t, key, new, exact_first=True):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)(\|\|[^\r\n]*)?', re.M)
    assert len(pat.findall(t)) == 1, (key, len(pat.findall(t)))
    return pat.sub(lambda m: m.group(1) + new + (m.group(3) or ''), t, count=1)
def lotfmt(x, mot): return '%.8f' % x if mot == 'WIM' else ('%.2f' % x)
rows = []
for nome, rel, lot, sym, tf, mot in SETS:
    t, enc = leggi(os.path.join(FD, rel))
    if mot == 'UBS':
        t = setval(t, 'Risk', '0')
        t = setval(t, 'StartLots', lotfmt(lot, mot))
        t = setval(t, 'AdjustLotsizeToVariableValues', 'false')
        # intervallo di ottimizzazione di StartLots: lo si allinea (solo se il set lo riporta con ||)
        t = re.sub(r'^(StartLots=[^|\r\n]*\|\|)([^|\r\n]*)(\|\|)([^|\r\n]*)(\|\|)([^|\r\n]*)(\|\|N)', lambda m: m.group(1) + lotfmt(lot, mot) + m.group(3) + m.group(4) + m.group(5) + lotfmt(lot, mot) + m.group(7), t, flags=re.M)
    else:
        for k in ('Risk',): t = setval(t, k, '0')
        t = setval(t, 'StartLots', lotfmt(lot, mot))
        if re.search(r'^AdjustLotsizeToVariableValues=', t, re.M): t = setval(t, 'AdjustLotsizeToVariableValues', '0')
    mg = re.search(r'^(?:ST1_MagicNumber|EA_MagicNumber)=(\d+)', t, re.M).group(1)
    _m = re.search(r'^(?:ST1_Comment|EA_Comment)=([^\r\n]*)', t, re.M); cm = _m.group(1) if _m else '(nessun commento nel set)'
    scrivi(os.path.join(OUT, nome + '_REALE.set'), t, enc)
    rows.append((nome, rel, lot, sym, tf, mot, mg, cm))
with open(os.path.join(ROOT, 'report/UBS_NOTTE/CONTO_REALE_P3_ELENCO.csv'), 'w', encoding='utf-8', newline='\n') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['nome', 'sorgente', 'lotto', 'simbolo', 'tf', 'motore', 'magic', 'commento']); w.writerows(rows)
print(len(rows), 'set scritti in', OUT)
