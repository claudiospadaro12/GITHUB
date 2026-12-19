#!/usr/bin/env python3
"""UBS INDICI passata di fumo (derivata da gen_riga_ubs_cft2.py). UBS C FOREX a tick reali (derivata da gen_riga_ubs_cf.py): 7 set x (M1, M4) sul 2025, lotto fisso 0,1, 14 passate."""
import re, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('gen_riga_ubs_u2.py', encoding='utf-8').read()
a = s.index("U2SETS = ["); b = s.index("N = len(runs)")
import csv as _csv
_J=list(_csv.DictReader(open('../report/UBS_NOTTE/JOBS_R79.csv',encoding='utf-8'),delimiter=';'))
IMP = {r['job']: r['imp'].replace('|', ';') for r in _J}
MODJ = {r['job']: r['mod'] for r in _J}
FX = [(r['zip'], r['anno'], r['fine'], r['tf'], r['file'], r['simbolo'], r['job'], r['ea'], r['imp']) for r in _J]
assert len(FX) == 8
nuovo = ("IMP = " + repr(IMP) + "\n"
         "ZNEW = 'UBS_R79_SET.zip'\n"
         "FX = " + repr(FX) + "\n"
         "MODJ = " + repr(MODJ) + "\n"
         "LOTS = {}\n"
         "SYMS = []; MODS = []\n"
         "for zipn, anno, fine, per, rel, sym, tag, ea, kind in FX:\n"
         "    for mod in (MODJ[tag],):\n"
         "        runs.append((ea, zipn, anno, fine, per, rel, ('' if kind == 'STANDALONE' else 'Risk=0:i;ForceSymbol=' + sym + ':s'), 'UBSR79_%s_M%s_%d_%s' % (tag, mod, (1409 if tag.startswith('RK') else 80000), anno), (1409 if tag.startswith('RK') else 80000))); SYMS.append(sym); MODS.append(mod)\n")
s = s[:a] + nuovo + s[b:]
assert s.count("q(['1'] * N)") == 1
s = s.replace("q(['1'] * N)", "q(MODS)")
assert s.count("q(['XAUUSD'] * N)") == 1
s = s.replace("q(['XAUUSD'] * N)", "q(SYMS)")
assert s.count("assert N == 18") == 1
s = s.replace("assert N == 18", "assert N == 8")
s = s.replace("RIGA_LANCIA_UBS_U2.txt", "RIGA_LANCIA_UBS_R79.txt").replace("ANNO_ORO_GRADINI_UBSU2_", "ANNO_ORO_GRADINI_UBSR79_")
i = s.index("testa = ("); j = s.index('t = t[:i] + "Write-Host')
testa = ('testa = ("UBS R79: GinoLeoPro (set nostro del conto reale, oro D1, motore UBS 9.5) con KillPending=true contro lo stesso set con false, per verificare nel tester che i pendenti non restino aperti nel weekend e che la correzione non rovini i risultati. 8 passate, stima 1-2 ore, solo tester: MEDIO (set R38) su A 2013-15 e B 2020-26 a 1 minuto e T tick reali 2025-26 con deposito 80000, KP0 (false) e KP1 (true) = 6; set REALE (lotto 0,02) su B 2020-26 a 1 minuto con deposito 1409, KP0 e KP1 = 2. Serve UBS_R79_SET.zip (te lo mando io) sul Desktop, il terminale PRINCIPALE BCM CHIUSO e Ultimate_Breakout_EA_WSC_V9.5.ex5 gia installato in MQL5 Experts. Un tester alla volta. NON TOCCATI: il VPS, il conto REALE 10105439, nessun ordine vero. Criteri e previsioni: report/UBS_R79_CRITERI_2026-12-19.md. Mi mandi lo zip ANNO_ORO_GRADINI_UBSR79_<data>. NON collaudata da agenti.")\n')
s = s[:i] + testa + s[j:]
pass
s = s.replace("TEMPO: circa 1-3 ore (\" + str(N) + \" passate: 9 set su 13 anni, 2 bracci;", "TEMPO: stima 1-2 ore (8 passate: 7 a 1 minuto, 1 a tick reali), timeout 240 minuti per passata; (\" + str(N) + \" passate;")
sys.argv = ['gen_riga_ubs_cft_tmp.py'] + sys.argv[1:]
exec(compile(s, 'gen_riga_ubs_cp_tmp', 'exec'))
# --- patch post-generazione: ricerca del set per PERCORSO (GOLDTRADEPRO_E.set esiste due volte in V9.0), controllo per ogni passata sul SUO zip, entrambi gli zip obbligatori
_p = 'righe/RIGA_LANCIA_UBS_R79.txt'
_t = open(_p, encoding='ascii').read()
def P(a_, b_, n=1):
    global _t
    assert _t.count(a_) == n, (_t.count(a_), a_[:90])
    _t = _t.replace(a_, b_)
P("if($zpath.Count -lt 1){ Write-Host 'MI FERMO: Ultimate-Breakout-System-Set-Files.zip non si trova sul Desktop, in Download o in Documenti di questo PC. Mettilo li (e un file di Wim, lo stesso che mi hai mandato) e rilancia. Nessun tester e partito.' -ForegroundColor Red; return }; ",
  "if($zpath.Count -lt @($ZIPR | Select-Object -Unique).Count){ Write-Host 'MI FERMO: manca almeno uno dei DUE zip dei set (Ultimate-Breakout-System-Set-Files.zip, UPDATED_SETS_UBS_V9_0.zip) sul Desktop, in Download o in Documenti di questo PC. Mettili li (file di Wim, gli stessi che mi hai mandato) e rilancia. Nessun tester e partito.' -ForegroundColor Red; return }; ")
P("foreach($sn in @($SETR | Select-Object -Unique)){ $gg=@(Get-ChildItem -LiteralPath $zpath[$ZIPR[0]] -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -eq $sn }); if($gg.Count -ne 1){ Write-Host ('MI FERMO: nel pacchetto il set ' + $sn + ' risulta ' + $gg.Count + ' volte (ne serve UNA). Nessun tester e partito.') -ForegroundColor Red; return } }; ",
  "for($k=0; $k -lt $SETR.Count; $k++){ $sn=$SETR[$k]; $gg=@(Get-ChildItem -LiteralPath $zpath[$ZIPR[$k]] -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.FullName.EndsWith('\\' + $sn) }); if($gg.Count -ne 1){ Write-Host ('MI FERMO: nel pacchetto ' + $ZIPR[$k] + ' il set ' + $sn + ' risulta ' + $gg.Count + ' volte (ne serve UNA). Nessun tester e partito.') -ForegroundColor Red; return } }; ")
P("Where-Object { $_.Name -eq $SETR[$vi] }", "Where-Object { $_.FullName.EndsWith('\\' + $SETR[$vi]) }")
_t = _t.replace('DUE zip dei set (Ultimate-Breakout-System-Set-Files.zip, UPDATED_SETS_UBS_V9_0.zip)', 'zip dei set (UBS_R79_SET.zip sul Desktop)')
_t = _t.replace('deposito 80000 o 3745 EUR a seconda della passata', 'deposito 80000 o 1409 EUR a seconda della passata').replace('Se Ultimate-Breakout-System-Set-Files.zip non si trova, la riga si FERMA', 'Se uno dei due zip dei set non si trova, la riga si FERMA')
assert '3745' not in _t
open(_p, 'w', encoding='ascii').write(_t)
print('patch ok', len(_t))

_t2 = open('righe/RIGA_LANCIA_UBS_R79.txt', encoding='ascii').read()
assert _t2.count("$TO=240;") == 1
_t2 = _t2.replace("$TO=240;", "$TO=300;").replace("timeout 240 minuti", "timeout 300 minuti")
open('righe/RIGA_LANCIA_UBS_R79.txt', 'w', encoding='ascii').write(_t2)
print('TO 300 ok', len(_t2))

# --- patch idx0: la variabile del ciclo $sn collideva con $SN (nome dello script del tester): PowerShell non distingue le maiuscole
import re as _re
_t3 = open('righe/RIGA_LANCIA_UBS_R79.txt', encoding='ascii').read()
_n = len(_re.findall(r'\$sn\b', _t3)); assert _n >= 2, _n
_t3 = _re.sub(r'\$sn\b', '$snm', _t3)
open('righe/RIGA_LANCIA_UBS_R79.txt', 'w', encoding='ascii').write(_t3)
print('sn->snm', _n)

_t4 = open('righe/RIGA_LANCIA_UBS_R79.txt', encoding='ascii').read()
assert _t4.count("[int]$nfail[$n] -ge 2") == 1
_t4 = _t4.replace("[int]$nfail[$n] -ge 2", "[int]$nfail[$n] -ge 99")
open('righe/RIGA_LANCIA_UBS_R79.txt', 'w', encoding='ascii').write(_t4)
print('skip-dopo-2-KO disattivato')

_t5 = open('righe/RIGA_LANCIA_UBS_R79.txt', encoding='ascii').read()
assert _t5.count("$TO=300;") == 1
_t5 = _t5.replace("$TO=300;", "$TO=240;").replace("timeout 300 minuti", "timeout 240 minuti")
open('righe/RIGA_LANCIA_UBS_R79.txt', 'w', encoding='ascii').write(_t5)
print('TO 240 ok')

print('deposito misto 80000/1409')

# --- GUARDIA SELETTIVA (22/11): la riga convive con un'ottimizzazione nel portatile C:\MT5_BCM_Opt; conta solo i processi del terminale PRINCIPALE
import re as _re2
_t7 = open('righe/RIGA_LANCIA_UBS_R79.txt', encoding='ascii').read()
_pat = _re2.compile(r"@\(Get-Process -Name (terminal64,metaeditor64,metatester64|terminal64,metaeditor64) -ErrorAction SilentlyContinue\)")
_n = len(_pat.findall(_t7)); assert _n >= 4, _n
_t7 = _pat.sub(lambda m: "@(Get-Process -Name %s -ErrorAction SilentlyContinue | Where-Object { Mio $_ })" % m.group(1), _t7)
assert _t7.count("Get-Process -Name terminal64") == _t7.count("Where-Object { Mio $_ }")
assert _t7.count("ANNO80K_WIM_TESTER.ps1") == 1
_t7 = _t7.replace("ANNO80K_WIM_TESTER.ps1", "ANNO80K_WIM_TESTER_SEL.ps1")
_f = "function Mio($p){ (-not $p.Path) -or $p.Path.StartsWith('C:\\Program Files\\BCM Markets MT5 Terminal\\',[StringComparison]::OrdinalIgnoreCase) }; "
assert _t7.startswith("& { ")
_t7 = "& { " + _f + _t7[len("& { "):]
open('righe/RIGA_LANCIA_UBS_R79.txt', 'w', encoding='ascii').write(_t7)
print('guardia selettiva: sostituzioni', _n)

# --- FIX 25/11 sera: IMP vuoto lasciava un ';' finale in -Imposti: lo script del tester spezza sui ';', trova una voce vuota e va in throw (rc 1, prima del tester) su TUTTE le 98 passate.
_t9 = open('righe/RIGA_LANCIA_UBS_R79.txt', encoding='ascii').read()
_n9 = _t9.count(":s;'")
assert _n9 == 0, _n9
_t9 = _t9.replace(":s;'", ":s'")
open('righe/RIGA_LANCIA_UBS_R79.txt', 'w', encoding='ascii').write(_t9)
print('fix ; finale: 8 voci')
print('TEMPO ok')

_t6 = open('righe/RIGA_LANCIA_UBS_R79.txt', encoding='ascii').read()
assert _t6.count("$TO=240;") == 1
_t6 = _t6.replace("$TO=240;", "$TO=360;").replace("timeout 240 minuti", "timeout 360 minuti")
open('righe/RIGA_LANCIA_UBS_R79.txt', 'w', encoding='ascii').write(_t6)
print('TO 360 ok')
