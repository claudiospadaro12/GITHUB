#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: operazioni dei rapporti fra materie prime (ea_factory/fxcom_ratio.py) -> CSV del triage.
Rischio R = 2 x deviazione standard del log-rapporto a 60 giorni all'ingresso (distanza fra z=2 e lo stop di emergenza z=4), in % del nozionale di una gamba.
Uso: python3 fxcom_ratio_trades.py <out.csv>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ea_factory'))
import pandas as pd
import fxcom_ratio as R
S = {n: R.carica(n) for n in set(sum(R.PAIRS, ()))}; rows = []
for a, b in R.PAIRS:
    t = R.trades(S[a], S[b], a, b)
    for r in t.itertuples():
        risk = 2 * r.sdlr; rows.append(dict(ts_open=r.t_in, ts_close=r.t_out, symbol='%s/%s' % (a, b), side='long' if r.side > 0 else 'short', tag='RATIO_%s_%s' % (a, b), entry=1.0, exit_ref='', risk_price=risk, R_gross=r.gross / risk, cost_R=(r.gross - r.ret) / risk, mae_R='', mfe_R='', atr_entry=risk))
out = pd.DataFrame(rows).sort_values('ts_open'); out = out[out.ts_open.dt.year >= 2004]; out.to_csv(sys.argv[1], index=False); print(len(out), 'operazioni ->', sys.argv[1])
