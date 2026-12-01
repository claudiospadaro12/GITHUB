#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: operazioni di una o piu SPECIFICHE della EA Factory (ea_factory/fastsim.py) -> CSV del triage.
Uso: python3 factory_trades.py <out.csv> <spec1.json> [spec2.json ...]   (le specifiche di una stessa famiglia si uniscono in un solo log)
R_gross = R lordo del motore veloce, cost_R = costo (spread + swap) in R; solo operazioni dal primo anno del periodo IS di ciascun mercato."""
import sys, os, json
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ea_factory'))
import fastsim as F
rows = []
for f in sys.argv[2:]:
    s = json.load(open(f)); d, m = F.carica_mercato(s['market']); df = F.simula(s, d, m); y0 = m['periodi'][0][0]
    df = df[df.t_in.dt.year >= y0]
    for r in df.itertuples():
        rows.append(dict(ts_open=r.t_in, ts_close=r.t_out, symbol=s['market'], side='long' if r.side > 0 else 'short', tag=s['name'], entry=r.ent, exit_ref='', risk_price=r.dist, R_gross=r.Rlordo, cost_R=r.costo_R, mae_R='', mfe_R='', atr_entry=r.dist / s['exit']['stop_atr']))
out = pd.DataFrame(rows).sort_values('ts_open'); out.to_csv(sys.argv[1], index=False); print(len(out), 'operazioni ->', sys.argv[1])
