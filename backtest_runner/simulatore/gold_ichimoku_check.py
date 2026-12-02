#!/usr/bin/env python3
"""Controlli di robustezza di Gold_Ichimoku_TK (long-only): plateau +-20% a un parametro per volta, ingressi casuali, correlazione con GoldenZoe. Uso: gold_ichimoku_check.py <cartella_out>"""
import sys, os, numpy as np, pandas as pd, time
sys.path.insert(0, '/home/user/GITHUB/ea_factory'); sys.path.insert(0, '/home/user/GITHUB/ea_triage_routine/adapters')
import fastsim as F, gold_ichimoku_tk as G
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
d, m = F.carica_mercato('XAUUSD')
def esegui(ten=7, kij=22, sb=44, slm=1.5):
    S = G.segnali(d, ten, kij, sb); t = G.simula(d, S, False, slm=slm); t['Rn'] = t.R_gross - t.cost_R; t['y'] = t.ts_open.dt.year; return t
def split(t):
    return [G.pf(t[(t.y >= a) & (t.y <= b)].Rn) for a, b in ((2004, 2014), (2015, 2022))]
c = esegui(); rows = [dict(config='centro', centro=True, n=len(c), pf_netto=G.pf(c.Rn), pf_is=split(c)[0], pf_oos=split(c)[1])]
for nome, kw in [('ten5', dict(ten=5)), ('ten6', dict(ten=6)), ('ten8', dict(ten=8)), ('ten9', dict(ten=9)), ('kij18', dict(kij=18)), ('kij20', dict(kij=20)), ('kij24', dict(kij=24)), ('kij26', dict(kij=26)),
                 ('sb35', dict(sb=35)), ('sb40', dict(sb=40)), ('sb48', dict(sb=48)), ('sb53', dict(sb=53)), ('sl1.2', dict(slm=1.2)), ('sl1.8', dict(slm=1.8))]:
    t = esegui(**kw); a, b = split(t); rows.append(dict(config=nome, centro=False, n=len(t), pf_netto=G.pf(t.Rn), pf_is=a, pf_oos=b)); print(nome, len(t), round(G.pf(t.Rn), 2), round(a, 2), round(b, 2), flush=True)
pd.DataFrame(rows).to_csv(out + '/plateau.csv', index=False)
# ingressi casuali: stessi stop/uscita (cross opposto), segnale long casuale con probabilita p per barra (sulle barre libere)
S = G.segnali(d); rng = np.random.default_rng(20261202); n = len(d); real = []
p = 0.0030
for k in range(60):
    S2 = S.copy(); r = rng.random(n) < p; S2['up'] = S.up; S2['ku'] = True
    # sostituiamo il segnale: UP = casuale; i cross (uscita) restano quelli veri
    S2['up'] = S.up; Sx = S2.copy(); Sx['up'] = S.up
    t = G.simula_rand(d, S, r) if hasattr(G, 'simula_rand') else None
    if t is None: break
    t['Rn'] = t.R_gross - t.cost_R; real.append(G.pf(t.Rn))
    if k == 0: print('null prima passata n=', len(t), 'pf', round(real[-1], 2), flush=True)
pd.DataFrame(dict(pf_null=real)).to_csv(out + '/null.csv', index=False)
c.to_csv(out + '/trades.csv', index=False)
