#!/usr/bin/env python3
"""Famiglia C (campagna FX/materie prime 08/12/2026): rapporti fra materie prime a reversione. Criteri in report/FACTORY_FX_COMMODITIES_CRITERI_2026-12-08.md (scritti prima)."""
import sys, numpy as np, pandas as pd
from fxcom_common import *
PAIRS = [('Argento', 'Oro'), ('Rame', 'Oro'), ('Platino', 'Palladio'), ('Mais', 'Grano'), ('Soia', 'Mais')]
def carica(n):
    d = pd.read_csv('/tmp/claude-0/fxcom/CLS_%s.csv' % n, sep=';', parse_dates=['date']).set_index('date').close; return d
def trades(A, B, a, b, N=60, zt=2.0, mult=1.0, tmax=20, zstop=4.0):
    df = pd.concat([A, B], axis=1, join='inner').dropna(); df.columns = ['A', 'B']; lr = np.log(df.A / df.B); mu = lr.rolling(N).mean(); sd = lr.rolling(N).std(ddof=0); z = ((lr - mu) / sd).values
    CA, CB = df.A.values, df.B.values; T = df.index; n = len(df); out = []; i = N; ca, cb = COST[a] * mult, COST[b] * mult
    while i < n - 2:
        if abs(z[i]) > zt:
            e = i + 1; s = -1 if z[i] > 0 else 1   # z alto: SHORT A / LONG B (s = +1 long A short B)
            j = e; xi = None
            while j < n - 1:
                j += 1
                if (s == -1 and z[j] <= 0) or (s == 1 and z[j] >= 0) or abs(z[j]) > zstop: xi = min(j + 1, n - 1); break
                if j - e >= tmax: xi = j; break
            if xi is None: break
            ra = CA[xi] / CA[e] - 1; rb = CB[xi] / CB[e] - 1; g = s * (ra - rb); days = (T[xi] - T[e]).days
            sw = days / 360.0 * ((SW_L + SW_S) if True else 0.0) * mult   # una gamba long e una short: swap 5% + 2% annuo
            out.append((T[e], T[xi], g - ca - cb - sw, g, xi - e, s, sd.values[i])); i = xi
        else: i += 1
    return pd.DataFrame(out, columns=['t_in', 't_out', 'ret', 'gross', 'dur', 'side', 'sdlr'])
def null_rank(A, B, real, rng, reps=500):
    df = pd.concat([A, B], axis=1, join='inner').dropna(); df.columns = ['A', 'B']; CA, CB = df.A.values, df.B.values; T = df.index; yrs = T.year.values; ra, rb = COST[real.attrs['a']], COST[real.attrs['b']]; ranks = []
    for (y0, y1) in PER[:2]:
        sub = real[(real.t_in.dt.year >= y0) & (real.t_in.dt.year <= y1)]
        if len(sub) < 5: ranks.append(0.0); continue
        ok = np.where((yrs >= y0) & (yrs <= y1))[0]; ok = ok[ok < len(T) - 25]; pfs = []
        for _ in range(reps):
            e = rng.choice(ok, len(sub)); d = rng.choice(sub.dur.values, len(sub)); s = rng.choice([-1, 1], len(sub)); x = np.minimum(e + d, len(T) - 1)
            g = s * ((CA[x] / CA[e] - 1) - (CB[x] / CB[e] - 1)); days = np.array([(T[xx] - T[ee]).days for xx, ee in zip(x, e)]); r = g - ra - rb - days / 360.0 * (SW_L + SW_S); pfs.append(pf(r))
        pfs = np.array(pfs); ranks.append(float((pfs < met(sub, y0, y1)['pf']).mean() * 100))
    return ranks
def valuta(nome, tr_fn, A=None, B=None, series=None):
    pass
if __name__ == '__main__':
    rng = np.random.default_rng(20261208); L = ['# Famiglia C: rapporti a reversione - RISULTATI (fxcom_ratio.py, 08/12/2026)', '']
    S = {n: carica(n) for n in set(sum(PAIRS, ()))}; allt = []; rows = []
    c, prev, rr = rank_req('ratio_pair')
    for a, b in PAIRS:
        t = trades(S[a], S[b], a, b); t.attrs['a'] = a; t.attrs['b'] = b; t['pair'] = '%s/%s' % (a, b); allt.append(t)
        mi = [met(t, x, y) for x, y in PER]; t2 = trades(S[a], S[b], a, b, mult=2.0); pf2 = pf(pool(t2).ret.values); ap = float((pool(t).groupby(pool(t).t_in.dt.year).ret.sum() > 0).mean()) if len(pool(t)) else np.nan
        vic = []
        for N in (40, 50, 70, 80): vic.append(pf(pool(trades(S[a], S[b], a, b, N=N)).ret.values))
        for zt in (1.6, 1.8, 2.2, 2.4): vic.append(pf(pool(trades(S[a], S[b], a, b, zt=zt)).ret.values))
        plat = float(np.mean([v > 1.0 for v in vic])); rk = null_rank(S[a], S[b], t, rng)
        rows.append((a + '/' + b, mi, pf2, ap, plat, rk, len(pool(t)), t)); print(rows[-1][:7], flush=True)
    # aggregato multi-coppia
    T = pd.concat(allt).sort_values('t_in'); mi = [met(T, x, y) for x, y in PER]
    pf2 = pf(pd.concat([pool(trades(S[a], S[b], a, b, mult=2.0)) for a, b in PAIRS]).ret.values); ap = float((pool(T).groupby(pool(T).t_in.dt.year).ret.sum() > 0).mean())
    vic = []
    for kw in ([dict(N=n) for n in (40, 50, 70, 80)] + [dict(zt=z) for z in (1.6, 1.8, 2.2, 2.4)]):
        vic.append(pf(pd.concat([pool(trades(S[a], S[b], a, b, **kw)) for a, b in PAIRS]).ret.values))
    plat = float(np.mean([v > 1.0 for v in vic]))
    # controllo casuale aggregato: pooled random per pair
    ranks = []
    for (y0, y1), real in zip(PER[:2], mi[:2]):
        pfs = []
        for _ in range(300):
            rr_list = []
            for a, b in PAIRS:
                t = [x for x in allt if x.attrs['a'] == a][0]; sub = t[(t.t_in.dt.year >= y0) & (t.t_in.dt.year <= y1)]
                if len(sub) == 0: continue
                df = pd.concat([S[a], S[b]], axis=1, join='inner').dropna(); CA, CB, TT = df.iloc[:, 0].values, df.iloc[:, 1].values, df.index; yrs = TT.year.values
                ok = np.where((yrs >= y0) & (yrs <= y1))[0]; ok = ok[ok < len(TT) - 25]; e = rng.choice(ok, len(sub)); d = rng.choice(sub.dur.values, len(sub)); s = rng.choice([-1, 1], len(sub)); x = np.minimum(e + d, len(TT) - 1)
                g = s * ((CA[x] / CA[e] - 1) - (CB[x] / CB[e] - 1)); days = (TT[x] - TT[e]).days.values; rr_list.append(g - COST[a] - COST[b] - days / 360.0 * (SW_L + SW_S))
            pfs.append(pf(np.concatenate(rr_list)))
        ranks.append(float((np.array(pfs) < real['pf']).mean() * 100))
    rows.append(('AGGREGATO 5 coppie', mi, pf2, ap, plat, ranks, len(pool(T)), T))
    L += ['Rango casuale richiesto: %.1f (famiglia `ratio_pair`, prove precedenti %d). Soglie: PF IS >= %.2f, OOS >= %.2f, n IS+OOS >= %d, anni positivi >= %.0f%%, costi x2 >= %.2f, plateau >= %.0f%% di 8 vicini.' % (rr, prev, CFG['pf_is_min'], CFG['pf_oos_min'], CFG['min_trade'], 100 * CFG['anni_positivi_min'], CFG['costi_x2_pf_min'], 100 * CFG['plateau_vicini_min']), '',
          '| Coppia | n IS / OOS / HO | PF IS | PF OOS | PF HO | n IS+OOS | anni pos. | PF costi x2 | plateau | rango casuale IS / OOS | cancelli |', '|---|---|---|---|---|---|---|---|---|---|---|']
    for nm, mi, p2, ap, plat, rk, npool, t in rows:
        g = [mi[0]['pf'] >= CFG['pf_is_min'], mi[1]['pf'] >= CFG['pf_oos_min'], npool >= CFG['min_trade'], ap >= CFG['anni_positivi_min'], p2 >= CFG['costi_x2_pf_min'], plat >= CFG['plateau_vicini_min'], min(rk) >= rr]
        L.append('| %s | %d / %d / %d | %.2f | %.2f | %.2f | %d | %.0f%% | %.2f | %.0f%% | %s | %d/7 %s |' % (nm, mi[0]['n'], mi[1]['n'], mi[2]['n'], mi[0]['pf'], mi[1]['pf'], mi[2]['pf'], npool, 100 * ap if ap == ap else 0, p2, 100 * plat, [round(x) for x in rk], sum(g), 'PROMUOVI' if all(g) else 'SCARTA'))
    open('/home/user/GITHUB/report/FACTORY_FX_COMMODITIES_C_DATI_2026-12-08.md', 'w').write('\n'.join(L)); print('\n'.join(L))
    c, prev, rr = rank_req('ratio_pair'); bump(c, 'ratio_pair', len(PAIRS))
    T.to_csv('/tmp/claude-0/fxcom/ratio_trades.csv', index=False)
