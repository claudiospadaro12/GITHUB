#!/usr/bin/env python3
"""Genera righe/TESTER_ICHIMOKU_ANNI.ps1 (da TESTER_ICHIMOKU.ps1): una sola corsa, 1 minuto OHLC XAUUSD H1 dal 2004-01-01 al 2015-01-01. Riga corta: report/RIGA_ICHIMOKU_ANNI.txt. Uso: gen_tester_ichimoku_anni.py <PIN_COMMIT_CON_IL_PS1>"""
import sys, os, re, hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('righe/TESTER_ICHIMOKU.ps1', encoding='utf-8').read()
a = "Corsa 4 'TICK' 240 '2024.07.10' '2026.11.01'\nif($script:ok){ Corsa 1 'M1' 60 '2024.07.10' '2026.11.01' }\nif($script:ok){ Corsa 1 'M1LUNGO' 150 '2015.01.01' '2024.07.01' }"
assert s.count(a) == 1
s = s.replace(a, "Corsa 1 'M1ANNI' 200 '2004.01.01' '2015.01.01'")
s = s.replace('ICHIMOKU', 'ICHIMOKUANNI').replace('ichimoku_', 'ichimokuanni_').replace("'ichimoku'", "'ichimokuanni'")
s = re.sub(r'^# Installa e COMPILA.*$', "# Installa e COMPILA Gold_Ichimoku_TK_ATR_EA.mq5 (+ include solo se assente) nel terminale PRINCIPALE BCM e lancia UNA corsa nel Strategy Tester: XAUUSD H1, 1 minuto OHLC, 01/01/2004-01/01/2015 (gli anni non coperti dal test a tick e dalla storia lunga). Default dell'EA. Zip sul Desktop. Non apre ordini sul conto.", s, count=1, flags=re.M)
assert 'GoldenArtu' not in s and 'Artu' not in s
open('righe/TESTER_ICHIMOKU_ANNI.ps1', 'w', encoding='utf-8', newline='\n').write(s)
h = hashlib.sha256(open('righe/TESTER_ICHIMOKU_ANNI.ps1', 'rb').read()).hexdigest().upper(); print('sha', h)
if len(sys.argv) > 1:
    pin = sys.argv[1]
    r = open('../report/RIGA_ICHIMOKU_TICK.txt', encoding='ascii').read().strip()
    r = re.sub(r"\$PIN='[0-9a-f]{40}'", "$PIN='%s'" % pin, r); r = re.sub(r"\$SHA='[0-9A-F]{64}'", "$SHA='%s'" % h, r)
    r = r.replace('TESTER_ICHIMOKU', 'TESTER_ICHIMOKU_ANNI').replace('MARCATORE_TESTER_ICHIMOKU_ANNI_v1', 'MARCATORE_TESTER_ICHIMOKUANNI_v1')
    assert pin in r and h in r
    open('../report/RIGA_ICHIMOKU_ANNI.txt', 'w', encoding='ascii', newline='\n').write(r + '\n'); print('riga corta ok')
