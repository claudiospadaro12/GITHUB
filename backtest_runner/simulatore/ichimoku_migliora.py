#!/usr/bin/env python3
"""Leve di miglioramento di Gold_Ichimoku_TK (oro H1 FTMO): una alla volta. Uso: ichimoku_migliora.py <out_csv>"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/ea_factory'); sys.path.insert(0, '/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, gold_ichimoku_tk as G
def pf(r):
    g = r[r > 0].sum(); p = -r[r < 0].sum(); return g / p if p > 0 else float('nan')
def wilder_adx(d, n=14):
    h, l, c = d.high, d.low, d.close; up = h.diff(); dn = -l.diff()
    pdm = np.where((up > dn) & (up > 0), up, 0.0); mdm = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    a = 1.0 / n; atr = tr.ewm(alpha=a, adjust=False).mean()
    pdi = 100 * pd.Series(pdm, d.index).ewm(alpha=a, adjust=False).mean() / atr; mdi = 100 * pd.Series(mdm, d.index).ewm(alpha=a, adjust=False).mean() / atr
    dx = 100 * (pdi - mdi).abs() / (pdi + mdi).replace(0, np.nan); return dx.ewm(alpha=a, adjust=False).mean()
def bbwidth(d, n=20, k=2.0): return 2 * k * d.close.rolling(n).std(ddof=0)
def simula(d, S, ok, exit_mode='cross', cost=0.35, swap_long=0.055, slm=1.5, trail_m=3.0, tp_r=2.0):
    idx = d.index; O = d.open.values; H = d.high.values; L = d.low.values; C = d.close.values; n = len(d); A = S.atr.values
    UP = (S.up & S.ku).values & ok; XD = S.dw.values; KJ = S.kj.values; rows = []; i = 60; free = 0
    while i < n - 2:
        if not UP[i] or i < free or not A[i] > 0: i += 1; continue
        e = i + 1; ent = O[e]; dist = 1.5 * A[i]; sl = ent - dist; tp = ent + tp_r * dist if exit_mode == 'tp' else None; ext = ent; j = e; ex = None
        while j < n:
            if O[j] <= sl: ex = O[j]; break
            if L[j] <= sl: ex = sl; break
            if tp is not None and H[j] >= tp: ex = tp; break
            if exit_mode == 'trail':
                ext = max(ext, H[j]); sl = max(sl, ext - trail_m * A[j - 1]) if j > e else sl
            sig_x = XD[j] or (exit_mode == 'kijun' and C[j] < KJ[j])
            if sig_x and j + 1 < n: ex = O[j + 1]; j += 1; break
            j += 1
        if ex is None: break
        nights = (idx[j].normalize() - idx[e].normalize()).days; sw = swap_long * ent * nights / 365.0
        rows.append((idx[e], idx[j], (ex - ent) / dist, (cost + sw) / dist, idx[e].hour))
        free = j; i = max(i + 1, j)
    t = pd.DataFrame(rows, columns=['ts_open', 'ts_close', 'R_gross', 'cost_R', 'hour']); t['Rn'] = t.R_gross - t.cost_R; t['y'] = t.ts_open.dt.year; return t
def ddR(t):
    c = t.sort_values('ts_close').Rn.cumsum().values; return (np.maximum.accumulate(c) - c).max()
if __name__ == '__main__':
    d, m = F.carica_mercato('XAUUSD'); S = G.segnali(d); n = len(d); T = np.ones(n, bool)
    adx = wilder_adx(d).values > 22; kj = (d.close > S.kj).values; w = bbwidth(d); exp_ = (w >= w.rolling(50).mean() * 0.8).values
    d1 = d.close.resample('1D').last().dropna(); sma = d1.rolling(200).mean(); reg = (d1.shift(1) > sma.shift(1)); reg = reg.reindex(d.index, method='ffill').fillna(False).values
    hr = (d.index.hour < 18)
    V = [('B0 base', T, 'cross'), ('L1 ADX>22', adx, 'cross'), ('L2 Kijun', kj, 'cross'), ('L3 espansione BB', exp_, 'cross'), ('L4 uscita Kijun', T, 'kijun'),
         ('L5 chandelier 3', T, 'trail'), ('L6 TP 2R', T, 'tp'), ('L7 regime D1 SMA200', reg, 'cross'), ('L8 no ore 18-23', hr, 'cross')]
    rows = []; base = None
    for nome, ok, ex in V:
        t = simula(d, S, ok, ex); 
        if base is None: base = t
        r = dict(leva=nome, n=len(t), ret=len(t) / len(base), dd_R=ddR(t))
        for lab, a, b in (('IS', 2004, 2014), ('OOS', 2015, 2022), ('HO', 2023, 2026)):
            x = t[(t.y >= a) & (t.y <= b)]; r['pf_' + lab] = pf(x.Rn); r['n_' + lab] = len(x)
        r['anni_pos'] = (t.groupby('y').Rn.sum() > 0).mean(); rows.append(r)
        print('%-22s n=%4d (%3.0f%%) PF IS %.2f OOS %.2f HO %.2f | DD %.1fR | anni+ %.0f%%' % (nome, r['n'], 100 * r['ret'], r['pf_IS'], r['pf_OOS'], r['pf_HO'], r['dd_R'], 100 * r['anni_pos']))
    pd.DataFrame(rows).to_csv(sys.argv[1], index=False)
