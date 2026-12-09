#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Incrocio EMA 9/21 dentro il box notturno: effetto sul prezzo. Criteri: report/MAXMIN_CROSS_EMA921_CRITERI_2026-12-09.md
Uso: python3 -I maxmin_cross.py out.txt"""
import sys, glob, math
import numpy as np, pandas as pd
OUT = sys.argv[1] if len(sys.argv) > 1 else None
lines = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
H1 = np.timedelta64(1, 'h')
def nth_sun(y, mo, n):
    d = pd.Timestamp(y, mo, 1); s = [d + pd.Timedelta(days=i) for i in range(31) if (d + pd.Timedelta(days=i)).month == mo and (d + pd.Timedelta(days=i)).weekday() == 6]; return s[n]
def bounds(kind):
    b = []
    for y in range(2002, 2029):
        if kind == 'us': a = nth_sun(y, 3, 1) + pd.Timedelta(hours=7); z = nth_sun(y, 11, 0) + pd.Timedelta(hours=6)
        else: a = nth_sun(y, 3, -1) + pd.Timedelta(hours=1); z = nth_sun(y, 10, -1) + pd.Timedelta(hours=1)
        b += [a.to_datetime64(), z.to_datetime64()]
    return np.array(b, dtype='datetime64[ns]')
BUS, BEU = bounds('us'), bounds('eu')
def dst(t, B): return (np.searchsorted(B, t, side='right') % 2) == 1
def to_cet(ts, kind):
    ts = ts.astype('datetime64[ns]')
    if kind == 'ftmo':
        g = ts - 2 * H1; u = ts - np.where(dst(g, BUS), 3, 2) * H1
    else:
        u0 = ts + 5 * H1; u = ts + np.where(dst(u0, BUS), 4, 5) * H1
    return u + np.where(dst(u, BEU), 2, 1) * H1
NB = 1260
def build(df, kind):
    t = pd.to_datetime(df['time'], format='%Y.%m.%d %H:%M').values.astype('datetime64[ns]')
    c = to_cet(t, kind); d = c.astype('datetime64[D]'); mn = ((c - d.astype('datetime64[ns]')) // np.timedelta64(1, 'm')).astype(int)
    k = mn < NB; d, mn = d[k], mn[k]; vals = [df[x].values[k] for x in ('open', 'high', 'low', 'close')]
    ud, inv = np.unique(d, return_inverse=True)
    A = [np.full((len(ud), NB), np.nan) for _ in range(4)]
    for arr, v in zip(A, vals): arr[inv, mn] = v
    return ud, A
def rd(fs, sep=';'):
    df = pd.concat([pd.read_csv(f, sep=sep) for f in fs]); df.columns = [c.lower() for c in df.columns]; return df
def load(m):
    if m == 'oro':
        df = rd(sorted(glob.glob('/tmp/claude-0/gold/ABTG_M1_XAUUSD_*.csv')))
        bad = df['time'].str.endswith(' 00:00') & (df['tickvol'] > 2000); df = df[~bad]; kind = 'ftmo'
    elif m == 'eur':
        fs = sorted(set(glob.glob('/tmp/claude-0/dati_ftmo*/ABTG_M1_EURUSD_*.csv')))
        df = rd(fs).drop_duplicates('time'); kind = 'ftmo'
    elif m == 'dow':
        fs = [f for f in sorted(glob.glob('/tmp/claude-0/us30/ABTG_M1_US30.cash_*.csv')) if '_2019' not in f]; df = rd(fs); kind = 'ftmo'
    else:
        tag = 'NASUSD' if m == 'nas' else 'SPXUSD'
        df = rd(sorted(glob.glob('/tmp/idx/%s_M1_*/%s_M1_*.csv' % (tag, tag))), sep=','); kind = 'ny'
    return build(df.sort_values('time'), kind)
WIN = {'oro': (480, 720), 'eur': (480, 720), 'nas': (930, 1080), 'spx': (930, 1080), 'dow': (930, 1080)}
HOR = (30, 60, 120, 240)
def tstat(x):
    x = np.asarray(x, float); x = x[~np.isnan(x)]
    if len(x) < 5: return np.nan, len(x)
    s = x.std(ddof=1); return (x.mean() / (s / math.sqrt(len(x))) if s > 0 else np.nan), len(x)
def analyse(m, BAR):
    ud, (O, Hh, Ll, C) = D[m]; nd = len(ud); nb = NB // BAR
    # box
    bh = np.nanmax(np.where(np.isnan(Hh[:, :360]), -np.inf, Hh[:, :360]), axis=1); bl = np.nanmin(np.where(np.isnan(Ll[:, :360]), np.inf, Ll[:, :360]), axis=1)
    nbox = (~np.isnan(Hh[:, :360])).sum(axis=1)
    cf = pd.DataFrame(C).ffill(axis=1).bfill(axis=1).values
    rs = lambda a, f: f(a.reshape(nd, nb, BAR), axis=2)
    import warnings; warnings.filterwarnings('ignore')
    c = cf[:, BAR - 1::BAR]; h = rs(np.where(np.isnan(Hh), cf, Hh), np.max); l = rs(np.where(np.isnan(Ll), cf, Ll), np.min)
    e9 = pd.DataFrame(c.T).ewm(span=9, adjust=False).mean().values.T; e21 = pd.DataFrame(c.T).ewm(span=21, adjust=False).mean().values.T
    pc = np.concatenate([c[:, :1], c[:, :-1]], axis=1)
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    atr = pd.DataFrame(tr.T).rolling(14, min_periods=14).mean().values.T
    d = np.sign(e9 - e21); pd_ = np.concatenate([np.zeros((nd, 1)), d[:, :-1]], axis=1)
    cross = (d != 0) & (pd_ != 0) & (d != pd_)
    w0, w1 = WIN[m]; b0, b1 = w0 // BAR, w1 // BAR
    inb = (c >= bl[:, None]) & (c <= bh[:, None]) & (nbox[:, None] >= 200) & (atr > 0)
    mask = np.zeros_like(cross); mask[:, b0:b1] = True; ok = mask & inb
    ev = ok & cross; ct = ok & ~cross & (d != 0)
    hb = [x // BAR for x in HOR]; res = {}
    def stats(sel):
        out = {}
        di, bi = np.where(sel)
        for H, hb_ in zip(HOR, hb):
            v = np.full(len(di), np.nan); k = bi + hb_ < nb
            v[k] = (d[di[k], bi[k]] * (c[di[k], bi[k] + hb_] - c[di[k], bi[k]])) / atr[di[k], bi[k]]
            dayv = pd.Series(v).groupby(di).mean()   # media per giorno
            out[H] = dayv
        # primo bordo toccato entro 240 min
        fwd = []; 
        for dd_, bb in zip(di, bi):
            j1 = min(bb + hb[-1], nb - 1)
            if j1 <= bb: fwd.append(np.nan); continue
            up = np.where(h[dd_, bb + 1:j1 + 1] >= bh[dd_])[0]; dn = np.where(l[dd_, bb + 1:j1 + 1] <= bl[dd_])[0]
            tu = up[0] if len(up) else 10 ** 9; td = dn[0] if len(dn) else 10 ** 9
            if tu == td: fwd.append(np.nan if tu < 10 ** 9 else 0.0); continue
            first = 1 if tu < td else -1
            fwd.append(0.0 if min(tu, td) >= 10 ** 9 else float(first * d[dd_, bb]))
        fwd = np.array(fwd); out['brk'] = (np.nanmean(fwd == 1), np.nanmean(fwd == -1), np.nanmean(fwd == 0), int(np.isfinite(fwd).sum()))
        out['dayfirst'] = pd.Series(di).groupby(di).size().shape[0]
        return out, di
    sE, diE = stats(ev); sC, diC = stats(ct)
    days = pd.to_datetime(ud.astype('datetime64[ns]'))
    mid = days[len(days) // 2]
    P('### %s M%d  eventi %d (giorni %d), controllo barre %d' % (m, BAR, int(ev.sum()), sE['dayfirst'], int(ct.sum())))
    dEv = pd.Series(days[np.unique(diE)])
    for H in HOR:
        s = sE[H]; t, n = tstat(s.values); cm = sC[H].mean()
        idx = days[s.index.values]; h1 = s[idx < mid]; h2 = s[idx >= mid]
        c1 = sC[H][days[sC[H].index.values] < mid].mean(); c2 = sC[H][days[sC[H].index.values] >= mid].mean()
        P('  +%3dmin: media %+.3f ATR t %+.1f (giorni %d) | controllo %+.3f | meta1 %+.3f t %+.1f (ctrl %+.3f) | meta2 %+.3f t %+.1f (ctrl %+.3f)' % (H, s.mean(), t, n, cm, h1.mean(), tstat(h1.values)[0], c1, h2.mean(), tstat(h2.values)[0], c2))
        res[H] = (s.mean(), t, cm, h1.mean(), tstat(h1.values)[0], c1, h2.mean(), tstat(h2.values)[0], c2)
    a, b, n_, N = sE['brk']; ca, cb, cn, cN = sC['brk']
    P('  primo bordo entro 240min: a favore %.1f%% contro %.1f%% nessuno %.1f%% (n %d) | controllo %.1f%% / %.1f%% / %.1f%%' % (100 * a, 100 * b, 100 * n_, N, 100 * ca, 100 * cb, 100 * cn))
    # cancello (60 min)
    m60 = res[60]
    p = (m60[3] > 0 and m60[4] >= 3 and m60[6] > 0 and m60[7] >= 3 and m60[3] - m60[5] >= 0.05 and m60[6] - m60[8] >= 0.05)
    P('  CANCELLO (60 min, t>=3 in entrambe le meta, > controllo +0,05, rottura a favore +5pt):', 'PASSA' if (p and a - b >= 0.05) else 'NO')
    return res
D = {}
for m in ('oro', 'eur', 'nas', 'spx', 'dow'):
    D[m] = load(m); P('# %s: %d giorni %s..%s' % (m, len(D[m][0]), D[m][0][0], D[m][0][-1]))
for BAR in (5, 15):
    for m in ('oro', 'eur', 'nas', 'spx', 'dow'): analyse(m, BAR)
if OUT: open(OUT, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
