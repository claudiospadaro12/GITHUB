#!/usr/bin/env python3
"""NASDAQ SWING BREAKOUT H1 - famiglia NOSTRA (specifica e codice scritti da noi; NON e il motore di Wim): ordini stop oltre l'ultimo pivot H1 confermato (alto/basso) con forza s,
SL = ksl x ATR(14,H1), TP = R x SL, uscita a tempo 24 h, una posizione alla volta, long e short. Dati NASUSD M1 2010-2026 (ora NY, spread 0), costo proporzionale al prezzo.
Uso: python3 nas_swing_h1.py [moltiplicatore_costi]"""
import glob, sys, itertools, numpy as np, pandas as pd
CM = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
COST = 0.0002 * CM            # costo round-trip proporzionale al prezzo
def rd(f):
    d = pd.read_csv(f); d.columns = [c.lower() for c in d.columns]; d['time'] = pd.to_datetime(d['time'], format='%Y.%m.%d %H:%M'); return d.set_index('time')[['open', 'high', 'low', 'close']]
M = pd.concat([rd(f) for f in sorted(glob.glob('/tmp/idx/NASUSD_M1_*/*.csv'))]); M = M[~M.index.duplicated()].sort_index()
O, H, L, C = (M[k].values for k in ('open', 'high', 'low', 'close')); T = M.index.values; n = len(M)
h1 = M.resample('1h').agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
hi, lo, cl = h1.high.values, h1.low.values, h1.close.values; nb = len(h1)
tr = np.maximum(hi - lo, np.maximum(abs(hi - np.r_[cl[0], cl[:-1]]), abs(lo - np.r_[cl[0], cl[:-1]]))); ATR = pd.Series(tr).rolling(14).mean().values
start = np.searchsorted(T, h1.index.values)                      # primo minuto di ogni barra H1
hour = h1.index.hour.values + h1.index.minute.values / 60.0; dow = h1.index.dayofweek.values
def pivots(s):
    ph = np.full(nb, np.nan); pl = np.full(nb, np.nan)
    for j in range(s, nb - s):
        w = hi[j - s:j + s + 1]
        if hi[j] == w.max(): ph[j + s] = hi[j]               # confermato alla chiusura della barra j+s
        w = lo[j - s:j + s + 1]
        if lo[j] == w.min(): pl[j + s] = lo[j]
    return ph, pl
def lastv(a, i, back=400):
    v = a[max(0, i - back):i + 1]; v = v[~np.isnan(v)]; return v[-1] if len(v) else np.nan
def run(s, ksl, R, sess, PV, E=24, Tx=24, rng=None):
    ph, pl = PV[s]; out = []; i = 60; a_end = 0
    while i < nb - 2:
        if dow[i] >= 5 or np.isnan(ATR[i]): i += 1; continue
        if sess == 1 and not (9.5 <= hour[i + 1] < 15.5 if i + 1 < nb else False): i += 1; continue
        hh = lastv(ph, i); ll = lastv(pl, i); a = start[i + 1]; b = start[min(i + 1 + E, nb - 1)]
        if sess == 1: b = min(b, start[min(i + 1 + int(max(1, 15.5 - hour[i + 1])), nb - 1)])
        if rng is not None:                                     # controllo casuale: minuto e direzione casuali nella stessa finestra
            if b - a < 5: i += 1; continue
            x0 = a + int(rng.integers(0, b - a - 1)); side = int(rng.choice([-1, 1])); px = C[x0]
        else:
            if (np.isnan(hh) and np.isnan(ll)) or a >= b: i += 1; continue
            c0 = C[a - 1]
            hh = hh if (not np.isnan(hh) and hh > c0) else np.nan; ll = ll if (not np.isnan(ll) and ll < c0) else np.nan
            tb = int(np.argmax(H[a:b] >= hh)) if (not np.isnan(hh) and (H[a:b] >= hh).any()) else -1
            ts = int(np.argmax(L[a:b] <= ll)) if (not np.isnan(ll) and (L[a:b] <= ll).any()) else -1
            if tb < 0 and ts < 0: i += 1; continue
            if tb >= 0 and (ts < 0 or tb <= ts): side = 1; x0 = a + tb; px = max(hh, O[x0])
            else: side = -1; x0 = a + ts; px = min(ll, O[x0])
        d = ksl * ATR[i]; sl = px - side * d; tp = px + side * R * d
        xe = min(n - 1, x0 + Tx * 60)
        if sess == 1:
            k = int(np.searchsorted(T, T[x0].astype('datetime64[D]') + np.timedelta64(16, 'h'))); xe = min(xe, max(k - 1, x0))
        seg_h, seg_l = H[x0:xe + 1], L[x0:xe + 1]
        if side == 1: hs = (seg_l <= sl); ht = (seg_h >= tp)
        else: hs = (seg_h >= sl); ht = (seg_l <= tp)
        ks = int(np.argmax(hs)) if hs.any() else 10**9; kt = int(np.argmax(ht)) if ht.any() else 10**9
        if ks == 10**9 and kt == 10**9: ex = C[xe]; xx = xe
        elif ks <= kt: ex = sl; xx = x0 + ks
        else: ex = tp; xx = x0 + kt
        r = (side * (ex - px) - COST * px) / d
        out.append((pd.Timestamp(T[x0]).year, r)); i = int(np.searchsorted(start, xx)) + 1
    return out
def stats(tr, y0, y1):
    r = np.array([x for y, x in tr if y0 <= y <= y1]); 
    if len(r) < 2: return dict(n=len(r), pf=np.nan, yp=0, ny=0)
    g = r[r > 0].sum(); l = -r[r < 0].sum(); ys = {}
    for y, x in tr:
        if y0 <= y <= y1: ys[y] = ys.get(y, 0) + x
    return dict(n=len(r), pf=g / l if l > 0 else np.inf, yp=sum(v > 0 for v in ys.values()), ny=len(ys))
if __name__ == '__main__':
    PV = {s: pivots(s) for s in (8, 16, 27)}; rows = []
    for s, ksl, R, sess in itertools.product((8, 16, 27), (1.0, 1.5, 2.5), (1.0, 2.0), (0, 1)):
        tr = run(s, ksl, R, sess, PV); a = stats(tr, 2010, 2019); b = stats(tr, 2020, 2023); c = stats(tr, 2024, 2026)
        rows.append(dict(s=s, ksl=ksl, R=R, sess=sess, nIS=a['n'], pfIS=a['pf'], ypIS='%d/%d' % (a['yp'], a['ny']), nOOS=b['n'], pfOOS=b['pf'], nHO=c['n'], pfHO=c['pf']))
        print(rows[-1], flush=True)
    df = pd.DataFrame(rows); df.to_csv('/tmp/nas_swing_h1_cm%g.csv' % CM, index=False); print(df.to_string())
