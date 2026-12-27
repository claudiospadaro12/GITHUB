#!/usr/bin/env python3
"""Riga corta UBS R122 dal modello della R103. Uso: gen_corta_r122.py <commit_riga_lunga>"""
import hashlib, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PIN = sys.argv[1]; assert re.fullmatch(r'[0-9a-f]{40}', PIN)
t = open('report/RIGA_UBS_R103.txt', encoding='ascii').read()
sha = hashlib.sha256(open('backtest_pipeline/righe/RIGA_LANCIA_UBS_R122.txt', 'rb').read()).hexdigest().upper()
a = t.index('Questa e la riga CORTA di UBS R103:'); b = t.index(', solo tester, demo BCM: scarica dal commit inchiodato')
desc = ('Questa e la riga CORTA di UBS R122: i set DaxA (DAX_M15_a di Wim, ORB Master DAX; NOME PROVVISORIO, magic 998011-998013, StartLots v1 1,6 / 3,2 / 5,3, hard SL 37500) PROP/MEDIO/ALTO e la variante K (KillOpen=true) nel tester, deposito 80000, versioni A/B per stagione: tick reali D30EUR_T 2025-01..2026-11-13 (10 passate) e 1 minuto DAXD_T 2019-2025 (8 passate) = 18 passate, stima 4-8 ore NON misurata (lascia il PC acceso, disattiva l aggiornamento automatico di MT5); un tester alla volta; serve UBS_R122_SET.zip (te lo mando io) sul Desktop e i simboli D30EUR_T e DAXD_T')
assert "'" not in desc
t = t[:a] + desc + t[b:]
t = t.replace('RIGA_LANCIA_UBS_R103.txt', 'RIGA_LANCIA_UBS_R122.txt').replace('report/UBS_R103_CRITERI_2026-12-24.md', 'report/UBS_R122_CRITERI_2026-12-27.md')
t = re.sub(r"\$PIN='[0-9a-f]{40}'", "$PIN='%s'" % PIN, t); t = re.sub(r"\$SHA='[0-9A-F]{64}'", "$SHA='%s'" % sha, t)
t = t.replace('UBS R103', 'UBS R122')
assert 'R103' not in t, t[t.index('R103') - 80:t.index('R103') + 80]
assert t.count("'") % 2 == 0
open('report/RIGA_UBS_R122.txt', 'w', encoding='ascii', newline='').write(t)
print(PIN, sha, len(t))
