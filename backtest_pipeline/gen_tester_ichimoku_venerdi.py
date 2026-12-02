#!/usr/bin/env python3
"""Genera righe/TESTER_ICHIMOKU_VENERDI.ps1 (derivato da TESTER_ICHIMOKU.ps1): installa e compila la v3.10 e prova il preset Venerdi. Uso: gen_tester_ichimoku_venerdi.py <PIN_FILE_40>"""
import sys, hashlib, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PINF = sys.argv[1]
def sha(b): return hashlib.sha256(b).hexdigest().upper()
def gitshow(f): return subprocess.run(['git', 'show', PINF + ':' + f], capture_output=True, cwd='..', check=True).stdout
ea, inc, pre = 'mql5/Experts/Gold_Ichimoku_TK_ATR_EA.mq5', 'mql5/Include/ABTG_PausaGuardian.mqh', 'mql5/Presets/Gold_Ichimoku_TK_Venerdi.set'
H = {f: sha(gitshow(f)) for f in (ea, inc, pre)}
assert sha(open('../' + ea, 'rb').read()) == H[ea] and b'FridayCloseHour' in gitshow(ea)
s = open('righe/TESTER_ICHIMOKU.ps1', encoding='utf-8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('MARCATORE_TESTER_ICHIMOKU_v1', 'MARCATORE_TESTER_ICHIMOKUVEN_v1')
a = s.index('$FILES=@('); b = s.index('\n', a)
s = s[:a] + ("$FILES=@( @{ src='%s'; dst=(Join-Path $DATI 'MQL5\\Experts\\Gold_Ichimoku_TK_ATR_EA.mq5'); h='%s'; solo=$false }, "
             "@{ src='%s'; dst=(Join-Path $DATI 'MQL5\\Include\\ABTG_PausaGuardian.mqh'); h='%s'; solo=$true }, "
             "@{ src='%s'; dst=(Join-Path $DATI 'MQL5\\Presets\\Gold_Ichimoku_TK_Venerdi.set'); h='%s'; solo=$false }, "
             "@{ src='%s'; dst=(Join-Path $DATI 'MQL5\\Profiles\\Tester\\Gold_Ichimoku_TK_Venerdi.set'); h='%s'; solo=$false } )") % (ea, H[ea], inc, H[inc], pre, H[pre], pre, H[pre]) + s[b:]
i0 = s.index("$PIN='") ; i1 = s.index("'", i0 + 6); s = s[:i0] + "$PIN='" + PINF + s[i1:]
R("'Expert=Gold_Ichimoku_TK_ATR_EA',", "'Expert=Gold_Ichimoku_TK_ATR_EA','ExpertParameters=Gold_Ichimoku_TK_Venerdi.set',")
s = s.replace("'ICHIMOKU_", "'ICHIMOKUVEN_")
R("if($script:ok){ Corsa 1 'M1LUNGO' 150 '2015.01.01' '2024.07.01' }", "if($script:ok){ Corsa 1 'M1LUNGO' 150 '2015.01.01' '2024.07.01' }\nif($script:ok){ Corsa 1 'M1ANNI' 150 '2004.01.01' '2015.01.01' }")
lines = s.split('\n'); lines[1] = "# Installa e COMPILA Gold_Ichimoku_TK_ATR_EA.mq5 v3.10 (chiusura del venerdi) + preset Gold_Ichimoku_TK_Venerdi.set (chiusura 20:30 server, niente ingressi dopo le 19:30; resto = default dell'EA, rischio 0,5%) nel terminale PRINCIPALE BCM, poi lancia nel Strategy Tester XAUUSD H1: TICK reali 2024-07-10 -> 2026-11-01, 1 minuto stessa finestra, 1 minuto 2015-01 -> 2024-07, 1 minuto 2004-01 -> 2015-01. Zip sul Desktop. Non apre ordini sul conto."
assert lines[0].startswith("# MARCATORE_TESTER_ICHIMOKUVEN_v1") and lines[1].startswith("# Installa")
s = '\n'.join(lines)
open('righe/TESTER_ICHIMOKU_VENERDI.ps1', 'w', encoding='utf-8', newline='\n').write(s); print('ps1 sha', sha(s.encode('utf-8')))
