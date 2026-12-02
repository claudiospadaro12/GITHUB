#!/usr/bin/env python3
"""Replica Python di IchiTrend_Gold_Base (oro M5). Uso: python3 ichitrend_gold.py <out.csv> [ottimista]"""
import sys, os, glob, numpy as np, pandas as pd
CACHE = '/tmp/claude-0/eaf_cache/XAU_M5.pkl'
def carica():
    if os.path.exists(CACHE): return pd.read_pickle(CACHE)
    parts = []
    seen = {}
    for f in sorted(glob.glob('/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_*.csv')):
        seen[os.path.basename(f)] = f   # se ci sono doppioni (2014, 2018) vince l'ultimo
    for f in seen.values():
        x = pd.read_csv(f, sep=';'); x['t'] = pd.to_datetime(x['time'], format='%Y.%m.%d %H:%M')
        x = x[~((x.t.dt.hour == 0) & (x.t.dt.minute == 0) & (x.tickvol > 2000))]
        x = x.set_index('t')[['open', 'high', 'low', 'close']]
        parts.append(x.resample('5min').agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna())
    d = pd.concat(parts); d = d[~d.index.duplicated()].sort_index(); d.to_pickle(CACHE); return d
def sma(x, n): return x.rolling(n).mean()
def segnali(d, ten=9, kij=26, sb=52, bbp=20, bbd=2.0, atrp=14):
    h, l, c = d.high, d.low, d.close
    tenk = (h.rolling(ten).max() + l.rolling(ten).min()) / 2
    kijn = (h.rolling(kij).max() + l.rolling(kij).min()) / 2
    spa = ((tenk + kijn) / 2).shift(kij); spb = ((h.rolling(sb).max() + l.rolling(sb).min()) / 2).shift(kij)
    top = np.maximum(spa, spb); bot = np.minimum(spa, spb)
    m = sma(c, bbp); s = c.rolling(bbp).std(ddof=0); up = m + bbd * s; lo = m - bbd * s
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1); atr = sma(tr, atrp)
    tu = (tenk > kijn) & (c > top); td = (tenk < kijn) & (c < bot)
    bu = (c.shift() <= up.shift()) & (c > up); bd = (c.shift() >= lo.shift()) & (c < lo)
    sig = np.where(tu & bu, 1, np.where(td & bd, -1, 0))
    return pd.DataFrame(dict(sig=sig, atr=atr, dist_kumo=np.where(tu, (c - top), np.where(td, (bot - c), np.nan)), bw=(up - lo), tenk=tenk, kijn=kijn), index=d.index)
def simula(d, S, ott=False, cost=0.35, swap_long=0.055, sl_mult=1.5, tr_mult=2.0):
    idx = d.index; O = d.open.values; H = d.high.values; L = d.low.values; C = d.close.values
    A = S.atr.values; sig = S.sig.values; n = len(d); rows = []; i = 60; free = 0
    while i < n - 1:
        if sig[i] == 0 or i < free or not (A[i] > 0): i += 1; continue
        side = int(sig[i]); e = i + 1; ent = O[e]; dist = sl_mult * A[i]; sl = ent - side * dist
        mfe = 0.0; mae = 0.0; j = e; ex = None; kind = 'FINE'; trailed = False
        while j < n:
            lo_, hi_ = L[j], H[j]
            if side > 0:
                if O[j] <= sl: ex = O[j]; kind = 'SL' if not trailed else 'TRAIL'; break
                if lo_ <= sl: ex = sl; kind = 'SL' if not trailed else 'TRAIL'; break
                mfe = max(mfe, hi_ - ent); mae = max(mae, ent - lo_)
                ref = hi_ if ott else H[j - 1] if j > e else ent
                nsl = ref - tr_mult * A[j - 1]
                if nsl > sl and nsl > ent: sl = nsl; trailed = True
            else:
                if O[j] >= sl: ex = O[j]; kind = 'SL' if not trailed else 'TRAIL'; break
                if hi_ >= sl: ex = sl; kind = 'SL' if not trailed else 'TRAIL'; break
                mfe = max(mfe, ent - lo_); mae = max(mae, hi_ - ent)
                ref = lo_ if ott else L[j - 1] if j > e else ent
                nsl = ref + tr_mult * A[j - 1]
                if nsl < sl and nsl < ent: sl = nsl; trailed = True
            j += 1
        if ex is None: break
        nights = (idx[min(j, n - 1)].normalize() - idx[e].normalize()).days
        swap = (swap_long * ent * nights / 365.0) if side > 0 else 0.0
        rows.append(dict(ts_open=idx[e], ts_close=idx[min(j, n - 1)], symbol='XAUUSD', side='long' if side > 0 else 'short', tag='IchiTrend', entry=ent,
                         R_gross=side * (ex - ent) / dist, cost_R=(cost + swap) / dist, mae_R=mae / dist, mfe_R=mfe / dist, atr_entry=A[i], exit_kind=kind,
                         bars=j - e + 1, dist_kumo_atr=S.dist_kumo.values[i] / A[i], bw_atr=S.bw.values[i] / A[i], hour=idx[e].hour))
        free = j; i = max(i + 1, j)
    return pd.DataFrame(rows)
def pf(r): 
    g = r[r > 0].sum(); p = -r[r < 0].sum(); return g / p if p > 0 else float('nan')
if __name__ == '__main__':
    out = sys.argv[1]; ott = len(sys.argv) > 2
    d = carica(); S = segnali(d); t = simula(d, S, ott); t.to_csv(out, index=False)
    t['Rn'] = t.R_gross - t.cost_R; t['y'] = t.ts_open.dt.year
    for nome, a, b in (('IS 2004-14', 2004, 2014), ('OOS 2015-22', 2015, 2022), ('HO 2023-26', 2023, 2026), ('TUTTO', 2004, 2026)):
        x = t[(t.y >= a) & (t.y <= b)]
        print('%-12s n=%5d  PF netto %.2f  PF lordo %.2f  R medio netto %+.3f  costo medio %.3fR  win%% %.0f' % (nome, len(x), pf(x.Rn), pf(x.R_gross), x.Rn.mean(), x.cost_R.mean(), 100 * (x.Rn > 0).mean()))
    print('uscite:', t.exit_kind.value_counts().to_dict(), '| anni positivi', int((t.groupby('y').Rn.sum() > 0).sum()), '/', t.y.nunique())
