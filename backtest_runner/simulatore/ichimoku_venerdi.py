#!/usr/bin/env python3
"""Gold_Ichimoku_TK con chiusura del venerdi (v3.10). Uso: ichimoku_venerdi.py"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/ea_factory'); sys.path.insert(0, '/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, gold_ichimoku_tk as G, ichimoku_migliora as M
def bcm_min(idx):
    days = pd.DatetimeIndex(idx.normalize().unique()); off = {}
    for dday in days: off[dday] = pd.Timestamp(dday).tz_localize('Europe/Rome', nonexistent='shift_forward', ambiguous=True).replace(hour=12).utcoffset().seconds // 3600 if False else int(pd.Timestamp(dday + pd.Timedelta(hours=12)).tz_localize('Europe/Rome').utcoffset().total_seconds() // 3600)
    o = np.array([off[x] for x in idx.normalize()]); return idx.hour.values * 60 + idx.minute.values - o * 60  # minuti BCM del giorno (puo uscire dal giorno: ok per il venerdi sera)
def simula(d, S, fri=True, cost=0.35, swap_long=0.055, slm=1.5, close_min=20 * 60, noentry_min=19 * 60 + 30):
    idx = d.index; O = d.open.values; H = d.high.values; L = d.low.values; C = d.close.values; n = len(d); A = S.atr.values
    UP = (S.up & S.ku).values; XD = S.dw.values; wd = idx.dayofweek.values; bm = bcm_min(idx); rows = []; i = 60; free = 0
    isfri = (wd == 4)
    while i < n - 2:
        e = i + 1
        if not UP[i] or i < free or not A[i] > 0: i += 1; continue
        if fri and isfri[e] and bm[e] >= noentry_min: i += 1; continue
        ent = O[e]; dist = slm * A[i]; sl = ent - dist; j = e; ex = None
        while j < n:
            if O[j] <= sl: ex = O[j]; break
            if L[j] <= sl: ex = sl; break
            if fri and isfri[j]:
                lastfri = (j + 1 >= n) or (idx[j + 1].normalize() != idx[j].normalize())
                if bm[j] >= close_min:
                    ex = (O[j] + C[j]) / 2 if bm[j] < close_min + 60 else O[j]; break
                if lastfri: ex = C[j]; break
            if XD[j] and j + 1 < n: ex = O[j + 1]; j += 1; break
            j += 1
        if ex is None: break
        nights = (idx[j].normalize() - idx[e].normalize()).days; sw = swap_long * ent * nights / 365.0
        rows.append((idx[e], idx[j], (ex - ent) / dist, (cost + sw) / dist, idx[e].hour))
        free = j; i = max(i + 1, j)
    t = pd.DataFrame(rows, columns=['ts_open', 'ts_close', 'R_gross', 'cost_R', 'hour']); t['Rn'] = t.R_gross - t.cost_R; t['y'] = t.ts_open.dt.year; return t
def rep(nome, t):
    r = {}
    for lab, a, b in (('IS', 2004, 2014), ('OOS', 2015, 2022), ('HO', 2023, 2026)): x = t[(t.y >= a) & (t.y <= b)]; r['pf_' + lab] = M.pf(x.Rn)
    c2 = t.copy(); c2['Rn'] = c2.R_gross - 2 * c2.cost_R; r['pf_costi2'] = M.pf(c2.Rn)
    we = ((t.ts_close.dt.normalize() - t.ts_open.dt.normalize()).dt.days >= 1) & ((t.ts_open.dt.dayofweek > t.ts_close.dt.dayofweek) | ((t.ts_close - t.ts_open).dt.days >= 7))
    print('%-8s n=%4d PF IS %.2f OOS %.2f HO %.2f | costi x2 %.2f | DD %.1fR | anni+ %.0f%% | R tot %.1f | weekend %.1f%%' % (nome, len(t), r['pf_IS'], r['pf_OOS'], r['pf_HO'], r['pf_costi2'], M.ddR(t), 100 * (t.groupby('y').Rn.sum() > 0).mean(), t.Rn.sum(), 100 * we.mean()))
    return r
if __name__ == '__main__':
    d, m = F.carica_mercato('XAUUSD'); S = G.segnali(d)
    b = simula(d, S, fri=False); f = simula(d, S, fri=True)
    print('controllo base == ichimoku_migliora:', len(b), len(M.simula(d, S, np.ones(len(d), bool), 'cross')))
    rep('base', b); rep('venerdi', f); f.to_pickle('/tmp/claude-0/ichi_venerdi_trades.pkl')
