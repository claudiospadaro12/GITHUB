#!/usr/bin/env python3
"""Factory campagna 2 / Lotto 3: famiglie intraday H1 pooled su 13 mercati. Criteri: report/FACTORY_LOTTO3_CRITERI_2026-12-10.md"""
import sys, os, json, itertools, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fastsim as F
from multiprocessing import Pool
MK = ['FX_EURUSD', 'FX_GBPUSD', 'FX_AUDUSD', 'FX_NZDUSD', 'FX_USDCAD', 'FX_USDCHF', 'FX_EURGBP', 'FX_USDJPY', 'FX_EURJPY', 'FX_GBPJPY', 'XAUUSD', 'NASUSD', 'SPXUSD']
def spec(name, entry, stop, tbars, filters=None):
    return dict(name=name, main=dict(tf='H1', atr_period=14), entry=entry, exit=dict(stop_atr=stop, time_bars=tbars, trail_atr=0.0, tp_r=0.0), sides=dict(long=True, short=True),
                shield=dict(friday_close_hr=20), filters=filters or [], wait_after_exit=True, reentry=0, tunable=[])
def celle():
    C = {}
    for N, z in itertools.product((24, 72), (2.0, 3.0)): C['A_z_N%d_z%.1f' % (N, z)] = spec('A', dict(type='zscore', n=N, z=z), 2.0, 12)
    for k, md in itertools.product((1.5, 2.5), (1, -1)): C['B_thrust_k%.1f_%s' % (k, 'cont' if md > 0 else 'inv')] = spec('B', dict(type='thrust', k=k, mode=md), 1.5, 6)
    for (p1, p2), tb in itertools.product(((30, 70), (25, 75)), (12, 24)):
        C['E_rsi_%d_%d_t%d' % (p1, p2, tb)] = spec('E', dict(type='rsi', n=14, p1=p1, p2=p2), 2.0, tb, [dict(type='trend_ema', tf='D1', period=200)])
    return C
def run_one(a):
    nome, sp, mk, rand_p, seed = a
    d, m = F.carica_mercato(mk)
    if rand_p is None: df = F.simula(sp, d, m)
    else:
        per = m['periodi']; rng = np.random.default_rng(seed); out = []
        df = F.simula(sp, d, m, rand=(rng, rand_p))
    if len(df): df['m'] = mk; df['R2'] = df.Rlordo - 2 * df.costo_R
    return nome, mk, df
def pf(a):
    a = np.asarray(a, float); w = a[a > 0].sum(); l = -a[a < 0].sum(); return w / l if l > 0 else np.nan
def per_lab(mk, y):
    p = F.MERCATI[mk]['periodi']; return 'IS' if y <= p[0][1] else ('OOS' if y <= p[1][1] else 'HO')
def valuta(df):
    if not len(df): return None
    df = df.copy(); df['y'] = df.t_in.dt.year; df['P'] = [per_lab(m, y) for m, y in zip(df.m, df.y)]
    r = {}
    for P in ('IS', 'OOS', 'HO'): q = df[df.P == P]; r['n_' + P] = len(q); r['pf_' + P] = pf(q.R); r['pfg_' + P] = pf(q.Rlordo)
    q = df[df.P != 'HO']; r['n_io'] = len(q); r['pf_x2'] = pf(q.R2); ya = q.groupby('y').R.sum(); r['anni_pos'] = float((ya > 0).mean())
    br = 0
    for mk, g in df.groupby('m'):
        a = g[g.P == 'IS']; b = g[g.P == 'OOS']
        if len(a) >= 30 and len(b) >= 30 and pf(a.R) > 1 and pf(b.R) > 1: br += 1
    r['ampiezza'] = br; return r
def hourly(mk):
    d, m = F.carica_mercato(mk); r = d[d.high > d.low]; O, H, L, C = [r[k].values for k in ('open', 'high', 'low', 'close')]; T = r.index
    pc = np.r_[C[0], C[:-1]]; tr = np.maximum(H - L, np.maximum(abs(H - pc), abs(L - pc))); A = pd.Series(tr).rolling(14).mean().shift(1).values
    n = len(C); ok = np.zeros(n, bool); ok[:-1] = (T[1:] - T[:-1]) == pd.Timedelta(hours=1)   # barra successiva contigua
    ok &= ~np.isnan(A) & (A > 0); wd = T.dayofweek.values; hr = T.hour.values; ok &= ~((wd == 4) & (hr >= 19))   # niente tenuta oltre il venerdi
    g = np.zeros(n); g[:-1] = (C[1:] - O[:-1]); dist = 1.5 * A; cost = (m['cost_abs'] + m['cost_pct'] * O) / dist
    gR = g / dist; Rl = gR - cost; Rs = -gR - cost
    return dict(T=T, hr=hr, ok=ok, Rl=Rl, Rs=Rs, y=T.year.values, per=m['periodi'], Rlg=gR)
def L3C():
    rng = np.random.default_rng(20261210); H = {mk: hourly(mk) for mk in MK}; res = {'IS': [], 'OOS': [], 'HO': []}; scelte = {}; breadth = 0; arrs = {}
    for mk, h in H.items():
        p = h['per']; isb = h['ok'] & (h['y'] <= p[0][1]); best = None
        for hr in range(24):
            for s, Rv in ((1, h['Rl']), (-1, h['Rs'])):
                x = Rv[isb & (h['hr'] == hr)]
                if len(x) < 100: continue
                mu = x.mean()
                if best is None or mu > best[0]: best = (mu, hr, s)
        _, hr, s = best; scelte[mk] = (hr, s); Rv = h['Rl'] if s > 0 else h['Rs']
        for P, lo, hi in (('IS', 0, p[0][1]), ('OOS', p[0][1] + 1, p[1][1]), ('HO', p[1][1] + 1, 3000)):
            res[P].append(Rv[h['ok'] & (h['hr'] == hr) & (h['y'] >= lo) & (h['y'] <= hi)])
        o = res['OOS'][-1]
        if len(o) >= 30 and pf(o) > 1 and pf(res['IS'][-1]) > 1: breadth += 1
        arrs[mk] = h
    out = {P: (len(np.concatenate(v)), pf(np.concatenate(v))) for P, v in res.items()}
    pfg = {P: pf(np.concatenate([ (h['Rlg'] if scelte[mk][1] > 0 else -h['Rlg'])[h['ok'] & (h['hr'] == scelte[mk][0]) & (h['y'] >= lo) & (h['y'] <= hi)] for mk, h in arrs.items() for (P2, lo, hi) in [(P, {'IS': 0, 'OOS': h['per'][0][1] + 1, 'HO': h['per'][1][1] + 1}[P], {'IS': h['per'][0][1], 'OOS': h['per'][1][1], 'HO': 3000}[P])]])) for P in ('IS', 'OOS', 'HO')}
    # null: coppie (ora, lato) casuali per mercato, PF OOS pooled
    nulls = []
    for _ in range(2000):
        tot = []
        for mk, h in arrs.items():
            hr = rng.integers(24); s = rng.choice((1, -1)); Rv = h['Rl'] if s > 0 else h['Rs']; p = h['per']
            tot.append(Rv[h['ok'] & (h['hr'] == hr) & (h['y'] >= p[0][1] + 1) & (h['y'] <= p[1][1])])
        nulls.append(pf(np.concatenate(tot)))
    nulls = np.array(nulls); rango = 100 * (nulls < out['OOS'][1]).mean()
    return dict(scelte=scelte, out=out, pfg=pfg, ampiezza=breadth, rango=rango, null_med=float(np.nanmedian(nulls)), null_p95=float(np.nanpercentile(nulls, 95)))
if __name__ == '__main__':
    t0 = time.time(); C = celle(); jobs = [(n, sp, mk, None, 0) for n, sp in C.items() for mk in MK]
    with Pool(max(1, os.cpu_count() - 1)) as pool: R = pool.map(run_one, jobs, chunksize=1)
    DF = {n: [] for n in C}
    for n, mk, df in R:
        if len(df): DF[n].append(df)
    tab = []
    for n in C:
        df = pd.concat(DF[n], ignore_index=True); r = valuta(df); r['cell'] = n; tab.append(r); print(n, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
    T = pd.DataFrame(tab); T.to_csv('/home/user/GITHUB/report/FACTORY_LOTTO3_DATI_2026-12-10.csv', index=False)
    pd.to_pickle(DF, '/tmp/claude-0/lotto3_DF.pkl')
    c = L3C(); print('L3C', c, flush=True); json.dump(c, open('/home/user/GITHUB/report/FACTORY_LOTTO3_L3C_2026-12-10.json', 'w'), default=str, indent=1)
    print('tempo', round(time.time() - t0))
