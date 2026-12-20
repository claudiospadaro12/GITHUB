#!/usr/bin/env python3
"""Riga CORTA di UBS R84 (Luna + Stability). Modello: report/RIGA_UBS_R83.txt. Uso: python3 gen_boot_ubs_r84.py <PIN40 della riga lunga> <SHA256 della riga lunga>"""
import sys, os, re
PIN, SHA = sys.argv[1], sys.argv[2].upper()
os.chdir(os.path.dirname(os.path.abspath(__file__)))
t = open('../report/RIGA_UBS_R83.txt', encoding='ascii').read()
def sost(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:80])
    t = t.replace(a, b)
OLD40 = list(set(re.findall(r"\b[0-9a-f]{40}\b", t)))[0]; OLDSHA = list(set(re.findall(r"\b[0-9A-F]{64}\b", t)))[0]
sost(OLD40, PIN, t.count(OLD40)); sost(OLDSHA, SHA, t.count(OLDSHA))
sost("RIGA_LANCIA_UBS_R83.txt", "RIGA_LANCIA_UBS_R84.txt", t.count("RIGA_LANCIA_UBS_R83.txt"))
a = t.index("Questa e la riga CORTA di UBS R83:"); b = t.index(": scarica dal commit inchiodato")
t = t[:a] + ("Questa e la riga CORTA di UBS R84 (coda): Luna AI Pro 1.60 (set Luna_4%DD) e Stability Pro V2.0 (set low e medium-low risk), EURUSD M5, tick reali 2025-01..2026-11-13 a deposito 80000, con orario Luna 0/1/2, controlli a 1 minuto, riproduzione del 2025 a 4000 e una passata a 1409 = 11 passate, solo tester, stima 3-5 ore, un tester alla volta; servono sul terminale principale BCM i due .ex5 del Market (Luna_AI_PRO_MT5_WSC_1.60.ex5 e Stability_Pro_WSC_V2.0.ex5, gia installati: in MQL5\\Experts) e sul Desktop (o Download/Documenti) gli zip dei set originali di Wim Luna-Set-Files.zip e Stability-Pro-Set-Files.zip, nessun file nuovo") + t[b:]
sost("report/UBS_R83_CRITERI_2026-12-20.md", "report/UBS_R84_CRITERI_2026-12-20.md")
open('../report/RIGA_UBS_R84.txt', 'w', encoding='ascii').write(t)
print('boot', len(t), t.count('\n'))
