"""Pilota 2: replica Python PULITA di EAF_IBS_D1 (IBS<0,2 con chiusura > EMA200, ingresso all'apertura del giorno dopo, uscita all'apertura ancora dopo,
SL 2 ATR, costo 0,02% + notte 0,02%) su NASUSD M1 2010-2026 (giorno = 18:00 New York). Controllo ingressi casuali (500) sugli stessi giorni sopra EMA200."""
import glob, numpy as np, pandas as pd
fs = sorted(glob.glob('/tmp/idx/NASUSD_M1_*/*.csv')); parts = []
for f in fs:
    d = pd.read_csv(f, usecols=['Time', 'Open', 'High', 'Low', 'Close']); d['t'] = pd.to_datetime(d.Time, format='%Y.%m.%d %H:%M') + pd.Timedelta(hours=6)
    d['day'] = d.t.dt.normalize(); parts.append(d.groupby('day').agg(O=('Open', 'first'), H=('High', 'max'), L=('Low', 'min'), C=('Close', 'last')))
D = pd.concat(parts); D = D[~D.index.duplicated()].sort_index(); D = D[D.index.dayofweek < 5]; D = D[D.H > D.L]
D['ibs'] = (D.C - D.L) / (D.H - D.L); D['ema'] = D.C.ewm(span=200, adjust=False).mean()
pc = D.C.shift(1); tr = pd.concat([D.H - D.L, (D.H - pc).abs(), (D.L - pc).abs()], axis=1).max(axis=1); D['atr'] = tr.rolling(14).mean()
O, H, L, C, ATR, IBS, EMA = [D[k].values for k in ('O', 'H', 'L', 'C', 'atr', 'ibs', 'ema')]; idx = D.index; n = len(D); COST = 0.0002; NIGHT = 0.0002
def trade(i):
    e = O[i + 1]; sl = e - 2 * ATR[i]
    if L[i + 1] <= sl: x = min(sl, O[i + 1]) if O[i + 1] < sl else sl
    else: x = O[i + 2]
    return (x / e - 1) - COST - NIGHT
def run(sig):
    out = []; i = 200
    while i < n - 3:
        if sig[i]: out.append((idx[i + 1], trade(i))); i += 2
        else: i += 1
    return pd.DataFrame(out, columns=['t', 'r'])
def pf(a): w = a[a > 0].sum(); l = -a[a < 0].sum(); return w / l if l > 0 else np.nan
sig = (IBS < 0.2) & (C > EMA); r = run(sig); print('operazioni totali', len(r), 'anni', idx[0].year, '-', idx[-1].year)
per = {'IS 2010-17': (2010, 2017), 'OOS 2018-22': (2018, 2022), 'HO 2023-26': (2023, 2026)}
for k, (a, b) in per.items():
    s = r[(r.t.dt.year >= a) & (r.t.dt.year <= b)]; ya = s.groupby(s.t.dt.year).r.sum()
    print(k, 'n', len(s), 'PF %.2f' % pf(s.r.values), 'media %.3f%%' % (100 * s.r.mean()), 'anni positivi %.0f%%' % (100 * (ya > 0).mean()))
rng = np.random.default_rng(1); base = np.where(C > EMA)[0]; base = base[base >= 200]
for k, (a, b) in per.items():
    mask = (idx[base].year >= a) & (idx[base].year <= b); pool = base[mask]; real = r[(r.t.dt.year >= a) & (r.t.dt.year <= b)]
    k_n = len(real); pfs = []
    for _ in range(500):
        sel = np.zeros(n, bool); sel[rng.choice(pool, size=min(len(pool), int(k_n * 1.0)), replace=False)] = True
        rr = run(sel); rr = rr[(rr.t.dt.year >= a) & (rr.t.dt.year <= b)]; pfs.append(pf(rr.r.values))
    pfs = np.array(pfs); print(k, 'controllo casuale: PF mediano %.2f, p95 %.2f, rango reale %.0f' % (np.nanmedian(pfs), np.nanpercentile(pfs, 95), 100 * (pfs < pf(real.r.values)).mean()))
