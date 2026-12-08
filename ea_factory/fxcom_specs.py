#!/usr/bin/env python3
"""Genera le specifiche della campagna FX/materie prime (08/12/2026) in specs/fxcom/. Parametri FISSATI nel file criteri prima dei test."""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'specs', 'fxcom'); os.makedirs(OUT, exist_ok=True)
FX = ['EURUSD','GBPUSD','AUDUSD','NZDUSD','USDCAD','USDCHF','EURGBP','USDJPY','EURJPY','GBPJPY']
CM = ['Rame','Petrolio_Brent','Petrolio_WTI','Gas_naturale','Gasolio_riscaldamento','Benzina','Mais','Grano','Soia','Zucchero']
def base(name, magic, market, entry, exit_, filters, tun, note):
    return {"name": name, "version": "1.00", "magic": magic, "comment": name[:16], "main": {"tf": "D1", "atr_period": 14}, "entry": entry, "sides": {"long": True, "short": True},
            "exit": exit_, "filters": filters, "reentry": 0, "tunable": tun, "shield": {"risk_pct": 0.5, "daily_dd_pct": 4.0, "total_dd_pct": 8.0}, "note": note, "wait_after_exit": False, "market": market}
mg = 977000
for p in FX:
    for v in (0, 1):
        mg += 1; flt = [{"type": "er", "period": 20, "lookback": 0, "p1": 0.30, "p2": 0.0}] if v else []
        tun = ["entry.n", "entry.z", "exit.stop_atr", "exit.time_bars"] + (["filters.f0.p1"] if v else [])
        s = base('FXZ_%s_V%d' % (p, v), mg, 'FXD_' + p, {"type": "zscore", "n": 20, "z": 2.0}, {"stop_atr": 2.0, "trail_atr": 0.0, "tp_r": 1.0, "time_bars": 5}, flt, tun, 'Famiglia A: z-score D1 N20 |z|>2, %s' % ('con regime ER20<=0,30' if v else 'senza filtro'))
        json.dump(s, open(os.path.join(OUT, s['name'] + '.json'), 'w'), indent=1)
mg = 978000
for c in CM:
    for mode in (1, -1):
        mg += 1; nm = 'CMT_%s_%s' % (c, 'CONT' if mode == 1 else 'FADE')
        s = base(nm, mg, 'CMD_' + c, {"type": "thrust", "k": 1.2, "mode": mode}, {"stop_atr": 1.5, "trail_atr": 0.0, "tp_r": 0.0, "time_bars": 3}, [], ["entry.k", "exit.stop_atr", "exit.time_bars"], 'Famiglia B: spinta D1 > 1,2 ATR, %s, hold 3 barre' % ('continuazione' if mode == 1 else 'inversione'))
        json.dump(s, open(os.path.join(OUT, nm + '.json'), 'w'), indent=1)
print(len(os.listdir(OUT)), 'specifiche in', OUT)
