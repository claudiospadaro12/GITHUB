#!/usr/bin/env python3
"""Famiglia D (campagna FX/materie prime 08/12/2026): stagionalita mensile delle materie prime, walk-forward. Criteri nel file criteri (scritti prima)."""
import numpy as np, pandas as pd
from fxcom_common import *
MK = ['Rame','Petrolio_Brent','Petrolio_WTI','Gas_naturale','Gasolio_riscaldamento','Benzina','Mais','Grano','Soia','Zucchero','Caffe','Cacao','Cotone','Argento','Platino','Palladio']
def mensili(n):
    d = pd.read_csv('/tmp/claude-0/fxcom/CLS_%s.csv' % n, sep=';', parse_dates=['date']).set_index('date').close
    me = d.groupby([d.index.year, d.index.month]).last(); dt = d.index.to_series().groupby([d.index.year, d.index.month]).last(); r = me.pct_change(); out = pd.DataFrame({'ret': r.values, 'end': dt.values}, index=me.index); out.index.names = ['y', 'm']
    out['start'] = out.end.shift(1); out['days'] = (out.end - out.start).dt.days; return out.dropna().reset_index()
def seleziona(M, thr, rot=0):
    cells = {}
    for n, df in M.items():
        df = df.copy(); df['mm'] = ((df.m - 1 + rot) % 12) + 1; s = df[(df.y >= PER[0][0]) & (df.y <= PER[0][1])]
        for mm, g in s.groupby('mm'):
            if len(g) < 8 or g.ret.std() == 0: continue
            t = g.ret.mean() / (g.ret.std(ddof=1) / np.sqrt(len(g)))
            if abs(t) >= thr: cells[(n, mm)] = 1 if g.ret.mean() > 0 else -1
    return cells
def tr(M, cells, mult=1.0, rot=0):
    out = []
    for (n, mm), sg in cells.items():
        df = M[n].copy(); df['mm'] = ((df.m - 1 + rot) % 12) + 1; s = df[df.mm == mm]
        sw = np.where(sg > 0, SW_L, SW_S) * s.days.values / 360.0 * mult; ret = sg * s.ret.values - COST[n] * mult - sw
        out.append(pd.DataFrame({'t_in': pd.to_datetime(s.start.values), 'ret': ret, 'mk': n, 'mm': mm}))
    return pd.concat(out) if out else pd.DataFrame(columns=['t_in', 'ret', 'mk', 'mm'])
def pfper(t, a, b): return met(t, a, b)['pf'] if len(t) else np.nan
if __name__ == '__main__':
    rng = np.random.default_rng(20261208); M = {n: mensili(n) for n in MK}; c, prev, rr = rank_req('season_cmd')
    cells = seleziona(M, 2.0); T = tr(M, cells); mi = [met(T, a, b) for a, b in PER]; T2 = tr(M, cells, mult=2.0); pf2 = pf(pool(T2).ret.values)
    ap = float((pool(T).groupby(pool(T).t_in.dt.year).ret.sum() > 0).mean()) if len(pool(T)) else np.nan
    vic = {thr: pfper(tr(M, seleziona(M, thr)), *PER[1]) for thr in (1.5, 1.75, 2.25, 2.5)}; plat = float(np.mean([v > 1 for v in vic.values()]))
    pfs = []; ncell = []
    for _ in range(500):   # NULL (corretto prima di guardare il rango): i 12 rendimenti di ogni anno vengono mescolati DENTRO l'anno (rompe l'effetto del mese, tiene il regime annuale)
        Mn = {}
        for n in MK:
            d = M[n].copy(); d['ret'] = d.groupby('y').ret.transform(lambda x: rng.permutation(x.values)); Mn[n] = d
        cc = seleziona(Mn, 2.0); ncell.append(len(cc))
        if cc: pfs.append(pfper(tr(Mn, cc), *PER[1]))
    pfs = np.array([p for p in pfs if p == p]); rk = float((pfs < mi[1]['pf']).mean() * 100) if len(pfs) else 0.0
    # celle per mercato/mese
    ce = ', '.join('%s m%d %s' % (n, mm, '+' if sg > 0 else '-') for (n, mm), sg in sorted(cells.items()))
    n_hyp = len(MK) * 12
    G = [('PF OOS >= %.2f' % CFG['pf_oos_min'], mi[1]['pf'] >= CFG['pf_oos_min']), ('n IS+OOS >= %d' % CFG['min_trade'], len(pool(T)) >= CFG['min_trade']), ('anni positivi >= 60%', ap >= CFG['anni_positivi_min']), ('costi x2 PF >= %.2f' % CFG['costi_x2_pf_min'], pf2 >= CFG['costi_x2_pf_min']), ('plateau soglia t (4 vicini, serve 80%)', plat >= CFG['plateau_vicini_min']), ('rango casuale >= %.1f' % rr, rk >= rr)]
    L = ['# Famiglia D: stagionalita mensile materie prime - RISULTATI (fxcom_season.py, 08/12/2026)', '', 'Ipotesi esaminate in IS: %d celle (mercato x mese); selezionate con |t| >= 2,0 su IS 2004-2014: **%d celle**. Atteso per caso (~5%% di %d): %.0f.' % (n_hyp, len(cells), n_hyp, 0.05 * n_hyp), '', 'Celle: ' + ce, '',
         '| Periodo | n | PF | totale % | anni positivi |', '|---|---|---|---|---|']
    for lab, x in zip(('IS (in campione per costruzione)', 'OOS 2015-22', 'HO 2023-26'), mi): L.append('| %s | %d | %.2f | %.1f | %s |' % (lab, x['n'], x['pf'], 100 * x['tot'], '%.0f%%' % (100 * x['ap']) if x['n'] else '-'))
    L += ['', 'Cancelli (PF IS non e un cancello: la selezione e in campione):']
    for g, ok in G: L.append('- %s %s' % ('OK ' if ok else '**NO**', g))
    L += ['', 'Valori: PF costi x2 = %.2f; anni positivi IS+OOS = %.0f%%; PF OOS per soglia t %s; null con rendimenti mescolati dentro lo stesso anno: PF OOS mediano %.2f, p95 %.2f, rango reale %.0f (celle selezionate nei null: mediana %d); n IS+OOS = %d.' % (pf2, 100 * ap if ap == ap else 0, {k: round(float(v), 2) for k, v in vic.items()}, np.median(pfs), np.percentile(pfs, 95), rk, int(np.median(ncell)), len(pool(T))), '', '**ESITO: %s**' % ('PROMUOVI' if all(ok for _, ok in G) else 'SCARTA')]
    open('/home/user/GITHUB/report/FACTORY_FX_COMMODITIES_D_DATI_2026-12-08.md', 'w').write('\n'.join(L)); print('\n'.join(L)); c, prev, rr = rank_req('season_cmd'); bump(c, 'season_cmd', 1); T.to_csv('/tmp/claude-0/fxcom/season_trades.csv', index=False)
