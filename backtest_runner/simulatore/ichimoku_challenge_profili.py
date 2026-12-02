#!/usr/bin/env python3
"""Challenge 80k con Gold_Ichimoku_TK a 3 profili di rischio. Uso: ichimoku_challenge_profili.py <out_csv>"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/ea_factory'); sys.path.insert(0, '/home/user/GITHUB/backtest_runner/simulatore')
import fastsim as F, gold_ichimoku_tk as G, ichimoku_migliora as M
d, m = F.carica_mercato('XAUUSD'); S = G.segnali(d); t = M.simula(d, S, np.ones(len(d), bool), 'cross').reset_index(drop=True)
idx = d.index; A = S.atr.values; O = d.open.values; L = d.low.values; C = d.close.values; sw = 0.055
rows = []
for r in t.itertuples():
    e = idx.get_loc(r.ts_open); j = idx.get_loc(r.ts_close); ent = O[e]; dist = 1.5 * A[e - 1]; cr = r.cost_R
    seg = pd.DataFrame({'lo': L[e:j + 1], 'cl': C[e:j + 1]}, index=idx[e:j + 1]); seg['dd'] = seg.index.normalize(); g = seg.groupby('dd')
    fmin = ((g.lo.min() - ent) / dist - cr).clip(lower=-1.0 - cr).values; fend = ((g.cl.last() - ent) / dist - cr).values
    days = g.lo.min().index.values
    rows.append((days, fmin, fend, r.Rn))
OPEN = t.ts_open.dt.normalize().values; CLOSE = t.ts_close.dt.normalize().values
B0 = 80000.0; CAP = 900
def phase(start, target, risk):
    s = np.datetime64(pd.Timestamp(start)); k0 = np.searchsorted(t.ts_open.values, np.datetime64(pd.Timestamp(start)))
    Bc = B0; eq_prev = B0; peak = B0; mx = 0.0; mdd = 0.0; n_ = 0
    for k in range(k0, len(t)):
        days, fmin, fend, Rn = rows[k]; size = Bc * risk / 100.0
        for q, dday in enumerate(days):
            n_ += 1
            if (dday - s).astype('timedelta64[D]').astype(int) > CAP * 1.4: return 'timeout', None, mx, mdd
            last = q == len(days) - 1
            emin = Bc + size * fmin[q]; loss = eq_prev - emin; mx = max(mx, loss / B0)
            if loss >= 0.05 * B0: return 'daily', dday, mx, mdd
            if emin <= 0.9 * B0: return 'total', dday, mx, mdd
            eq_end = Bc + size * (Rn if last else fend[q]); peak = max(peak, eq_end); mdd = max(mdd, (peak - emin) / B0); eq_prev = eq_end
        Bc += size * Rn; eq_prev = Bc
        if Bc >= B0 * (1 + target): return 'pass', days[-1], mx, mdd
    return 'open', None, mx, mdd
def run(starts, risk):
    tot = []; ok = fail_d = fail_t = to = op = 0; mxs = []; mdds = []
    for st in starts:
        o1, d1, m1, dd1 = phase(st, 0.10, risk); mxs.append(m1); mdds.append(dd1)
        if o1 == 'daily': fail_d += 1; continue
        if o1 == 'total': fail_t += 1; continue
        if o1 == 'timeout': to += 1; continue
        if o1 == 'open': op += 1; continue
        n1 = pd.Timestamp(d1) + pd.Timedelta(days=1); o2, d2, m2, dd2 = phase(n1, 0.05, risk); mxs.append(m2); mdds.append(dd2)
        if o2 == 'daily': fail_d += 1; continue
        if o2 == 'total': fail_t += 1; continue
        if o2 in ('timeout', 'open'): to += 1; continue
        tot.append((pd.Timestamp(d2) - pd.Timestamp(st)).days); ok += 1
    n = len(starts)
    return dict(n=n, ok=ok, fail_daily=fail_d, fail_total=fail_t, timeout_open=to + op, med=float(np.median(tot)) if tot else np.nan, p75=float(np.percentile(tot, 75)) if tot else np.nan, worst_day=100 * max(mxs), mdd=100 * max(mdds))
G_ = {'A (mensili 2005-2024)': [str(x.date()) for x in pd.date_range('2005-01-01', '2024-09-01', freq='MS')],
      'B (mensili 2021-2024)': [str(x.date()) for x in pd.date_range('2021-01-01', '2024-09-01', freq='MS')],
      'C (settimanali gen-giu 2025)': [str(x.date()) for x in pd.date_range('2025-01-01', '2025-06-30', freq='W-MON')]}
out = []
for nome, risk in (('PROP', 0.15), ('MEDIO', 0.30), ('ALTO', 0.50)):
    for g, st in G_.items():
        r = run(st, risk); r.update(profilo=nome, rischio=risk, gruppo=g); out.append(r)
        print('%-5s %.2f%% %-30s n=%3d ok=%3d fail(g/t)=%2d/%2d to=%3d med=%s p75=%s worst_day=%.2f%% mdd=%.1f%%' % (nome, risk, g, r['n'], r['ok'], r['fail_daily'], r['fail_total'], r['timeout_open'], r['med'], r['p75'], r['worst_day'], r['mdd']), flush=True)
pd.DataFrame(out).to_csv(sys.argv[1], index=False)
