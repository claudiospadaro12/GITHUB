#!/usr/bin/env python3
"""R34 (A/B/C): pacchetto TMGM di malek (38 set UBS). Deriva da gen_riga_ubs_r26.py per sostituzione di testo (stessa catena di patch).
Uso: python3 gen_riga_ubs_r34.py A|B|C   -> righe/RIGA_LANCIA_UBS_R34<tag>.txt (poi PIN/SHA a mano come per le altre righe)."""
import sys, os, re, csv
os.chdir(os.path.dirname(os.path.abspath(__file__)))
tag = sys.argv[1]; assert tag in 'ABC'
N = len(list(csv.DictReader(open('../report/UBS_NOTTE/JOBS_R34%s.csv' % tag, encoding='utf-8'), delimiter=';')))
s = open('gen_riga_ubs_r26.py', encoding='utf-8').read()
lines = s.split('\n')
k = [i for i, l in enumerate(lines) if l.startswith("testa = ('testa = (")]; assert len(k) == 1
DESC = {'A': ('13 set oro mai misurati da noi (goldnew a/c, goldreaper 8005/8006, liveport_d, ndre h/k, goldold longterm d/e, goldtradepro a/a_9001, Zairex_c, Daytrade Pro oro D1)', '4 finestre per set = tick reali 2025-01..2026-11 e 1 minuto 2004-2011, 2012-2019, 2020-2026', '52', '10-18'),
        'B': ('set mai misurati NON oro: Daytrade Pro EURUSD e USDJPY D1, nas100ea_g e US100_4 (cloni NASUSD_T), 3 petrolio XTIUSD, 3 Bitcoin (se BCM non ha XTIUSD/BTCUSD le passate falliscono in secondi: e un esito)', 'forex D1 4 finestre, indici 1 minuto 2024-26 + tick 2025-26, petrolio e Bitcoin tick 2025-26 + 1 minuto 2020-26', '24', '4-8'),
        'C': ('set GIA misurati altrove (G50455, G50561, G80388, G80482, longterm_O, Till H1E04/H2A10/H3V113, Scalp_C, EURUSD_a, hangsan_1, BTC_H1_H, Dow g, Scalp_B, VolUS500_a) con il preset del pacchetto TMGM, cosi nessun set resta fuori', 'tick reali 2025-26 e 1 minuto 2020-26 (indici: 1 minuto 2024-26 e tick 2025-26)', '30', '6-10')}[tag]
testa = ('testa = ("UBS R34%s: pacchetto TMGM di malek (38 set UBS, 05/12/2026), parte %s: %s. %s = %s passate, stima %s ore, lascia il PC acceso e disattiva l aggiornamento automatico di MT5. Deposito 100000, lotto 0,1 fisso, Risk=0, set cosi come consegnati (solo ForceSymbol cambiato per i cloni). Serve UBS_R34_SET.zip (38 set, te lo mando io: sono di Wim/malek, non nel repo) sul Desktop e il terminale PRINCIPALE BCM CHIUSO. Criteri e previsioni: report/UBS_R34_CRITERI_2026-12-07.md. Mi mandi lo zip ANNO_ORO_GRADINI_UBSR34%s_<data>. NON collaudata da agenti.")' % (tag, tag, DESC[0], DESC[1], DESC[2], DESC[3], tag))
lines[k[0]] = "testa = ('" + testa.replace("\\", "\\\\").replace("'", "\\'") + "\\n')"
s = '\n'.join(lines)
s = s.replace('R26', 'R34' + tag).replace('UBS_R34%s_SET.zip' % tag, 'UBS_R34_SET.zip').replace('UBS_R34%s_CRITERI_2026-12-06.md' % tag, 'UBS_R34_CRITERI_2026-12-07.md')
s = s.replace('== 30', '== %d' % N)
s = s.replace('stima 8-14 ore (30 passate: 6 a tick reali, 24 a 1 minuto)', 'stima %s ore (%d passate)' % (DESC[3], N))
assert "== %d" % N in s
sys.argv = [sys.argv[0]] + sys.argv[2:]
exec(compile(s, 'gen_riga_ubs_r34_tmp', 'exec'))
