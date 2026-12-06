#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MAX-MIN della notte su ORO (M1 FTMO) e GBPUSD (H1 BCM). Criteri: report/MAXMIN_NOTTE_ORO_GBPUSD_CRITERI_2026-12-07.md (scritti prima dei numeri).
Uso: python3 -I maxmin_notte.py <oro|gbpusd> [out.txt]   oro: /tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_*.csv ; gbpusd: /tmp/claude-0/fxh1/ABTG_H1_GBPUSD.csv"""
import sys, glob, itertools, math
import numpy as np, pandas as pd
MK = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
lines = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
H1 = np.timedelta64(1, 'h'); DAY = np.timedelta64(1, 'D')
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
    else: u = ts - 1 * H1
    return u + np.where(dst(u, BEU), 2, 1) * H1
def build(frames, kind, step, nb):
    T = []; Oo = []; Hh = []; Ll = []; Cc = []
    for df in frames:
        t = pd.to_datetime(df['time'], format='%Y.%m.%d %H:%M').values.astype('datetime64[ns]')
        if kind == 'ftmo':
            hh = pd.DatetimeIndex(t); bad = (hh.hour == 0) & (hh.minute == 0) & (df['tickvol'].values > 2000)
            df = df[~bad]; t = t[~bad]
        c = to_cet(t, kind); T.append(c); Oo.append(df['open'].values); Hh.append(df['high'].values); Ll.append(df['low'].values); Cc.append(df['close'].values)
    c = np.concatenate(T); o = np.concatenate(Oo); h = np.concatenate(Hh); l = np.concatenate(Ll); cl = np.concatenate(Cc)
    d = c.astype('datetime64[D]'); mn = ((c - d.astype('datetime64[ns]')) // np.timedelta64(1, 'm')).astype(int); idx = mn // step
    k = idx < nb; d, idx, o, h, l, cl = d[k], idx[k], o[k], h[k], l[k], cl[k]
    ud, inv = np.unique(d, return_inverse=True)
    A = [np.full((len(ud), nb), np.nan, dtype=np.float64) for _ in range(4)]
    for arr, v in zip(A, (o, h, l, cl)): arr[inv, idx] = v
    return ud, A
def box(Hh, Ll, bx, step):
    a, z = ((0, 360) if bx == 'B' else (120, 480)); a //= step; z //= step
    hh = Hh[a:z]; ll = Ll[a:z]; ok = ~np.isnan(hh)
    if ok.sum() < 0.6 * (z - a): return None
    return np.nanmax(hh), np.nanmin(ll)
def manage_m1(side, ent, sl0, Tt, O, Hh, Ll, C, m0, mexit, mode):
    sl = ent - side * sl0; pnl = 0.0
    if (side == 1 and Ll[m0] <= sl) or (side == -1 and Hh[m0] >= sl): return -sl0
    n = 3 if mode == 'scala' else 1; frac = 1.0 / n; rem = n; k = 0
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
        lastm = [m for m in range(m0 + 1, mexit + 1) if not np.isnan(C[m])]
        px = C[lastm[-1]] if lastm else ent; pnl += rem * frac * side * (px - ent)
    return pnl
def day_m1(O, Hh, Ll, C, bx, stop, mode, unit, buf, sl_pts, Tt):
    bb = box(Hh, Ll, bx, 1)
    if bb is None: return None
    HI, LO = bb; buy = HI + buf; sell = LO - buf
    pre = [m for m in range(480, 540) if not np.isnan(C[m])]
    if not pre: return None
    pc = C[pre[-1]]; canbuy = pc < buy; cansell = pc > sell
    side = None
    for m in range(540, 660):
        if np.isnan(O[m]): continue
        tu = canbuy and Hh[m] >= buy; td = cansell and Ll[m] <= sell
        if tu and td: return None
        if tu or td:
            side = 1 if tu else -1; ent = max(buy, O[m]) if tu else min(sell, O[m]); m0 = m; break
    if side is None: return None
    sl0 = sl_pts if stop == 'S30' else ((ent - (LO - buf)) if side == 1 else ((HI + buf) - ent))
    if sl0 <= 0: return None
    mexit = min(m0 + 180, 1110)
    pnl = manage_m1(side, ent, sl0, Tt, O, Hh, Ll, C, m0, mexit, mode)
    return pnl / unit, ent
def manage_h1(side, ent, sl0, Tt, O, Hh, Ll, C, h0, hexit, mode, opt):
    sl = ent - side * sl0; pnl = 0.0; n = 3 if mode == 'scala' else 1; frac = 1.0 / n; rem = n; k = 0
    for h in range(h0, hexit + 1):
        if np.isnan(O[h]): continue
        hi, lo = Hh[h], Ll[h]; first = (h == h0)
        hitsl = (side == 1 and lo <= sl) or (side == -1 and hi >= sl)
        if not opt:
            if hitsl: pnl += rem * frac * side * (sl - ent); rem = 0; break
            if first: continue
        newsl = sl
        while k < n and ((side == 1 and hi >= ent + Tt[k]) or (side == -1 and lo <= ent - Tt[k])):
            pnl += frac * Tt[k]; rem -= 1; newsl = ent if k == 0 else ent + side * Tt[0]; k += 1
        if rem == 0: break
        if opt and ((side == 1 and lo <= newsl) or (side == -1 and hi >= newsl)):
            pnl += rem * frac * side * (newsl - ent); rem = 0; break
        sl = newsl
    if rem > 0:
        px = C[hexit] if not np.isnan(C[hexit]) else ent; pnl += rem * frac * side * (px - ent)
    return pnl
def day_h1(O, Hh, Ll, C, bx, stop, mode, pip, buf, sl_pts, Tt, opt):
    bb = box(Hh, Ll, bx, 60)
    if bb is None or np.isnan(C[8]): return None
    HI, LO = bb; buy = HI + buf; sell = LO - buf; pc = C[8]; canbuy = pc < buy; cansell = pc > sell
    side = None
    for h in (9, 10):
        if np.isnan(O[h]): continue
        tu = canbuy and Hh[h] >= buy; td = cansell and Ll[h] <= sell
        if tu and td: return None
        if tu or td: side = 1 if tu else -1; ent = max(buy, O[h]) if tu else min(sell, O[h]); h0 = h; break
    if side is None: return None
    sl0 = sl_pts if stop == 'S30' else ((ent - (LO - buf)) if side == 1 else ((HI + buf) - ent))
    if sl0 <= 0: return None
    pnl = manage_h1(side, ent, sl0, Tt, O, Hh, Ll, C, h0, min(h0 + 2, 17), mode, opt)
    return pnl / pip, ent
def metr(v):
    v = np.array(v, float); n = len(v)
    if n < 2: return (n, 0.0, float('nan'), 0.0, 0.0)
    g = v[v > 0].sum(); l = -v[v < 0].sum(); pf = g / l if l > 0 else float('inf')
    return (n, v.sum(), pf, v.mean() / (v.std(ddof=1) / math.sqrt(n)) if v.std() > 0 else 0.0, (v > 0).mean())
def yrs(rows):
    by = {}
    for d, x in rows: by.setdefault(str(d)[:4], []).append(x)
    ys = [sum(v) for v in by.values() if len(v) >= 10]
    return (sum(1 for y in ys if y > 0) / len(ys)) if ys else 0.0
if MK == 'oro':
    fs = sorted(glob.glob('/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_*.csv')); seen = {}
    for f in fs: seen[f.rsplit('_', 1)[1]] = f
    frames = []
    for y in sorted(seen): frames.append(pd.read_csv(seen[y], sep=';'))
    ud, (O, Hh, Ll, C) = build(frames, 'ftmo', 1, 1140)
    PER = {'IS': ('2004-01-01', '2014-12-31'), 'OOS': ('2015-01-01', '2022-12-31'), 'HO': ('2023-01-01', '2026-12-31')}
    COSTP = 0.0003; UNIT_REF = 12000.0
else:
    df = pd.read_csv('/tmp/claude-0/fxh1/ABTG_H1_GBPUSD.csv', sep=';'); df = df.rename(columns={'date': 'time'}); df = df[df.time >= '2004.12.01']
    ud, (O, Hh, Ll, C) = build([df], 'bcm', 60, 19)
    PER = {'IS': ('2005-01-01', '2015-12-31'), 'OOS': ('2016-01-01', '2022-12-31'), 'HO': ('2023-01-01', '2026-12-31')}
P('MAX-MIN notte', MK, '| giorni', len(ud), ud[0], ud[-1])
def run(bx, stop, mode, opt=False):
    rows = []
    for i, d in enumerate(ud):
        dd = pd.Timestamp(d)
        if dd.weekday() >= 5: continue
        if MK == 'oro':
            px = np.nanmean(C[i, 480:540]) if not np.all(np.isnan(C[i, 480:540])) else np.nan
            if np.isnan(px): continue
            SC = px / UNIT_REF; r = day_m1(O[i], Hh[i], Ll[i], C[i], bx, stop, mode, SC, 10 * SC, 30 * SC, [30 * SC, 87 * SC, 113 * SC])
            if r is None: continue
            cost = COSTP * px / SC; rows.append((d, r[0], cost))
        else:
            pip = 0.0001; r = day_h1(O[i], Hh[i], Ll[i], C[i], bx, stop, mode, pip, 10 * pip, 30 * pip, [30 * pip, 87 * pip, 113 * pip], opt)
            if r is None: continue
            rows.append((d, r[0], 1.2))
    return rows
def sel(rows, per, k=1.0):
    a, z = np.datetime64(PER[per][0]), np.datetime64(PER[per][1])
    return [(d, g - k * c) for d, g, c in rows if a <= d <= z]
VAR = list(itertools.product('BA', ('S30', 'OPP'), ('scala', 'single')))
res = {}
modes = [False] if MK == 'oro' else [False, True]
P('periodi', PER, '| costo', ('0,03% del prezzo' if MK == 'oro' else '1,2 pip'))
passed = []
for bx, stop, mode in VAR:
    out = []
    for opt in modes:
        rows = run(bx, stop, mode, opt)
        IS = sel(rows, 'IS'); OO = sel(rows, 'OOS'); mi = metr([x for _, x in IS]); mo = metr([x for _, x in OO]); mt = metr([x for _, x in IS + OO])
        gross = metr([x for _, x in sel(rows, 'IS', 0.0) + sel(rows, 'OOS', 0.0)]); c2 = metr([x for _, x in sel(rows, 'IS', 2.0) + sel(rows, 'OOS', 2.0)])
        okk = all(m[0] >= 100 and m[1] > 0 and m[2] >= 1.15 for m in (mi, mo)) and mt[3] >= 2.5 and yrs(IS + OO) >= 0.6 and c2[2] >= 1.0
        tag = '' if MK == 'oro' else ('OTT' if opt else 'PESS')
        P('box%s stop=%-3s %-6s %-4s | IS n%4d %+8.1f PF%.2f | OOS n%4d %+8.1f PF%.2f | tot t%+.2f vinc%.0f%% lordoPF%.2f costo2 PF%.2f anni+%.0f%% %s' % (bx, stop, mode, tag, mi[0], mi[1], mi[2], mo[0], mo[1], mo[2], mt[3], 100 * mt[4], gross[2], c2[2], 100 * yrs(IS + OO), 'PASSA' if okk else ''))
        out.append((opt, okk, rows))
        if okk and not opt: passed.append((bx, stop, mode, rows))
    res[(bx, stop, mode)] = out
if MK != 'oro':
    P('--- GBPUSD: set che passano solo con la serie OTTIMISTICA (servirebbe M1):', [k for k, v in res.items() if (not v[0][1]) and v[1][1]] or 'nessuno')
P('passano (serie realistica/pessimistica):', len(passed), [p[:3] for p in passed])
for bx, stop, mode, rows in passed:
    h = metr([x for _, x in sel(rows, 'HO')]); P('HOLD-OUT', bx, stop, mode, 'n%d net %+.1f PF %.2f' % (h[0], h[1], h[2]))
# confronto box B contro A (P2) e win rate (P3)
pfs = {k: metr([x for _, x in sel(v[0][2], 'IS')])[2] for k, v in res.items()}
b_gt_a = sum(1 for s in ('S30', 'OPP') for m in ('scala', 'single') if pfs[('B', s, m)] > pfs[('A', s, m)]); P('P2: box B ha PF IS piu alto di A in', b_gt_a, 'coppie su 4')
wr = max(metr([x for _, x in sel(v[0][2], 'IS') + sel(v[0][2], 'OOS')])[4] for v in res.values()); P('P3: win rate massimo fra i set %.0f%%' % (100 * wr))
if OUT: open(OUT, 'w', encoding='utf-8').write('\n'.join(lines))
