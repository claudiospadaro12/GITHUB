#!/usr/bin/env python3
"""Riga corta UBS R123 dal modello della R103. Uso: gen_corta_r123.py <commit_riga_lunga>"""
import hashlib, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PIN = sys.argv[1]; assert re.fullmatch(r'[0-9a-f]{40}', PIN)
t = open('report/RIGA_UBS_R103.txt', encoding='ascii').read()
sha = hashlib.sha256(open('backtest_pipeline/righe/RIGA_LANCIA_UBS_R123.txt', 'rb').read()).hexdigest().upper()
a = t.index('Questa e la riga CORTA di UBS R103:'); b = t.index(', solo tester, demo BCM: scarica dal commit inchiodato')
desc = ('Questa e la riga CORTA di UBS R123: DaxZoe (DAX_M15_a di Wim, ORB Master DAX; set MEDIO nostro, magic 998012) si puo migliorare? Leve UNA ALLA VOLTA: 9 parametri a -20% e +20% e la fine della finestra oraria a -30 e +30 minuti (20 leve), versioni A/B per stagione, 1 minuto DAXD_T 2019-2025, piu 2 controlli = 42 passate, deposito 80000, stima 6-12 ore NON misurata (lascia il PC acceso, disattiva l aggiornamento automatico di MT5); un tester alla volta; serve UBS_R123_SET.zip (te lo mando io, 6 set) sul Desktop e il simbolo DAXD_T gia creato')
assert "'" not in desc
t = t[:a] + desc + t[b:]
t = t.replace('RIGA_LANCIA_UBS_R103.txt', 'RIGA_LANCIA_UBS_R123.txt').replace('report/UBS_R103_CRITERI_2026-12-24.md', 'report/UBS_R123_CRITERI_2026-12-28.md')
t = re.sub(r"\$PIN='[0-9a-f]{40}'", "$PIN='%s'" % PIN, t); t = re.sub(r"\$SHA='[0-9A-F]{64}'", "$SHA='%s'" % sha, t)
t = t.replace('UBS R103', 'UBS R123')
assert 'R103' not in t, t[t.index('R103') - 80:t.index('R103') + 80]
assert t.count("'") % 2 == 0
open('report/RIGA_UBS_R123.txt', 'w', encoding='ascii', newline='').write(t)
print(PIN, sha, len(t))
