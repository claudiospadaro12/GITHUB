#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Incrocio EMA 9/21 dentro il box notturno COME STRATEGIA. Criteri: report/MAXMIN_CROSS_STRATEGIA_CRITERI_2026-12-09.md
Uso: python3 -I maxmin_cross_strategia.py out.txt"""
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

import warnings; warnings.filterwarnings('ignore')
WINM = (480, 720); EXIT_MIN = 1080
COST = {'oro': 0.50, 'eur': 0.00012}
PER = {'oro': ((2004, 2014), (2015, 2022), (2023, 2026)), 'eur': ((2014, 2016), (2017, 2018), (2019, 2020))}
KS, MS = (1, 2), (1, 2)
NDRAW = 300
rng = np.random.default_rng(20261209)
def pf(x):
    x = np.asarray(x, float)
    if len(x) == 0: return np.nan
    g = x[x > 0].sum(); l = -x[x < 0].sum()
    return g / l if l > 0 else (np.inf if g > 0 else np.nan)
def prep(m, BAR):
    ud, (O, Hh, Ll, C) = D[m]; nd = len(ud); nb = NB // BAR
    bh = np.nanmax(np.where(np.isnan(Hh[:, :360]), -np.inf, Hh[:, :360]), axis=1); bl = np.nanmin(np.where(np.isnan(Ll[:, :360]), np.inf, Ll[:, :360]), axis=1)
    nbox = (~np.isnan(Hh[:, :360])).sum(axis=1)
    cf = pd.DataFrame(C).ffill(axis=1).bfill(axis=1).values
    rs = lambda a, f: f(a.reshape(nd, nb, BAR), axis=2)
    c = cf[:, BAR - 1::BAR]; h = rs(np.where(np.isnan(Hh), cf, Hh), np.max); l = rs(np.where(np.isnan(Ll), cf, Ll), np.min)
    e9 = pd.DataFrame(c.T).ewm(span=9, adjust=False).mean().values.T; e21 = pd.DataFrame(c.T).ewm(span=21, adjust=False).mean().values.T
    pc = np.concatenate([c[:, :1], c[:, :-1]], axis=1)
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    atr = pd.DataFrame(tr.T).rolling(14, min_periods=14).mean().values.T
    d = np.sign(e9 - e21); pd_ = np.concatenate([np.zeros((nd, 1)), d[:, :-1]], axis=1)
    cross = (d != 0) & (pd_ != 0) & (d != pd_)
    b0, b1 = WINM[0] // BAR, WINM[1] // BAR
    inb = (c >= bl[:, None]) & (c <= bh[:, None]) & (nbox[:, None] >= 200) & (atr > 0)
    mask = np.zeros_like(cross); mask[:, b0:b1] = True
    elig = mask & inb & (d != 0)
    return dict(ud=ud, O=O, H=Hh, L=Ll, C=cf, d=d, atr=atr, cross=cross & elig, elig=elig)
def sim_bar(P, di, bi, BAR, k, mm):
    """ritorna R lordo (in unita di rischio) e distanza stop; NaN se non simulabile"""
    O, Hh, Ll, Cf = P['O'], P['H'], P['L'], P['C']
    e = (bi + 1) * BAR
    # primo minuto con apertura valida entro 3 minuti
    ent = np.nan; em = -1
    for j in range(e, min(e + 3, EXIT_MIN)):
        if not np.isnan(O[di, j]): ent = O[di, j]; em = j; break
    if em < 0: return np.nan, np.nan
    dr = P['d'][di, bi]; sd = k * P['atr'][di, bi]
    if not (sd > 0): return np.nan, np.nan
    sl = ent - dr * sd; tp = ent + dr * mm * sd
    hh = Hh[di, em:EXIT_MIN]; ll = Ll[di, em:EXIT_MIN]
    hh = np.where(np.isnan(hh), -np.inf, hh); ll = np.where(np.isnan(ll), np.inf, ll)
    if dr > 0: hs = ll <= sl; ht = hh >= tp
    else: hs = hh >= sl; ht = ll <= tp
    i_s = np.argmax(hs) if hs.any() else 10 ** 9; i_t = np.argmax(ht) if ht.any() else 10 ** 9
    if i_s == 10 ** 9 and i_t == 10 ** 9:
        ex = Cf[di, EXIT_MIN - 1]; r = dr * (ex - ent) / sd
    elif i_s <= i_t: r = -1.0
    else: r = float(mm)
    return r, sd
def cell(m, BAR, P, k, mm):
    """R lordo e sd per ogni barra eleggibile (cache per random) e per il primo incrocio"""
    di, bi = np.where(P['elig'])
    R = np.full(len(di), np.nan); S = np.full(len(di), np.nan)
    for n, (a, b) in enumerate(zip(di, bi)):
        R[n], S[n] = sim_bar(P, a, b, BAR, k, mm)
    return di, bi, R, S
def yr(P, di): return pd.to_datetime(P['ud'][di].astype('datetime64[ns]')).year.values
def main():
    for m in ('oro', 'eur'):
        D[m] = load(m); P('# %s: %d giorni %s..%s' % (m, len(D[m][0]), D[m][0][0], D[m][0][-1]))
    allres = {}
    for m in ('oro', 'eur'):
        (i0, i1), (o0, o1), (h0, h1) = PER[m]; cst = COST[m]
        for BAR in (5, 15):
            Pq = prep(m, BAR); dix, bix = np.where(Pq['elig'])
            # primo incrocio per giorno
            cd, cb = np.where(Pq['cross'])
            first = {}
            for a, b in zip(cd, cb):
                if a not in first: first[a] = b
            fd = np.array(sorted(first)); fb = np.array([first[a] for a in fd])
            for k in KS:
                for mm in MS:
                    di, bi, R, S = cell(m, BAR, Pq, k, mm)
                    pos = {(a, b): n for n, (a, b) in enumerate(zip(di, bi))}
                    idx = np.array([pos[(a, b)] for a, b in zip(fd, fb)], dtype=int)
                    rg = R[idx]; sd = S[idx]; ok = ~np.isnan(rg)
                    rg, sd, dd = rg[ok], sd[ok], fd[ok]
                    y = yr(Pq, dd)
                    net = rg - cst / sd; net2 = rg - 2 * cst / sd
                    sel = lambda a, b: (y >= a) & (y <= b)
                    sI, sO, sH = sel(i0, i1), sel(o0, o1), sel(h0, h1)
                    # controllo casuale: stesso giorno dei segnali reali, una barra eleggibile a caso, direzione = stato
                    rank = {}
                    for name, sm in (('IS', sI), ('OOS', sO)):
                        days = dd[sm]; real = pf(net[sm])
                        # barre per giorno
                        byday = {}
                        for n, a in enumerate(di):
                            if not np.isnan(R[n]): byday.setdefault(a, []).append(n)
                        pfs = []
                        for _ in range(NDRAW):
                            ch = [byday[a][rng.integers(len(byday[a]))] for a in days if a in byday]
                            pfs.append(pf(R[ch] - cst / S[ch]))
                        pfs = np.array(pfs); rank[name] = 100.0 * np.mean(pfs < real)
                    ys = pd.Series(net).groupby(y).agg(['sum', 'size']); ys = ys[ys['size'] >= 5]
                    posy = float((ys['sum'] > 0).mean()) if len(ys) else np.nan
                    res = dict(m=m, BAR=BAR, k=k, mm=mm, n=int(sI.sum() + sO.sum()), nI=int(sI.sum()), nO=int(sO.sum()), nH=int(sH.sum()),
                               pfI=pf(net[sI]), pfO=pf(net[sO]), pfH=pf(net[sH]), gI=pf(rg[sI]), gO=pf(rg[sO]), c2I=pf(net2[sI]), c2O=pf(net2[sO]), posy=posy, rI=rank['IS'], rO=rank['OOS'])
                    allres[(m, BAR, k, mm)] = res
                    P('%s M%d k%d m%d | n IS %d OOS %d HO %d | PF netto IS %.2f OOS %.2f HO %.2f | lordo IS %.2f OOS %.2f | costi x2 IS %.2f OOS %.2f | anni+ %.0f%% | rango casuale IS %.0f OOS %.0f' % (
                        m, BAR, k, mm, res['nI'], res['nO'], res['nH'], res['pfI'], res['pfO'], res['pfH'], res['gI'], res['gO'], res['c2I'], res['c2O'], 100 * res['posy'] if res['posy'] == res['posy'] else float('nan'), res['rI'], res['rO']))
    P('\n### CANCELLI')
    cand = 0
    for key, r in allres.items():
        oth = [o for kk, o in allres.items() if kk[0] == key[0] and kk[1] == key[1] and kk != key]
        plat = sum(1 for o in oth if o['pfI'] >= 1.10)
        g = dict(PF_IS=r['pfI'] >= 1.25, PF_OOS=r['pfO'] >= 1.15, n200=r['n'] >= 200, anni=(r['posy'] >= 0.6) if r['posy'] == r['posy'] else False,
                 costi2=min(r['c2I'], r['c2O']) >= 1.10, rango=(r['rI'] >= 95 and r['rO'] >= 95), plateau=plat >= 2)
        ok = all(g.values()); cand += ok
        P('%s M%d k%d m%d: %s %s' % (key[0], key[1], key[2], key[3], 'CANDIDATA' if ok else 'NO', 'cadute: ' + ','.join(n for n, v in g.items() if not v) if not ok else ''))
    P('Celle candidate: %d su %d' % (cand, len(allres)))
    # previsioni
    cells = list(allres.values()); oro = [r for r in cells if r['m'] == 'oro']; eu = [r for r in cells if r['m'] == 'eur']
    P('\n### PREVISIONI')
    P('P1 nessuna cella passa: %s' % ('GIUSTA' if cand == 0 else 'SBAGLIATA'))
    P('P2 PF lordo (IS e OOS) tra 0,95 e 1,15 in tutte le celle: %s' % ('GIUSTA' if all(0.95 <= r[x] <= 1.15 for r in cells for x in ('gI', 'gO')) else 'SBAGLIATA'))
    P('P3 almeno una cella EURUSD con PF IS >= 1,15 e OOS < 1,10: %s' % ('GIUSTA' if any(r['pfI'] >= 1.15 and r['pfO'] < 1.10 for r in eu) else 'SBAGLIATA'))
    P('P4 oro: PF netto OOS < 1,0 in almeno 6 celle su 8: %s (%d/8)' % ('GIUSTA' if sum(r['pfO'] < 1.0 for r in oro) >= 6 else 'SBAGLIATA', sum(r['pfO'] < 1.0 for r in oro)))
    rk = [x for r in cells for x in (r['rI'], r['rO'])]
    P('P5 rango casuale mediano < 90: %s (%.0f)' % ('GIUSTA' if np.median(rk) < 90 else 'SBAGLIATA', np.median(rk)))
    P('P6 costi doppi portano < 1,0 almeno meta celle (IS o OOS): %s (%d/16)' % ('GIUSTA' if sum(min(r['c2I'], r['c2O']) < 1.0 for r in cells) >= 8 else 'SBAGLIATA', sum(min(r['c2I'], r['c2O']) < 1.0 for r in cells)))
    if OUT: open(OUT, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
D = {}
main()
