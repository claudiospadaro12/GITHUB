#!/usr/bin/env python3
"""Replica Python di ABTG_HARSI su oro M5. Uso: harsi_gold.py <out_prefix>"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/backtest_runner/simulatore')
import ichitrend_gold as G0
def rsi(x, n=14):
    d = x.diff(); up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))
def harsi(d, n=14):
    ro, rh, rl, rc = rsi(d.open, n), rsi(d.high, n), rsi(d.low, n), rsi(d.close, n)
    hi = np.maximum(rh, rl); lo = np.minimum(rh, rl); hc = ((ro + hi + lo + rc) / 4).values
    ho = np.empty(len(hc)); ho[0] = (ro.iloc[0] + rc.iloc[0]) / 2
    for i in range(1, len(hc)): ho[i] = (ho[i - 1] + hc[i - 1]) / 2 if not np.isnan(hc[i - 1]) else (ro.iloc[i] + rc.iloc[i]) / 2
    return pd.Series(hc, d.index), pd.Series(ho, d.index), rc
def segnali(d):
    hc, ho, rc = harsi(d)
    gp = (hc.shift() >= ho.shift()); rp = (hc.shift() < ho.shift()); gn = hc >= ho; rn = hc < ho
    sh = (hc >= 70) & (rc >= 80) & gp & rn & (rc < rc.shift()); lg = (hc <= 30) & (rc <= 20) & rp & gn & (rc > rc.shift())
    return np.where(lg, 1, np.where(sh, -1, 0))
def simula(d, sig, rmult, cost=0.35, buf=0.02, look=3):
    O = d.open.values; H = d.high.values; L = d.low.values; n = len(d); idx = d.index
    lo3 = d.low.rolling(look).min().values; hi3 = d.high.rolling(look).max().values; rows = []; i = 400; free = 0
    while i < n - 2:
        s = sig[i]
        if s == 0 or i < free: i += 1; continue
        e = i + 1; ent = O[e]; sl = (lo3[i] - buf) if s > 0 else (hi3[i] + buf); dist = (ent - sl) if s > 0 else (sl - ent)
        if dist <= 0.05: i += 1; continue
        tp = ent + s * rmult * dist; j = e; ex = None; kind = ''
        while j < n:
            if s > 0:
                if O[j] <= sl: ex = O[j]; kind = 'SL'; break
                if L[j] <= sl: ex = sl; kind = 'SL'; break
                if H[j] >= tp: ex = tp; kind = 'TP'; break
            else:
                if O[j] >= sl: ex = O[j]; kind = 'SL'; break
                if H[j] >= sl: ex = sl; kind = 'SL'; break
                if L[j] <= tp: ex = tp; kind = 'TP'; break
            j += 1
        if ex is None: break
        rows.append((idx[e], idx[j], 'XAUUSD', 'long' if s > 0 else 'short', 'HARSI', ent, s * (ex - ent) / dist, cost / dist, kind, dist, j - e))
        free = j + 1; i = max(i + 1, j + 1)
    return pd.DataFrame(rows, columns=['ts_open', 'ts_close', 'symbol', 'side', 'tag', 'entry', 'R_gross', 'cost_R', 'exit_kind', 'risk_price', 'bars'])
if __name__ == '__main__':
    d = G0.carica(); sig = segnali(d); print('segnali', int((sig != 0).sum()), 'long', int((sig > 0).sum()), 'short', int((sig < 0).sum()), flush=True)
    for r in (0.5, 1.0, 1.5, 2.0):
        t = simula(d, sig, r); t['Rn'] = t.R_gross - t.cost_R; t['y'] = t.ts_open.dt.year; t.to_csv('%s_R%s.csv' % (sys.argv[1], r), index=False)
        out = []
        for a, b in ((2004, 2014), (2015, 2022), (2023, 2026)):
            x = t[(t.y >= a) & (t.y <= b)]; out.append('%.2f/%.2f n=%d' % (G0.pf(x.Rn), G0.pf(x.R_gross), len(x)))
        print('TP %.1fR | IS %s | OOS %s | HO %s | win%% %.0f costoR %.2f anni+ %d/%d' % (r, out[0], out[1], out[2], 100 * (t.Rn > 0).mean(), t.cost_R.mean(), int((t.groupby('y').Rn.sum() > 0).sum()), t.y.nunique()), flush=True)
