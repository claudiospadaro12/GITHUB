#!/usr/bin/env python3
"""Trade di Ichimoku v3.10 dal TESTER BCM (3 report) in R, con swap al 5,5% annuo e flottante dall'H1 FTMO. Salva /tmp/claude-0/ichi_tester_trades.pkl"""
import sys, re, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/ea_factory'); sys.path.insert(0, '/home/user/GITHUB/backtest_runner/simulatore')
import validator as V, fastsim as F
P = '/tmp/claude-0/ichiven/ICHIMOKUVEN_%s_20261202_213517.htm'
def sl_orders(p):
    t = V.leggi(p); out = {}
    for x in re.findall(r'<tr[^>]*>(.*?)</tr>', t, flags=re.S):
        r = re.findall(r'<td[^>]*>([^<]*)</td>', x)
        if len(r) >= 11 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d', r[0]) and r[3] == 'buy' and r[6].strip() and r[10].startswith('TK'):
            out[pd.Timestamp(r[0].replace('.', '-', 2))] = V.num(r[6])
    return out
parts = []
for k, a, b in (('M1ANNI', '2004-01-01', '2015-01-01'), ('M1LUNGO', '2015-01-01', '2024-07-10'), ('TICK', '2024-07-10', '2027-01-01')):
    t = V.trades(P % k); sl = sl_orders(P % k); t['sl'] = t.apre.map(sl); miss = t.sl.isna().sum()
    t = t[(t.apre >= a) & (t.apre < b)].copy(); print(k, 'trade', len(t), 'senza SL', int(t.sl.isna().sum()), '(totale', miss, ')'); parts.append(t)
T = pd.concat(parts, ignore_index=True); T = T[T.sl.notna() & (T.lato == 'long')].reset_index(drop=True)
dist = T.px_in - T.sl; assert (dist > 0).all()
nights = (T.chiude.dt.normalize() - T.apre.dt.normalize()).dt.days
dif = T.px_out - T.px_in; ok = (dif.abs() * T.vol > 0.5); ratio = (T.lordo / (dif * T.vol)).where(ok); T['cs'] = ratio.groupby(T.apre.dt.year).transform('median').fillna(ratio.median())
T['comm_p'] = -T.comm / (T.vol * T.cs)   # commissione in prezzo (USD per oncia)
T['dist'] = dist; T['R_gross'] = (T.px_out - T.px_in) / dist
d, m = F.carica_mercato('XAUUSD'); idx = d.index; L = d.low.values; C = d.close.values; O = d.open.values
def off(ts): return int(pd.Timestamp(ts.normalize() + pd.Timedelta(hours=12)).tz_localize('Europe/Rome').utcoffset().total_seconds() // 3600)
rows = []
for r in T.itertuples():
    sw = 0.055 * r.px_in * (r.chiude.normalize() - r.apre.normalize()).days / 365.0
    costR = (r.comm_p + sw) / r.dist          # commissioni (comm e negativa) + swap modello 5,5%
    Rn = r.R_gross - costR
    fa = r.apre + pd.Timedelta(hours=off(r.apre)); fc = r.chiude + pd.Timedelta(hours=off(r.chiude))
    e = idx.searchsorted(fa.floor('h')); j = idx.searchsorted(fc.floor('h'))
    if e >= len(idx) or j >= len(idx): continue
    seg = pd.DataFrame({'lo': L[e:j + 1], 'cl': C[e:j + 1]}, index=idx[e:j + 1]); seg['dd'] = seg.index.normalize(); g = seg.groupby('dd')
    lo_floor = min(-1.0 - costR, Rn)
    fmin = np.maximum((g.lo.min().values - O[e]) / r.dist - costR, lo_floor); fend = (g.cl.last().values - O[e]) / r.dist - costR
    rows.append(dict(ts_open=fa, ts_close=fc, days=g.lo.min().index.values, fmin=fmin, fend=fend, Rn=Rn, R_gross=r.R_gross, costR=costR, y=fa.year))
X = pd.DataFrame(rows); X.to_pickle('/tmp/claude-0/ichi_tester_trades.pkl'); print('trade R', len(X), 'R tot %.1f' % X.Rn.sum())
def pf(a): return a[a > 0].sum() / -a[a < 0].sum()
for lab, a, b in (('2004-14', 2004, 2014), ('2015-22', 2015, 2022), ('2023-26', 2023, 2026), ('2024-07..2026', 2024.5, 2026)):
    x = X[(X.y >= int(a)) & (X.y <= b)] if lab != '2024-07..2026' else X[X.ts_open >= '2024-07-10']
    print(lab, len(x), 'PF %.2f' % pf(x.Rn.values), 'R %.1f' % x.Rn.sum())
c = X.sort_values('ts_close').Rn.cumsum().values; print('DD chiuso R %.1f' % (np.maximum.accumulate(c) - c).max())
