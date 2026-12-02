#!/usr/bin/env python3
"""Replica Python di ABTG_MeanRevert (fade dell'estremo di N barre H1, TP al centro del range, SL specchio). Uso: meanrevert_fx.py <out_csv> [N=200]"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/ea_factory')
import fastsim as F
def pf(r):
    g = r[r > 0].sum(); p = -r[r < 0].sum(); return g / p if p > 0 else float('nan')
def prepara(d, N):
    h, l = d.high, d.low
    return pd.DataFrame(dict(mx=h.rolling(N).max(), mn=l.rolling(N).min(), isl=(l <= l.rolling(N).min()), ish=(h >= h.rolling(N).max())), index=d.index)
def simula(d, S, m, rnd=None, tag=''):
    idx = d.index; O = d.open.values; H = d.high.values; L = d.low.values; n = len(d); mx = S.mx.values; mn = S.mn.values
    if rnd is None: SIG = np.where(S.isl.values & ~S.ish.values, 1, np.where(S.ish.values & ~S.isl.values, -1, 0))
    else: SIG = rnd
    rows = []; i = 250; free = 0; cost = m['cost_abs']
    while i < n - 2:
        s = SIG[i]
        if s == 0 or i < free or not (mx[i] > mn[i]): i += 1; continue
        e = i + 1; ent = O[e]; mid = (mx[i] + mn[i]) / 2
        if rnd is not None: s = 1 if ent < mid else -1
        tp = mid; 
        if (s > 0 and tp <= ent) or (s < 0 and tp >= ent): i += 1; continue
        dist = abs(tp - ent); sl = ent - s * dist; j = e; ex = None; kind = ''; mfe = mae = 0.0
        while j < n:
            if s > 0:
                if O[j] <= sl: ex = O[j]; kind = 'SL'; break
                if L[j] <= sl: ex = sl; kind = 'SL'; break
                if H[j] >= tp: ex = tp; kind = 'TP'; break
                mfe = max(mfe, H[j] - ent); mae = max(mae, ent - L[j])
            else:
                if O[j] >= sl: ex = O[j]; kind = 'SL'; break
                if H[j] >= sl: ex = sl; kind = 'SL'; break
                if L[j] <= tp: ex = tp; kind = 'TP'; break
                mfe = max(mfe, ent - L[j]); mae = max(mae, H[j] - ent)
            j += 1
        if ex is None: break
        rows.append((idx[e], idx[j], 'long' if s > 0 else 'short', ent, s * (ex - ent) / dist, cost / dist, mae / dist, mfe / dist, dist, kind, j - e, idx[e].hour))
        free = j; i = max(i + 1, j)
    t = pd.DataFrame(rows, columns=['ts_open', 'ts_close', 'side', 'entry', 'R_gross', 'cost_R', 'mae_R', 'mfe_R', 'risk_price', 'exit_kind', 'bars', 'hour'])
    t['symbol'] = tag; t['tag'] = 'MeanRevert'; t['atr_entry'] = np.nan; return t
if __name__ == '__main__':
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 200; allt = []
    print('%-10s %5s | IS PF netto/lordo n | OOS | HO | anni+' % ('mercato', 'n'))
    for nome in ['XAUUSD'] + [k for k in F.MERCATI if k.startswith('FX_')]:
        d, m = F.carica_mercato(nome); S = prepara(d, N); t = simula(d, S, m, tag=nome); t['Rn'] = t.R_gross - t.cost_R; t['y'] = t.ts_open.dt.year; allt.append(t)
        out = []
        for a, b in m['periodi']:
            x = t[(t.y >= a) & (t.y <= b)]; out.append('%.2f/%.2f %4d' % (pf(x.Rn), pf(x.R_gross), len(x)))
        print('%-10s %5d | %s | anni+ %d/%d' % (nome, len(t), ' | '.join(out), int((t.groupby('y').Rn.sum() > 0).sum()), t.y.nunique()))
    T = pd.concat(allt).sort_values('ts_open'); T.to_csv(sys.argv[1], index=False)
    T['Rn'] = T.R_gross - T.cost_R; T['y'] = T.ts_open.dt.year
    for lab, a, b in (('IS 2004-14', 2004, 2014), ('OOS 2015-22', 2015, 2022), ('HO 2023-26', 2023, 2026)):
        x = T[(T.y >= a) & (T.y <= b)]; print('POOLED %-12s n=%5d PF netto %.2f lordo %.2f Rn %+.3f costo %.3fR win%% %.0f' % (lab, len(x), pf(x.Rn), pf(x.R_gross), x.Rn.mean(), x.cost_R.mean(), 100 * (x.Rn > 0).mean()))
    for s in ('long', 'short'):
        x = T[T.side == s]; print('POOLED', s, 'n', len(x), 'PF netto %.2f lordo %.2f' % (pf(x.Rn), pf(x.R_gross)))
