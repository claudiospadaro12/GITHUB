#!/usr/bin/env python3
"""Lotto 3 / L3C2: ora del giorno con tenuta H barre e stop 3 ATR, walk-forward per mercato. Criteri: FACTORY_LOTTO3_CRITERI (AGGIUNTA)"""
import sys, os, json, warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fastsim as F
from lotto3 import MK, pf
def trades(mk, Hb, stopk=3.0, cmul=1.0):
    d, m = F.carica_mercato(mk); r = d[d.high > d.low]; O, Hh, L, C = [r[k].values for k in ('open', 'high', 'low', 'close')]; T = r.index; n = len(C)
    pc = np.r_[C[0], C[:-1]]; tr = np.maximum(Hh - L, np.maximum(abs(Hh - pc), abs(L - pc))); A = pd.Series(tr).rolling(14).mean().shift(1).values
    hr = T.hour.values; wd = T.day_of_week.values; yy = T.year.values
    cont = np.ones(n, bool)
    for j in range(Hb): 
        sh = np.full(n, False); sh[:n - j - 1] = (T[j + 1:] - T[:n - j - 1]) == pd.Timedelta(hours=j + 1); cont &= sh   # tutte le barre fino all'uscita contigue (gap = no trade)
    fri = np.zeros(n, bool)
    for j in range(Hb): fri |= ((np.roll(wd, -j) == 4) & (np.roll(hr, -j) >= 20)) | (np.roll(wd, -j) >= 5)   # nessuna barra della tenuta dal venerdi 20:00
    ok = cont & ~fri & ~np.isnan(A) & (A > 0); ok[n - Hb:] = False
    dist = stopk * A; idx = np.arange(n)
    wmin = np.full(n, np.inf); wmax = np.full(n, -np.inf)
    for j in range(Hb):
        lj = np.full(n, np.inf); hj = np.full(n, -np.inf); lj[:n - j] = L[j:]; hj[:n - j] = Hh[j:]; wmin = np.minimum(wmin, lj); wmax = np.maximum(wmax, hj)
    ex = np.full(n, np.nan); ex[:n - Hb + 1] = C[Hb - 1:]; cost = (m['cost_abs'] + m['cost_pct'] * O) * cmul
    out = {}
    for s in (1, -1):
        stopped = (wmin <= O - dist) if s > 0 else (wmax >= O + dist)
        px = np.where(stopped, O - s * dist, ex); Rg = s * (px - O) / dist; out[s] = (Rg, Rg - cost / dist)
    return dict(ok=ok, hr=hr, y=yy, per=m['periodi'], Rg=out, mk=mk, A=A, dist=dist, O=O, cost=cost, T=T)
def one(Hb, rng):
    D = {mk: trades(mk, Hb) for mk in MK}; D2 = {mk: trades(mk, Hb, cmul=2.0) for mk in MK}
    sel = {}; arrs = {'IS': [], 'OOS': [], 'HO': []}; gro = {'IS': [], 'OOS': [], 'HO': []}; x2 = []; br = 0; ypos = []
    for mk, t in D.items():
        p = t['per']; isb = t['ok'] & (t['y'] <= p[0][1]); best = None
        for hr in range(24):
            for s in (1, -1):
                x = t['Rg'][s][1][isb & (t['hr'] == hr)]
                if len(x) < 100: continue
                if best is None or x.mean() > best[0]: best = (x.mean(), hr, s)
        _, hr, s = best; sel[mk] = (hr, s); sh = t['ok'] & (t['hr'] == hr)
        for P, lo, hi in (('IS', 0, p[0][1]), ('OOS', p[0][1] + 1, p[1][1]), ('HO', p[1][1] + 1, 3000)):
            mm = sh & (t['y'] >= lo) & (t['y'] <= hi); arrs[P].append(t['Rg'][s][1][mm]); gro[P].append(t['Rg'][s][0][mm])
            if P == 'OOS': x2.append(D2[mk]['Rg'][s][1][mm])
            if P != 'HO': ypos.append(pd.DataFrame(dict(y=t['y'][mm], r=t['Rg'][s][1][mm])))
        if len(arrs['OOS'][-1]) >= 30 and pf(arrs['OOS'][-1]) > 1 and pf(arrs['IS'][-1]) > 1: br += 1
    cat = lambda v: np.concatenate(v)
    yp = pd.concat(ypos); ya = yp.groupby('y').r.sum(); res = {P: (len(cat(arrs[P])), pf(cat(arrs[P])), pf(cat(gro[P]))) for P in arrs}
    nulls = []
    for _ in range(2000):
        tot = []
        for mk, t in D.items():
            hr = rng.integers(24); s = int(rng.choice((1, -1))); p = t['per']; mm = t['ok'] & (t['hr'] == hr) & (t['y'] >= p[0][1] + 1) & (t['y'] <= p[1][1]); tot.append(t['Rg'][s][1][mm])
        nulls.append(pf(cat(tot)))
    nulls = np.array(nulls)
    return dict(H=Hb, res=res, pf_x2_oos=pf(cat(x2)), ampiezza=br, anni_pos=float((ya > 0).mean()), rango=float(100 * (nulls < res['OOS'][1]).mean()), null_med=float(np.nanmedian(nulls)), null_p95=float(np.nanpercentile(nulls, 95)), sel=sel)
if __name__ == '__main__':
    rng = np.random.default_rng(20261210); out = []
    for Hb in (2, 4, 6, 8):
        r = one(Hb, rng); out.append(r); print(r['H'], {k: (v if k != 'sel' else '') for k, v in r.items()}, flush=True)
    json.dump(out, open('/home/user/GITHUB/report/FACTORY_LOTTO3_L3C2_2026-12-10.json', 'w'), default=str, indent=1)
