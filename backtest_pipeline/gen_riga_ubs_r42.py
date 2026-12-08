#!/usr/bin/env python3
"""UBS INDICI passata di fumo (derivata da gen_riga_ubs_cft2.py). UBS C FOREX a tick reali (derivata da gen_riga_ubs_cf.py): 7 set x (M1, M4) sul 2025, lotto fisso 0,1, 14 passate."""
import re, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('gen_riga_ubs_u2.py', encoding='utf-8').read()
a = s.index("U2SETS = ["); b = s.index("N = len(runs)")
import csv as _csv
_J=list(_csv.DictReader(open('../report/UBS_NOTTE/JOBS_R42.csv',encoding='utf-8'),delimiter=';'))
IMP = {r['job']: r['imp'].replace('|', ';') for r in _J}
FX = [(r['zip'], r['anno'], r['fine'], r['tf'], r['file'], r['simbolo'], r['job'], r['ea']) for r in _J]
assert len(FX) == 4
nuovo = ("IMP = " + repr(IMP) + "\n"
         "ZNEW = 'UBS_R42_SET.zip'\n"
         "FX = " + repr(FX) + "\n"
         "LOTS = {}\n"
         "SYMS = []; MODS = []\n"
         "for zipn, anno, fine, per, rel, sym, tag, ea_ in FX:\n"
         "    for mod in (('4',) if anno == '2025' else ('1',)):\n"
         "        runs.append((ea_, zipn, anno, fine, per, rel, 'Risk=0:i;ForceSymbol=' + sym + ':s' + (';' + IMP[tag] if IMP[tag] else ''), 'UBSR42_%s_M%s_80000_%s' % (tag, mod, anno), 80000)); SYMS.append(sym); MODS.append(mod)\n")
s = s[:a] + nuovo + s[b:]
assert s.count("q(['1'] * N)") == 1
s = s.replace("q(['1'] * N)", "q(MODS)")
assert s.count("q(['XAUUSD'] * N)") == 1
s = s.replace("q(['XAUUSD'] * N)", "q(SYMS)")
assert s.count("assert N == 18") == 1
s = s.replace("assert N == 18", "assert N == 4")
s = s.replace("RIGA_LANCIA_UBS_U2.txt", "RIGA_LANCIA_UBS_R42.txt").replace("ANNO_ORO_GRADINI_UBSU2_", "ANNO_ORO_GRADINI_UBSR42_")
i = s.index("testa = ("); j = s.index('t = t[:i] + "Write-Host')
testa = ('testa = ("UBS R42: prova di COMPATIBILITA del motore UBS 9.99 (file Ultimate_Breakout_EA_FES_V9.99.ex5, quello messo sul terminale FTMO) con i nostri set V9.0: 4 passate a 1 minuto 2020-01..2026-11, deposito 80000, stessi set e stesse finestre gia misurate sulla 9.5: (1) controllo YenZoe MEDIO sulla 9.5 deve riprodurre PF 2,10 con 131 operazioni; (2) YenZoe MEDIO sulla 9.99; (3) GoldenEmily MEDIO sulla 9.99 (riferimento 9.5: PF 2,00, 704 operazioni, +49.396); (4) DowCla MEDIO su US30F_T sulla 9.99 (riferimento 9.5: PF 2,76, 295 operazioni, +26.510). Serve UBS_R42_SET.zip sul Desktop e i DUE file Ultimate_Breakout_EA_WSC_V9.5.ex5 e Ultimate_Breakout_EA_FES_V9.99.ex5 in MQL5/Experts/WIM del terminale principale BCM (copia il 9.99 dal terminale FTMO). Mi mandi lo zip ANNO_ORO_GRADINI_UBSR42_<data>. Il terminale PRINCIPALE BCM CHIUSO (il portatile con l ottimizzazione puo restare aperto). Set nostri, solo tester.")\n')
s = s[:i] + testa + s[j:]
pass
s = s.replace("TEMPO: circa 1-3 ore (\" + str(N) + \" passate: 9 set su 13 anni, 2 bracci;", "TEMPO: stima 1-2 ore (4 passate a 1 minuto 2020-2026), timeout 300 minuti per passata; (\" + str(N) + \" passate;")
sys.argv = ['gen_riga_ubs_cft_tmp.py'] + sys.argv[1:]
exec(compile(s, 'gen_riga_ubs_cp_tmp', 'exec'))
# --- patch post-generazione: ricerca del set per PERCORSO (GOLDTRADEPRO_E.set esiste due volte in V9.0), controllo per ogni passata sul SUO zip, entrambi gli zip obbligatori
_p = 'righe/RIGA_LANCIA_UBS_R42.txt'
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
_t = _t.replace('DUE zip dei set (Ultimate-Breakout-System-Set-Files.zip, UPDATED_SETS_UBS_V9_0.zip)', 'zip dei set (UBS_R42_SET.zip sul Desktop)')
_t = _t.replace('deposito 80000 o 3745 EUR a seconda della passata', 'deposito 80000 EUR').replace('Se Ultimate-Breakout-System-Set-Files.zip non si trova, la riga si FERMA', 'Se uno dei due zip dei set non si trova, la riga si FERMA')
assert '3745' not in _t
open(_p, 'w', encoding='ascii').write(_t)
print('patch ok', len(_t), 'passate 6')

_t2 = open('righe/RIGA_LANCIA_UBS_R42.txt', encoding='ascii').read()
assert _t2.count("$TO=240;") == 1
_t2 = _t2.replace("$TO=240;", "$TO=300;").replace("timeout 240 minuti", "timeout 300 minuti")
open('righe/RIGA_LANCIA_UBS_R42.txt', 'w', encoding='ascii').write(_t2)
print('TO 300 ok', len(_t2))

# --- patch idx0: la variabile del ciclo $sn collideva con $SN (nome dello script del tester): PowerShell non distingue le maiuscole
import re as _re
_t3 = open('righe/RIGA_LANCIA_UBS_R42.txt', encoding='ascii').read()
_n = len(_re.findall(r'\$sn\b', _t3)); assert _n >= 2, _n
_t3 = _re.sub(r'\$sn\b', '$snm', _t3)
open('righe/RIGA_LANCIA_UBS_R42.txt', 'w', encoding='ascii').write(_t3)
print('sn->snm', _n)

_t4 = open('righe/RIGA_LANCIA_UBS_R42.txt', encoding='ascii').read()
assert _t4.count("[int]$nfail[$n] -ge 2") == 1
_t4 = _t4.replace("[int]$nfail[$n] -ge 2", "[int]$nfail[$n] -ge 99")
open('righe/RIGA_LANCIA_UBS_R42.txt', 'w', encoding='ascii').write(_t4)
print('skip-dopo-2-KO disattivato')

# --- FIX 08/12: la riga usava il nome ANNO80K_WIM_TESTER.ps1 con SHA/pin dello script _SEL (IMPRONTA DIVERSA al lancio): come R38/R41c lo script e ANNO80K_WIM_TESTER_SEL.ps1
_t5 = open('righe/RIGA_LANCIA_UBS_R42.txt', encoding='ascii').read()
assert _t5.count("ANNO80K_WIM_TESTER.ps1") == 1, _t5.count("ANNO80K_WIM_TESTER.ps1")
_t5 = _t5.replace("ANNO80K_WIM_TESTER.ps1", "ANNO80K_WIM_TESTER_SEL.ps1")
open('righe/RIGA_LANCIA_UBS_R42.txt', 'w', encoding='ascii').write(_t5)
print('nome script tester -> _SEL')

print('R42 pronta')
