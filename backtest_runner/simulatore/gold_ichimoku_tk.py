#!/usr/bin/env python3
"""Replica Python di Gold_Ichimoku_TK_ATR_EA (oro H1, default: solo long, uscita su cross opposto, SL 1,5 ATR). Uso: gold_ichimoku_tk.py <out.csv> [both]"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/GITHUB/ea_factory')
import fastsim as F
def pf(r):
    g = r[r > 0].sum(); p = -r[r < 0].sum(); return g / p if p > 0 else float('nan')
def segnali(d, ten=7, kij=22, sb=44, atrp=14):
    h, l, c = d.high, d.low, d.close
    dn = lambda n: (h.rolling(n).max() + l.rolling(n).min()) / 2
    tk, kj = dn(ten), dn(kij); sa = (tk + kj) / 2; sbb = dn(sb); top = np.maximum(sa, sbb); bot = np.minimum(sa, sbb)
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1); atr = tr.rolling(atrp).mean()
    up = (tk > kj) & (tk.shift() <= kj.shift()); dw = (tk < kj) & (tk.shift() >= kj.shift())
    return pd.DataFrame(dict(up=up, dw=dw, ku=c > top, kd=c < bot, atr=atr, tk=tk, kj=kj, dist=np.where(c > top, c - top, np.where(c < bot, bot - c, 0.0))), index=d.index)
def simula(d, S, both=False, cost=0.35, swap_long=0.055, slm=1.5, UPOVR=None):
    idx = d.index; O = d.open.values; H = d.high.values; L = d.low.values; n = len(d); A = S.atr.values
    UP = (S.up & S.ku).values if UPOVR is None else UPOVR; DW = (S.dw & S.kd).values; XU = S.up.values; XD = S.dw.values; rows = []; i = 60; free = 0
    while i < n - 2:
        side = 1 if UP[i] else (-1 if (both and DW[i]) else 0)
        if side == 0 or i < free or not A[i] > 0: i += 1; continue
        e = i + 1; ent = O[e]; dist = slm * A[i]; sl = ent - side * dist; j = e; mfe = mae = 0.0; ex = None; kind = ''
        while j < n:
            if side > 0:
                if O[j] <= sl: ex = O[j]; kind = 'SL'; break
                if L[j] <= sl: ex = sl; kind = 'SL'; break
                mfe = max(mfe, H[j] - ent); mae = max(mae, ent - L[j])
                if XD[j] and j + 1 < n: ex = O[j + 1]; kind = 'CROSS'; j += 1; break
            else:
                if O[j] >= sl: ex = O[j]; kind = 'SL'; break
                if H[j] >= sl: ex = sl; kind = 'SL'; break
                mfe = max(mfe, ent - L[j]); mae = max(mae, H[j] - ent)
                if XU[j] and j + 1 < n: ex = O[j + 1]; kind = 'CROSS'; j += 1; break
            j += 1
        if ex is None: break
        nights = (idx[j].normalize() - idx[e].normalize()).days; sw = (swap_long * ent * nights / 365.0) if side > 0 else 0.0
        rows.append(dict(ts_open=idx[e], ts_close=idx[j], symbol='XAUUSD', side='long' if side > 0 else 'short', tag='IchimokuTK', entry=ent,
                         R_gross=side * (ex - ent) / dist, cost_R=(cost + sw) / dist, mae_R=mae / dist, mfe_R=mfe / dist, atr_entry=A[i], exit_kind=kind, bars=j - e,
                         dist_nuvola_atr=S.dist.values[i] / A[i], gap_tk_atr=abs(S.tk.values[i] - S.kj.values[i]) / A[i], hour=idx[e].hour, dow=idx[e].dayofweek))
        free = j; i = max(i + 1, j)
    return pd.DataFrame(rows)
def simula_rand(d, S, r): return simula(d, S, False, UPOVR=r)
if __name__ == '__main__':
    d, m = F.carica_mercato('XAUUSD'); S = segnali(d); both = len(sys.argv) > 2
    t = simula(d, S, both); t.to_csv(sys.argv[1], index=False); t['Rn'] = t.R_gross - t.cost_R; t['y'] = t.ts_open.dt.year
    for lab, sub in (('TUTTI', t), ('long', t[t.side == 'long']), ('short', t[t.side == 'short'])):
        if len(sub) == 0: continue
        for nome, a, b in (('IS 2004-14', 2004, 2014), ('OOS 2015-22', 2015, 2022), ('HO 2023-26', 2023, 2026)):
            x = sub[(sub.y >= a) & (sub.y <= b)]
            if len(x) == 0: continue
            print('%-6s %-12s n=%4d PF netto %.2f lordo %.2f  Rn medio %+.3f costo %.3fR win%% %.0f  anni+ %d/%d' % (lab, nome, len(x), pf(x.Rn), pf(x.R_gross), x.Rn.mean(), x.cost_R.mean(), 100 * (x.Rn > 0).mean(), int((x.groupby('y').Rn.sum() > 0).sum()), x.y.nunique()))
