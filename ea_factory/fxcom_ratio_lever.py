#!/usr/bin/env python3
"""Triage 'si puo migliorare?' sulla famiglia C: leva 'solo SHORT del rapporto' (SHORT A / LONG B quando il log-rapporto e' alto), scelta dallo STEP 2 su IS 60% e valutata su OOS 40%;
qui rivalutata con i cancelli factory.json sulle finestre IS 2004-14 / OOS 2015-22 (HO solo riportato). Rango richiesto con il contatore: 5 coppie + 11 leve del kill-switch gia' provate."""
import numpy as np, pandas as pd
from fxcom_common import *
import fxcom_ratio as R
rng = np.random.default_rng(20261209); S = {n: R.carica(n) for n in set(sum(R.PAIRS, ()))}; c, prev, rr = rank_req('ratio_pair'); rr = min(99.0, CFG['rango_casuale_pattern_min'] + math.log2(1 + prev + 11))
def tutti(mult=1.0, **kw):
    out = []
    for a, b in R.PAIRS:
        t = R.trades(S[a], S[b], a, b, mult=mult, **kw); t = t[t.side == -1]; t['a'] = a; t['b'] = b; out.append(t)
    return pd.concat(out).sort_values('t_in')
T = tutti(); mi = [met(T, a, b) for a, b in PER]; ap = float((pool(T).groupby(pool(T).t_in.dt.year).ret.sum() > 0).mean()); pf2 = pf(pool(tutti(2.0)).ret.values)
vic = [pf(pool(tutti(N=n)).ret.values) for n in (40, 50, 70, 80)] + [pf(pool(tutti(zt=z)).ret.values) for z in (1.6, 1.8, 2.2, 2.4)]; plat = float(np.mean([v > 1 for v in vic]))
ranks = []
for (y0, y1), real in zip(PER[:2], mi[:2]):
    pfs = []
    for _ in range(400):
        rl = []
        for a, b in R.PAIRS:
            sub = T[(T.a == a) & (T.t_in.dt.year >= y0) & (T.t_in.dt.year <= y1)]
            if len(sub) == 0: continue
            df = pd.concat([S[a], S[b]], axis=1, join='inner').dropna(); CA, CB, TT = df.iloc[:, 0].values, df.iloc[:, 1].values, df.index; yrs = TT.year.values
            ok = np.where((yrs >= y0) & (yrs <= y1))[0]; ok = ok[ok < len(TT) - 25]; e = rng.choice(ok, len(sub)); d = rng.choice(sub.dur.values, len(sub)); s = rng.choice([-1, 1], len(sub)); x = np.minimum(e + d, len(TT) - 1)   # lato casuale: l'ipotesi nulla e' che il LATO non conti
            g = s * ((CA[x] / CA[e] - 1) - (CB[x] / CB[e] - 1)); days = (TT[x] - TT[e]).days.values; rl.append(g - COST[a] - COST[b] - days / 360.0 * (SW_L + SW_S))
        pfs.append(pf(np.concatenate(rl)))
    ranks.append(float((np.array(pfs) < real['pf']).mean() * 100))
G = [('PF IS >= 1.25', mi[0]['pf'] >= 1.25, round(mi[0]['pf'], 2)), ('PF OOS >= 1.15', mi[1]['pf'] >= 1.15, round(mi[1]['pf'], 2)), ('n IS+OOS >= 200', len(pool(T)) >= 200, len(pool(T))), ('anni positivi >= 60%', ap >= 0.6, round(ap, 2)), ('costi x2 >= 1.10', pf2 >= 1.10, round(pf2, 2)), ('plateau >= 80% (8 vicini)', plat >= 0.8, round(plat, 2)), ('rango casuale >= %.1f (famiglia con 16 prove)' % rr, min(ranks) >= rr, [round(x) for x in ranks])]
print('solo short rapporti: IS %s OOS %s HO %s' % tuple((m['n'], round(m['pf'], 2)) for m in mi)); [print(('OK ' if g[1] else 'NO '), g[0], g[2]) for g in G]; print('ESITO', 'PROMUOVI' if all(g[1] for g in G) else 'SCARTA')
print('per coppia IS/OOS:', {f'{a}/{b}': (round(met(T[T.a == a], *PER[0])['pf'], 2), round(met(T[T.a == a], *PER[1])['pf'], 2), met(T[T.a == a], *PER[1])['n']) for a, b in R.PAIRS})
c, prev, _ = rank_req('ratio_pair'); bump(c, 'ratio_pair', 11)
