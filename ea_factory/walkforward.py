#!/usr/bin/env python3
"""EA Factory, M2: walk-forward a finestre mobili. Uso: python3 walkforward.py specs/NOME.json  (griglia N x trail attorno alla base; IS 3 anni, OOS 1 anno)."""
import sys, os, json, itertools, datetime
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fastsim as F
spec = json.load(open(sys.argv[1])); nome = spec['name']; d, m = F.carica_mercato(spec['market']); y0 = m['periodi'][0][0]
base_n = spec['entry']['n']; base_tr = spec['exit']['trail_atr']
grid = list(itertools.product([int(round(base_n * f)) for f in (0.7, 1.0, 1.3)], [base_tr - 0.5, base_tr, base_tr + 0.5]))
T = {g: F.simula(spec, d, m, ov={'entry.n': g[0], 'exit.trail_atr': g[1]}) for g in grid}
T = {g: t[t.t_in.dt.year >= y0] for g, t in T.items()}
last = max(t.t_in.dt.year.max() for t in T.values()); rows = []; oos_all = []; fix_all = []
for ys in range(y0, last - 3):
    isy = (ys, ys + 2); oy = ys + 3
    best = None
    for g, t in T.items():
        s = t[(t.t_in.dt.year >= isy[0]) & (t.t_in.dt.year <= isy[1])]
        if len(s) < 15: continue
        p = F.pf(s.R.values)
        if best is None or p > best[1]: best = (g, p)
    if best is None: continue
    o = T[best[0]]; o = o[o.t_in.dt.year == oy]; f = T[(base_n, base_tr)]; f = f[f.t_in.dt.year == oy]
    oos_all.append(o); fix_all.append(f)
    rows.append((isy, oy, best[0], round(best[1], 2), len(o), round(o.R.sum(), 2), round(f.R.sum(), 2)))
O = pd.concat(oos_all); X = pd.concat(fix_all)
con = [r for r in rows if r[4] > 0]; frac = float(np.mean([r[5] > 0 for r in con])) if con else float('nan')
pfo = F.pf(O.R.values); pfx = F.pf(X.R.values)
G = [('quota anni OOS in profitto >= 60%% (70%% standard forum)', frac >= 0.6, round(frac, 2)), ('PF OOS concatenato >= 1,15', pfo >= 1.15, round(pfo, 2)), ('operazioni OOS >= 150', len(O) >= 150, len(O))]
esito = 'PASSA' if all(g[1] for g in G) else 'NON PASSA'
L = ['# Walk-forward: %s su %s (%s)' % (nome, spec['market'], datetime.date.today()), '', '**ESITO: %s**' % esito, '', 'Griglia (N, trail): %s. Finestre IS 3 anni / OOS 1 anno, dal %d.' % (grid, y0), '',
     '| IS | OOS | scelta (N, trail) | PF IS | n OOS | R OOS scelta | R OOS regola fissa |', '|---|---|---|---|---|---|---|'] + ['| %s | %d | %s | %.2f | %d | %.2f | %.2f |' % r for r in rows]
L += ['', '## Cancelli', ''] + ['- %s %s -> %s' % ('OK ' if g[1] else '**NO**', g[0], g[2]) for g in G]
L += ['', 'Regola fissa sugli stessi anni: PF %.2f, n %d, R %.1f; walk-forward: PF %.2f, n %d, R %.1f.' % (pfx, len(X), X.R.sum(), pfo, len(O), O.R.sum())]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verdetti', 'WF_%s_%s.md' % (nome, datetime.date.today())); open(p, 'w').write('\n'.join(L)); print('\n'.join(L)); print('->', p)
