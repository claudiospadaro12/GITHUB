#!/usr/bin/env python3
"""Correlazione di GBPUSD RSI pullback H4 (M5) con GoldenZoe (EAF_GoldenZoeF e V0, fastsim) e GoldenArtu (cella P3 del motore breakout, oro M1 FTMO). Profitti in R datati all'USCITA, somma mensile e settimanale."""
import sys, os, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F
def serie(spec_path):
    s = json.load(open(spec_path)); d, m = F.carica_mercato(s['market']); df = F.simula(s, d, m); return df[df.t_in.dt.year >= m['periodi'][0][0]]
A = serie('specs/m5/M5_FX_GBPUSD_RSIPB_opt.json'); Z = serie('specs/EAF_GoldenZoeF.json'); Z0 = serie('specs/EAF_GoldenZoeV0.json')
import motore_breakout_d1_v2 as B
G = B.cell('P3', True, 1.0, 3.0, False); G['t_out'] = pd.to_datetime(G['d'])
def agg(df, col, freq): s = df.set_index(col)['R']; return s.groupby(s.index.to_period(freq)).sum()
def corr(a, b, freq, y0, y1):
    x = pd.concat([a, b], axis=1, keys=['a', 'b']).fillna(0.0); x = x[(x.index.year >= y0) & (x.index.year <= y1)]
    return (round(float(x.a.corr(x.b)), 2), len(x)) if len(x) > 12 else (np.nan, len(x))
res = []
for nm, df in (('GoldenZoeF (venerdi)', Z), ('GoldenZoe V0', Z0), ('GoldenArtu P3', G)):
    col = 't_out'
    for freq, lab in (('M', 'mensile'), ('W', 'settimanale')):
        a = agg(A, 't_out', freq); b = agg(df, col, freq)
        for (y0, y1) in ((2005, 2026), (2005, 2014), (2015, 2022), (2023, 2026)):
            c, n = corr(a, b, freq, y0, y1); res.append((nm, lab, '%d-%d' % (y0, y1), c, n))
R = pd.DataFrame(res, columns=['EA', 'freq', 'periodo', 'corr', 'n'])
print(R.pivot_table(index=['EA', 'freq'], columns='periodo', values='corr').to_string())
x = pd.concat([agg(A, 't_out', 'M'), agg(Z, 't_out', 'M')], axis=1, keys=['a', 'z']).fillna(0.0)
print('mesi con GoldenZoeF in perdita (n=%d): R medio GBPUSD %.2f; in guadagno (n=%d): %.2f' % ((x.z < 0).sum(), x.a[x.z < 0].mean(), (x.z > 0).sum(), x.a[x.z > 0].mean()))
print('operazioni GBPUSD', len(A), 'anni', A.t_in.dt.year.min(), A.t_in.dt.year.max())
R.to_csv('CORR_GBPUSD_RSIPB_2026-12-01.csv', index=False)
