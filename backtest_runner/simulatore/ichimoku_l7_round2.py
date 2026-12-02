#!/usr/bin/env python3
"""Round 2 su L7 (regime D1) di Gold_Ichimoku_TK. Uso: ichimoku_l7_round2.py <out_csv>"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/ea_factory'); sys.path.insert(0, '/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, gold_ichimoku_tk as G, ichimoku_migliora as M, json
def reg(d, n):
    d1 = d.close.resample('1D').last().dropna(); sma = d1.rolling(n).mean(); r = (d1.shift(1) > sma.shift(1))
    return r.reindex(d.index, method='ffill').fillna(False).values
def per(t, a, b): return t[(t.y >= a) & (t.y <= b)]
def pf(r): return M.pf(r)
def dd(t): return M.ddR(t)
d, m = F.carica_mercato('XAUUSD'); S = G.segnali(d); T = np.ones(len(d), bool)
base = M.simula(d, S, T, 'cross'); rows = []; runs = {}
for n in (None, 100, 150, 200, 250, 300):
    ok = T if n is None else reg(d, n); t = M.simula(d, S, ok, 'cross'); runs[n] = t
    r = dict(sma=n or 0, n=len(t), ret=len(t) / len(base), dd_R=dd(t), anni_pos=(t.groupby('y').Rn.sum() > 0).mean())
    for lab, a, b in (('IS', 2004, 2014), ('OOS', 2015, 2022), ('HO', 2023, 2026)): r['pf_' + lab] = pf(per(t, a, b).Rn); r['n_' + lab] = len(per(t, a, b))
    c2 = t.copy(); c2['Rn'] = c2.R_gross - 2 * c2.cost_R; r['pf_costi2'] = pf(c2.Rn); rows.append(r)
    print('SMA %-4s n=%4d (%3.0f%%) PF IS %.2f OOS %.2f HO %.2f | costi x2 %.2f | DD %.1fR | anni+ %.0f%%' % (n or 'base', len(t), 100 * r['ret'], r['pf_IS'], r['pf_OOS'], r['pf_HO'], r['pf_costi2'], r['dd_R'], 100 * r['anni_pos']))
pd.DataFrame(rows).to_csv(sys.argv[1], index=False)
# ingressi casuali: sottoinsiemi della base con stessa numerosita' (SMA 200)
rng = np.random.default_rng(20261202); t200 = runs[200]; k = len(t200)
bis = per(base, 2004, 2014); boos = per(base, 2015, 2022); ntot = len(base)
pis, poos, dds = [], [], []
for _ in range(2000):
    idx = rng.choice(ntot, k, replace=False); s = base.iloc[np.sort(idx)]
    pis.append(pf(per(s, 2004, 2014).Rn)); poos.append(pf(per(s, 2015, 2022).Rn)); dds.append(dd(s))
f = lambda arr, v: 100 * np.mean(np.array(arr) < v)
print('RANDOM (k=%d): rango PF IS %.0f, PF OOS %.0f; DD filtro %.1fR contro mediana casuale %.1fR (rango DD %.0f, basso = meglio)' % (k, f(pis, runs[200].pipe(lambda x: pf(per(x, 2004, 2014).Rn))), f(poos, pf(per(t200, 2015, 2022).Rn)), dd(t200), np.median(dds), f(dds, dd(t200))))
# correlazione con GoldenZoe V0 (fastsim)
sp = json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_GoldenZoeV0.json')); dz, mz = F.carica_mercato(sp['market']); Z = F.simula(sp, dz, mz); Z = Z[Z.t_in.dt.year >= mz['periodi'][0][0]]
def agg(df, col, R, fr): s = df.set_index(col)[R]; return s.groupby(s.index.to_period(fr)).sum()
for nm, t in (('base', base), ('SMA200', t200)):
    out = []
    for fr in ('M', 'W'):
        x = pd.concat([agg(t, 'ts_close', 'Rn', fr), agg(Z, 't_out', 'R', fr)], axis=1, keys=['a', 'z']).fillna(0.0); out.append('%s %.2f' % (fr, x.a.corr(x.z)))
    print('correlazione con GoldenZoe V0 (%s): %s' % (nm, ' / '.join(out)))
# rischio per la prop: rischio per operazione che porta il DD chiuso sotto 8%
for nm, t in (('base', base), ('SMA200', t200)):
    c = t.sort_values('ts_close').Rn.cumsum().values; dr = (np.maximum.accumulate(c) - c).max(); print('%s: rischio per op per DD<8%%: %.2f%% (a 0,5%% DD %.1f%%)' % (nm, 8.0 / dr, 0.5 * dr))
