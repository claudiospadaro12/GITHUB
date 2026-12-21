#!/usr/bin/env python3
"""Riga CORTA di UBS R85 (Luna + Stability). Modello: report/RIGA_UBS_R85.txt. Uso: python3 gen_boot_ubs_r84.py <PIN40 della riga lunga> <SHA256 della riga lunga>"""
import sys, os, re
PIN, SHA = sys.argv[1], sys.argv[2].upper()
os.chdir(os.path.dirname(os.path.abspath(__file__)))
t = open('../report/RIGA_UBS_R85.txt', encoding='ascii').read()
def sost(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:80])
    t = t.replace(a, b)
OLD40 = list(set(re.findall(r"\b[0-9a-f]{40}\b", t)))[0]; OLDSHA = list(set(re.findall(r"\b[0-9A-F]{64}\b", t)))[0]
sost(OLD40, PIN, t.count(OLD40)); sost(OLDSHA, SHA, t.count(OLDSHA))
sost("RIGA_LANCIA_UBS_R84.txt", "RIGA_LANCIA_UBS_R85.txt", t.count("RIGA_LANCIA_UBS_R84.txt"))
a = t.index("Questa e la riga CORTA di UBS R84"); b = t.index(": scarica dal commit inchiodato")
t = t[:a] + ("Questa e la riga CORTA di UBS R85: Stability Pro low risk a LOTTO RIDOTTO (deposito del tester 32000 e 20000, lotti circa 0,40x e 0,25x, DD da leggere contro 80000) e CHIUSURA DEL VENERDI emulata con 46 segmenti settimanali dal 01/01 al 13/11/2026 (Stability low a 32000 e Luna AI Pro set 4%DD a 80000) = 94 passate, solo tester, stima 6-9 ore, un tester alla volta; servono sul terminale principale BCM gli stessi .ex5 e gli stessi zip dei set di R84 (Luna-Set-Files.zip e Stability-Pro-Set-Files.zip sul Desktop), nessun file nuovo") + t[b:]
sost("report/UBS_R84_CRITERI_2026-12-20.md", "report/UBS_R85_CRITERI_2026-12-21.md")
open('../report/RIGA_UBS_R85.txt', 'w', encoding='ascii').write(t)
print('boot', len(t), t.count('\n'))
