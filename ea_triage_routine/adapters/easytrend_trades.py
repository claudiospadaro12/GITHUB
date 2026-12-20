#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: report del tester MT5 di ABTG_EasyTrend (EURUSD H1) -> CSV del triage.
Uso: python3 easytrend_trades.py <cartella_report_estratti> <prefisso, es. ET101_S0> <out.csv>
Legge i report <prefisso>_IS/_OOS/_HO (gli altri, TICK e M1_STESSA, si ignorano: si sovrappongono all'HO).
R = pnl / (1% del saldo all'ingresso; il saldo riparte da 80.000 in ogni corsa). R_gross = (pnl - commissioni - swap)/rischio, cost_R = (commissioni+swap)/rischio:
lo SPREAD e nel prezzo e NON e in cost_R (dichiarato). Orari = server BCM (GMT+1 fisso). MAE/MFE non disponibili: la leva TP non e calcolabile."""
import sys, re, glob, os, datetime as dt
import pandas as pd
def load(f):
    b = open(f, 'rb').read(); t = b.decode('utf-16') if b[:2] == b'\xff\xfe' else b.decode('utf-8', 'ignore')
    t = re.sub(r'<[^>]+>', '|', t); t = re.sub(r'\s+', ' ', t); return re.sub(r'(\| ?)+', '|', t)
def num(s): return float(s.replace(' ', '').replace('\u00a0', ''))
folder, pref, out = sys.argv[1:4]
rows = []
for per in ('IS', 'OOS', 'HO'):
    fs = glob.glob(os.path.join(folder, 'EASYTREND_%s_%s_2*.htm' % (pref, per)))
    if not fs: sys.exit('manca il report ' + pref + '_' + per)
    t = load(fs[0]); j = t.find('Affari|'); dtx = t[j:]
    bal = 80000.0; cur = None
    for p in re.split(r'\|(?=\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d\|\d+\|EURUSD)', dtx)[1:]:
        c = p.split('|'); tm, dl, sy, ty, di, vol, px, od, co, sw, pr, ba = c[:12]; cm = c[12] if len(c) > 12 else ''
        T = dt.datetime.strptime(tm, '%Y.%m.%d %H:%M:%S')
        if di == 'in':
            cur = dict(t0=T, side='long' if ty == 'buy' else 'short', entry=float(px), co=num(co), bal=bal)
        elif cur:
            cost = cur['co'] + num(co) + num(sw); gross = num(pr); risk = 0.01 * cur['bal']
            bal = num(ba)
            rows.append(dict(ts_open=cur['t0'], ts_close=T, symbol='EURUSD', side=cur['side'], tag=per, entry=cur['entry'],
                             R_gross=gross / risk, cost_R=-cost / risk)); cur = None
df = pd.DataFrame(rows).sort_values('ts_open'); df.to_csv(out, index=False)
print(len(df), 'operazioni ->', out, '| R_gross medio %.3f | cost_R medio %.3f' % (df.R_gross.mean(), df.cost_R.mean()))
