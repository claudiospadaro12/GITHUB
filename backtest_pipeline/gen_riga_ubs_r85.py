#!/usr/bin/env python3
"""R85: lotto ridotto (Stability, via deposito) + chiusura del venerdi emulata a SEGMENTI SETTIMANALI (Luna, Stability). Uso: gen_riga_ubs_r85.py <PIN40> <SHA256 di righe/ANNO80K_WIM_TESTER_SEL_WEEK.ps1>"""
import sys, os, re, datetime as D
PIN, SHA = sys.argv[1], sys.argv[2].upper()
os.chdir(os.path.dirname(os.path.abspath(__file__)))
t = open('righe/RIGA_LANCIA_UBS_R84.txt', encoding='ascii').read()
def sost(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:90])
    t = t.replace(a, b)
G1 = 'AutoGMT=false:b;GMT_Offset_Winter=1:i;GMT_Offset_Summer=1:i'
LU = ('Luna_AI_PRO_MT5_WSC_1.60.ex5', 'Luna-Set-Files.zip', 'M5', 'Luna_4%DD.set')
ST = ('Stability_Pro_WSC_V2.0.ex5', 'Stability-Pro-Set-Files.zip', 'M5', 'stability pro low risk set.set')
FIN = '2026.11.13'
# segmenti: stub 01-02/01 (venerdi), poi domenica -> sabato (data finale ESCLUSA = sabato)
seg = [('2026.01.01', '2026.01.03')]
d = D.date(2026, 1, 4)
while d < D.date(2026, 11, 13):
    e = min(d + D.timedelta(days=6), D.date(2026, 11, 13))
    seg.append((d.strftime('%Y.%m.%d'), e.strftime('%Y.%m.%d'))); d += D.timedelta(days=7)
runs = []   # (ea, zip, anno, fine, per, set, imposti, etichetta, modello, deposito, da)
for dep in (32000, 20000):
    runs.append((ST, '2025', FIN, '', 'SX%d' % (dep // 1000), dep))
for k, (da, a) in enumerate(seg):
    runs.append((ST, '2026', a, da, 'SW%02d' % k, 32000))
for k, (da, a) in enumerate(seg):
    runs.append((LU, '2026', a, da, 'LW%02d' % k, 80000))
N = len(runs)
q = lambda L: ','.join("'" + x.replace("'", "''") + "'" for x in L)
A = {k: [] for k in 'fare zip anni fin per set imp eti mod dep sim da'.split()}
for (ea, zp, per, st), anno, fine, da, tag, dep in runs:
    A['fare'].append(ea); A['zip'].append(zp); A['anni'].append(anno); A['fin'].append(fine); A['per'].append(per); A['set'].append(st)
    A['imp'].append(G1 if ea.startswith('Luna') else ''); A['eti'].append('UBSR85_%s_M4_%d_%s' % (tag, dep, anno)); A['mod'].append('4'); A['dep'].append(str(dep)); A['sim'].append('EURUSD'); A['da'].append(da)
arrays = ("$fare=@(" + q(A['fare']) + "); $ZIPR=@(" + q(A['zip']) + "); $ANNI=@(" + q(A['anni']) + "); $FINR=@(" + q(A['fin']) + "); $PER=@(" + q(A['per']) + "); $SETR=@(" + q(A['set']) +
          "); $IMPR=@(" + q(A['imp']) + "); $ETI=@(" + q(A['eti']) + "); $MOD=@(" + q(A['mod']) + "); $DEPR=@(" + q(A['dep']) + "); $SIMR=@(" + q(A['sim']) + "); $DAR=@(" + q(A['da']) + "); $vi=0; $skipEA=@{}; $nok=@{}; $nfail=@{}; ")
a = t.index('$fare=@('); c = t.index('$tutti=@(')
t = t[:a] + arrays + t[c:]
i = t.index("Write-Host 'UBS R84 (coda"); j = t.index("' -ForegroundColor Cyan;", i)
testa = ("UBS R85: (1) Stability Pro low risk con LOTTO RIDOTTO (deposito del tester 32000 e 20000 = lotti circa 0,40 e 0,25 volte quelli di 80000, DD da leggere contro 80000), tick reali 2025-01..2026-11-13; (2) CHIUSURA DEL VENERDI EMULATA con segmenti settimanali (domenica -> venerdi, a fine segmento il tester chiude tutto e la settimana dopo riparte da capo) dal 01/01 al 13/11/2026: Stability low a deposito 32000 e Luna AI Pro (set 4%DD, GMT_Offset 1) a 80000. " + str(N) + " passate (2 lunghe da circa 40 minuti + " + str(N - 2) + " settimanali da pochi minuti), stima 6-9 ore, NON misurata. Serve il terminale PRINCIPALE BCM CHIUSO e sul Desktop gli stessi zip dei set di R84 (Luna-Set-Files.zip e Stability-Pro-Set-Files.zip). Criteri e previsioni: report/UBS_R85_CRITERI_2026-12-21.md. Solo tester: nessun set vivo viene toccato. Mi mandi lo zip ANNO_ORO_GRADINI_UBSR85_<data>. NON collaudata da agenti.")
t = t[:i] + "Write-Host '" + testa + t[j:]
sost("$sy=$SIMR[$vi];", "$sy=$SIMR[$vi]; $env:ABTG_DA=$DAR[$vi];")
sost("$SN='ANNO80K_WIM_TESTER_SEL.ps1'", "$SN='ANNO80K_WIM_TESTER_SEL_WEEK.ps1'")
sost("$PIN='68eefd7370baeeda48b4ad9d658b924a2692091b'", "$PIN='" + PIN + "'")
m = re.search(r"\$SH='([0-9A-F]{64})'", t); assert m
t = t.replace(m.group(0), "$SH='" + SHA + "'")
t = t.replace('ANNO_ORO_GRADINI_UBSR84_', 'ANNO_ORO_GRADINI_UBSR85_')
t = t.replace("$TO=600;", "$TO=300;")
t = re.sub(r"TEMPO: POCHE ORE \([^)]*\)", "TEMPO: " + str(N) + " passate, stima 6-9 ore (non misurata)", t, count=1)
assert '\n' not in t and '\r' not in t
assert PIN not in (None,) and not re.fullmatch('0{40}', PIN)
open('righe/RIGA_LANCIA_UBS_R85.txt', 'w', encoding='ascii').write(t)
import csv
with open('../report/UBS_NOTTE/JOBS_R85.csv', 'w', newline='', encoding='ascii') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['n', 'etichetta', 'ea', 'deposito', 'da', 'a', 'periodo'])
    for n, (r, e) in enumerate(zip(runs, A['eti'])):
        w.writerow([n + 1, e, r[0][0], r[5], r[3] or '2025.01.01', r[2], 'continua' if not r[3] else 'settimana'])
print('scritta', len(t), 'passate', N, 'segmenti', len(seg), seg[0], seg[1], seg[-1])
