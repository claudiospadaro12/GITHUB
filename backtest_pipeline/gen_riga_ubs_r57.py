#!/usr/bin/env python3
"""R34 (A/B/C): pacchetto TMGM di malek (38 set UBS). Deriva da gen_riga_ubs_r26.py per sostituzione di testo (stessa catena di patch).
Uso: python3 gen_riga_ubs_r34.py A|B|C   -> righe/RIGA_LANCIA_UBS_R34<tag>.txt (poi PIN/SHA a mano come per le altre righe)."""
import sys, os, re, csv
os.chdir(os.path.dirname(os.path.abspath(__file__)))
tag = ''; TAG35 = ''
N = len(list(csv.DictReader(open('../report/UBS_NOTTE/JOBS_R57.csv', encoding='utf-8'), delimiter=';')))
s = open('gen_riga_ubs_r26.py', encoding='utf-8').read()
lines = s.split('\n')
k = [i for i, l in enumerate(lines) if l.startswith("testa = ('testa = (")]; assert len(k) == 1
DESC = ('G50561 e Zairex_MT5_longterm_O (R56), 6 varianti nostre +-20% per set', '38')
EST = '8-12'
testa = ('testa = ("UBS R57%s: varianti NOSTRE dei 2 set oro nuovi del pacchetto TMGM promossi dai blocchi storici di R56: %s. Ogni set: 6 varianti congiunte +-20%% sui 10 parametri del motore S/R, finestre 1 minuto 2004-2011 (A), 2012-2019 (B) e tick reali 2025-2026.11 (T) + il controllo su T per verificare la riproduzione = %s passate, stima %s ore, lascia il PC acceso e disattiva l aggiornamento automatico di MT5. Deposito 100000, lotto 0,1 fisso, Risk=0. Serve UBS_R34_SET.zip (gia sul Desktop da R34) e il terminale PRINCIPALE BCM CHIUSO. Criteri e previsioni: report/UBS_R57_CRITERI_2026-12-13.md. Mi mandi lo zip ANNO_ORO_GRADINI_UBSR57%s_<data>. NON collaudata da agenti.")' % (tag, DESC[0], DESC[1], EST, tag))
lines[k[0]] = "testa = ('" + testa.replace("\\", "\\\\").replace("'", "\\'") + "\\n')"
s = '\n'.join(lines)
s = s.replace('R26', 'R57').replace('UBS_R57_SET.zip', 'UBS_R34_SET.zip').replace('UBS_R57_CRITERI_2026-12-06.md', 'UBS_R57_CRITERI_2026-12-13.md')
s = s.replace('== 30', '== %d' % N)
s = s.replace('stima 8-14 ore (30 passate: 6 a tick reali, 24 a 1 minuto)', 'stima %s ore (%d passate)' % (EST, N))
assert "== %d" % N in s
sys.argv = [sys.argv[0]] + sys.argv[2:]
exec(compile(s, 'gen_riga_ubs_r34_tmp', 'exec'))

# --- patch R57: il testo informativo diceva 150 minuti, il timeout reale e 240
_p35 = 'righe/RIGA_LANCIA_UBS_R57.txt'
_t35 = open(_p35, encoding='ascii').read()
assert _t35.count('timeout 150 minuti') == 1
_t35 = _t35.replace('timeout 150 minuti', 'timeout 240 minuti')
open(_p35, 'w', encoding='ascii').write(_t35)
print('testo timeout 240 ok')
