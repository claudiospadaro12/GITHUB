#!/usr/bin/env python3
"""Genera righe/TESTER_ICHIMOKU.ps1 (derivato da TESTER_GOLDENARTU.ps1) e la riga corta report/RIGA_ICHIMOKU_TICK.txt. Uso: gen_tester_ichimoku.py <PIN_FILE_40> """
import sys, re, hashlib, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PINF = sys.argv[1]
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest().upper()
s = open('righe/TESTER_GOLDENARTU.ps1', encoding='utf-8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
hEA = sha('../mql5/Experts/Gold_Ichimoku_TK_ATR_EA.mq5'); hINC = sha('../mql5/Include/ABTG_PausaGuardian.mqh')
# i file all'indirizzo PIN devono avere questi SHA
for f, h in (('mql5/Experts/Gold_Ichimoku_TK_ATR_EA.mq5', hEA), ('mql5/Include/ABTG_PausaGuardian.mqh', hINC)):
    g = subprocess.run(['git', 'show', PINF + ':' + f], capture_output=True, cwd='..').stdout; assert hashlib.sha256(g).hexdigest().upper() == h, f
R('MARCATORE_TESTER_GOLDENARTU_v1', 'MARCATORE_TESTER_ICHIMOKU_v1')
a = s.index('$FILES=@('); b = s.index('\n', a)
s = s[:a] + ("$FILES=@( @{ src='mql5/Experts/Gold_Ichimoku_TK_ATR_EA.mq5'; dst=(Join-Path $DATI 'MQL5\\Experts\\Gold_Ichimoku_TK_ATR_EA.mq5'); h='%s'; solo=$false }, "
             "@{ src='mql5/Include/ABTG_PausaGuardian.mqh'; dst=(Join-Path $DATI 'MQL5\\Include\\ABTG_PausaGuardian.mqh'); h='%s'; solo=$true } )") % (hEA, hINC) + s[b:]
R("$PIN='5095c511bd7f3bec94e98e1ea1d1756ce24283b5'", "$PIN='%s'" % PINF)
R("if(Test-Path -LiteralPath $x.dst){ Copy-Item -LiteralPath $x.dst -Destination ($x.dst + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath $tmp -Destination $x.dst -Force; Write-Host ('Copiato: ' + $x.dst) -ForegroundColor Green",
  "if($x.solo -and (Test-Path -LiteralPath $x.dst)){ Write-Host ('Gia presente (non toccato): ' + $x.dst) -ForegroundColor Green; continue }; if(Test-Path -LiteralPath $x.dst){ Copy-Item -LiteralPath $x.dst -Destination ($x.dst + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath $tmp -Destination $x.dst -Force; Write-Host ('Copiato: ' + $x.dst) -ForegroundColor Green")
R("$SET='GoldenArtu_XAUUSD_ref.set'; ", "")
R("'Expert=GoldenArtu',('ExpertParameters=' + $SET),", "'Expert=Gold_Ichimoku_TK_ATR_EA',")
R("'FromDate=2024.07.10','ToDate=2026.11.01'", "('FromDate=' + $da),('ToDate=' + $a)")
R("function Corsa($model,$tag,$minuti){", "function Corsa($model,$tag,$minuti,$da,$a){")
R("Corsa 4 'TICK' 240\nif($script:ok){ Corsa 1 'M1' 60 }", "Corsa 4 'TICK' 240 '2024.07.10' '2026.11.01'\nif($script:ok){ Corsa 1 'M1' 60 '2024.07.10' '2026.11.01' }\nif($script:ok){ Corsa 1 'M1LUNGO' 150 '2015.01.01' '2024.07.01' }")
R("GOLDENARTU", "ICHIMOKU", s.count('GOLDENARTU')); s = s.replace('goldenartu', 'ichimoku')
# descrizione
s = re.sub(r'^# Installa e COMPILA.*$', "# Installa e COMPILA Gold_Ichimoku_TK_ATR_EA.mq5 (+ l'include ABTG_PausaGuardian.mqh solo se assente) nel terminale PRINCIPALE BCM, poi lancia nel Strategy Tester XAUUSD H1: A) tick reali 2024-07-10 -> 2026-11-01, B) 1 minuto OHLC stessa finestra (calibrazione), C) 1 minuto 2015-01-01 -> 2024-07-01. Impostazioni di default dell'EA (solo long, uscita su cross opposto, SL 1,5 ATR, rischio 0,5%). Raccoglie report e journal in uno zip sul Desktop. Non apre ordini sul conto.", s, count=1, flags=re.M)
assert 'Artu' not in s and 'GoldenArtu' not in s
open('righe/TESTER_ICHIMOKU.ps1', 'w', encoding='utf-8', newline='\n').write(s); print('ps1', len(s), sha('righe/TESTER_ICHIMOKU.ps1'))
