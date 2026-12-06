#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MAX-MIN notte su Nasdaq/S&P/Dow con filtri oggettivi. Criteri: report/MAXMIN_NOTTE_CORRELAZIONI_CRITERI_2026-12-07.md
Uso: python3 -I maxmin_notte_corr.py out.txt"""
import sys, glob, math, itertools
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
    else:  # ny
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
    return {str(x): i for i, x in enumerate(ud)}, ud, A
def load(m):
    if m == 'dow':
        fs = sorted(glob.glob('/tmp/claude-0/us30/ABTG_M1_US30.cash_*.csv')); fs = [f for f in fs if '_2019' not in f]
        df = pd.concat([pd.read_csv(f, sep=';') for f in fs]); kind = 'ftmo'
    else:
        tag = 'NASUSD' if m == 'nas' else 'SPXUSD'
        fs = sorted(glob.glob('/tmp/idx/%s_M1_*/%s_M1_*.csv' % (tag, tag)))
        df = pd.concat([pd.read_csv(f) for f in fs]); df.columns = [c.lower() for c in df.columns]
        df['time'] = df['time']; kind = 'ny'
    return build(df, kind)
MK = ('nas', 'spx', 'dow'); D = {m: load(m) for m in MK}
BUF, SLF, TF, COST = 0.0006, 0.0025, (0.0025, 0.0073, 0.0094), 0.0002
# trend / livelli giorno prima per mercato
EX = {}
for m in MK:
    key, ud, (O, Hh, Ll, C) = D[m]
    dc = np.array([C[i][~np.isnan(C[i])][-1] if (~np.isnan(C[i])).any() else np.nan for i in range(len(ud))])
    ema = pd.Series(dc).ffill().ewm(span=200, adjust=False).mean().values
    ph = np.array([np.nanmax(Hh[i]) if (~np.isnan(Hh[i])).any() else np.nan for i in range(len(ud))])
    pl = np.array([np.nanmin(Ll[i]) if (~np.isnan(Ll[i])).any() else np.nan for i in range(len(ud))])
    EX[m] = (dc, ema, ph, pl)
def box(Hh, Ll):
    hh = Hh[0:360]; ll = Ll[0:360]; ok = ~np.isnan(hh)
    if ok.sum() < 200: return None
    return np.nanmax(hh), np.nanmin(ll)
def manage(side, ent, sl0, Tt, O, Hh, Ll, C, m0, mexit):
    sl = ent - side * sl0; pnl = 0.0
    if (side == 1 and Ll[m0] <= sl) or (side == -1 and Hh[m0] >= sl): return -sl0
    n = 3; frac = 1.0 / n; rem = n; k = 0
    for m in range(m0 + 1, mexit + 1):
        if np.isnan(O[m]): continue
        h, l = Hh[m], Ll[m]
        if (side == 1 and l <= sl) or (side == -1 and h >= sl): pnl += rem * frac * side * (sl - ent); rem = 0; break
        newsl = sl
        while k < n and ((side == 1 and h >= ent + Tt[k]) or (side == -1 and l <= ent - Tt[k])):
            pnl += frac * Tt[k]; rem -= 1; newsl = ent if k == 0 else ent + side * Tt[0]; k += 1
        sl = newsl
        if rem == 0: break
    if rem > 0:
        lm = [m for m in range(m0 + 1, mexit + 1) if not np.isnan(C[m])]
        px = C[lm[-1]] if lm else ent; pnl += rem * frac * side * (px - ent)
    return pnl
def partners(m, ud_day, W0, Wend, d, mbar, buy_side):
    """True/False/None: tutti i partner disponibili hanno rotto nella direzione d entro la barra mbar."""
    res = []
    for p in MK:
        if p == m: continue
        key, ud, (O, Hh, Ll, C) = D[p]; i = key.get(ud_day)
        if i is None: continue
        b = box(Hh[i], Ll[i])
        if b is None: continue
        HI, LO = b; bf = BUF * (HI + LO) / 2
        if d == 1: res.append(bool(np.nanmax(Hh[i][W0:mbar + 1]) >= HI + bf) if not np.all(np.isnan(Hh[i][W0:mbar + 1])) else False)
        else: res.append(bool(np.nanmin(Ll[i][W0:mbar + 1]) <= LO - bf) if not np.all(np.isnan(Ll[i][W0:mbar + 1])) else False)
    return None if not res else all(res)
def run(m, win, flt):
    key, ud, (O, Hh, Ll, C) = D[m]; dc, ema, ph, pl = EX[m]
    W0, W1 = (930, 1020) if win == 'US' else (540, 660)
    rows = []
    for i in range(1, len(ud)):
        if np.isnan(O[i][0:1]).all() and np.isnan(Hh[i][0:360]).all(): continue
        if pd.Timestamp(ud[i]).weekday() >= 5: continue
        b = box(Hh[i], Ll[i])
        if b is None: continue
        HI, LO = b; bf = BUF * (HI + LO) / 2; buy, sell = HI + bf, LO - bf
        pre = [x for x in range(W0 - 60, W0) if not np.isnan(C[i][x])]
        if not pre: continue
        pc = C[i][pre[-1]]; canbuy = pc < buy; cansell = pc > sell
        fade = flt == 'R'; side = None
        for mm in range(W0, W1):
            if np.isnan(O[i][mm]): continue
            tu = canbuy and Hh[i][mm] >= buy; td = cansell and Ll[i][mm] <= sell
            if tu and td: break
            if tu or td:
                d = 1 if tu else -1; side = d; ent = max(buy, O[i][mm]) if tu else min(sell, O[i][mm]); m0 = mm; break
        if side is None: continue
        day = str(ud[i]); conf = partners(m, day, W0, W1, d, m0, d)
        if fade:
            if conf is None or conf: continue
            side = -d; ent = buy if d == 1 else sell
        else:
            if 'C' in flt and not conf: continue
            if 'T' in flt and not (np.isfinite(ema[i - 1]) and ((side == 1 and dc[i - 1] > ema[i - 1]) or (side == -1 and dc[i - 1] < ema[i - 1]))): continue
            if 'L' in flt:
                if side == 1 and np.isfinite(ph[i - 1]) and ent < ph[i - 1] <= ent * (1 + SLF): continue
                if side == -1 and np.isfinite(pl[i - 1]) and ent * (1 - SLF) <= pl[i - 1] < ent: continue
        sl0 = SLF * ent; Tt = [t * ent for t in TF]; mexit = min(m0 + 180, NB - 1)
        pnl = manage(side, ent, sl0, Tt, O[i], Hh[i], Ll[i], C[i], m0, mexit) / ent
        rows.append((str(ud[i]), pnl))
    return rows
PER = {'big': {'IS': ('2010', '2017'), 'OOS': ('2018', '2022'), 'HO': ('2023', '2026')}, 'dow': {'IS': ('2020', '2021'), 'OOS': ('2022', '2023'), 'HO': ('2024', '2026')}}
def sub(rows, a, b): return [x for d, x in rows if a <= d[:4] <= b]
def pfm(v, c):
    v = np.array(v, float) - c; n = len(v)
    if n < 2: return n, float('nan'), 0.0
    g = v[v > 0].sum(); l = -v[v < 0].sum(); pf = g / l if l > 0 else float('inf')
    t = v.mean() / (v.std(ddof=1) / math.sqrt(n)) if v.std() > 0 else 0.0
    return n, pf, t
def ypos(rows, c):
    by = {}
    for d, x in rows: by.setdefault(d[:4], []).append(x - c)
    ys = [sum(v) for v in by.values() if len(v) >= 10]
    return (sum(1 for y in ys if y > 0) / len(ys)) if ys else 0.0
P('cella | n IS/OOS/HO | PF netto IS/OOS/HO | PF lordo IS/OOS | t IS/OOS | anni+ | costi x2 IS/OOS | esito')
passed = []; res = {}
for m in MK:
    pr = PER['dow' if m == 'dow' else 'big']
    for win in ('US', 'EU'):
        for flt in ('N', 'C', 'L', 'T', 'CT', 'CLT', 'R'):
            rows = run(m, win, flt); res[(m, win, flt)] = rows
            a = {k: pfm(sub(rows, *pr[k]), COST) for k in pr}; g = {k: pfm(sub(rows, *pr[k]), 0) for k in pr}; x2 = {k: pfm(sub(rows, *pr[k]), 2 * COST) for k in ('IS', 'OOS')}
            yp = ypos(rows, COST)
            ok_n = a['IS'][0] >= 100 and a['OOS'][0] >= 100
            ok = ok_n and a['IS'][1] >= 1.15 and a['OOS'][1] >= 1.15 and a['IS'][2] >= 2.5 and yp >= 0.6 and x2['IS'][1] >= 1.0 and x2['OOS'][1] >= 1.0
            es = 'PASSA' if ok else ('n<100' if not ok_n else 'no')
            if ok: passed.append((m, win, flt))
            P('%s %s %-3s | %d/%d/%d | %.2f/%.2f/%.2f | %.2f/%.2f | %.1f/%.1f | %.0f%% | %.2f/%.2f | %s' % (m, win, flt, a['IS'][0], a['OOS'][0], a['HO'][0], a['IS'][1], a['OOS'][1], a['HO'][1], g['IS'][1], g['OOS'][1], a['IS'][2], a['OOS'][2], 100 * yp, x2['IS'][1], x2['OOS'][1], es))
P('PASSANO:', passed)
if OUT: open(OUT, 'w').write('\n'.join(lines) + '\n')
