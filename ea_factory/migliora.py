#!/usr/bin/env python3
"""Factory 'si puo migliorare?' (08/12/2026). Criteri scritti prima in report/FACTORY_MIGLIORA_CRITERI_2026-12-08.md.
Uso: python3 migliora.py [--solo A,B]   (screening di 5 leve per candidato, scelta sull'IS, specificita, scrive JSON in specs/migliora e risultati in migliora_out.json)"""
import sys, os, json, copy, subprocess
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fastsim as F
BASE = {'A': 'specs/EAF_RSIPB_GBPUSD_H.json', 'B': 'specs/m5/M5_FX_USDCAD_RSIPB_opt.json', 'C': 'specs/lotto1/L1_FX_GBPJPY_DON55_H4.json', 'D': 'specs/m5/M5_NASUSD_RSIPB_opt.json'}
FAM = {'A': 'rsi_FX_GBPUSD', 'B': 'rsi_FX_USDCAD', 'C': 'donchian_FX_GBPJPY', 'D': 'rsi_NASUSD'}
H12 = 16773119
def flt(t, **k): d = dict(type=t, tf='D1', period=0, lookback=0, p1=0.0, p2=0.0); d.update(k); return d
VOL = lambda: flt('volrel', tf='H4', period=14, lookback=50, p1=0.8, p2=2.0)
NOFRI = lambda: flt('dow', tf='H4', p1=30.0)
def add(f): return lambda s: s['filters'].append(f()) or s
def setp(path, v):
    def g(s):
        a, b = path.split('.'); s[a][b] = v; return s
    return g
def ema(per):
    def g(s):
        for f in s['filters']:
            if f['type'] == 'trend_ema': f['period'] = per
        return s
    return g
def addema200(s): s['filters'].append(flt('trend_ema', period=200)); return s
LEVE = {
 'A': [('A1', 'niente ingressi di venerdi', add(NOFRI), 'filtro'), ('A2', 'volrel 0,8-2,0', add(VOL), 'filtro'), ('A3', 'trend EMA D1 100', ema(100), 'filtro'),
       ('A4', 'stop 1,5 ATR', setp('exit.stop_atr', 1.5), 'exit'), ('A5', 'tempo 30 barre', setp('exit.time_bars', 30), 'exit')],
 'B': [('B1', 'niente barra 12:00', add(lambda: flt('hour', tf='H4', p1=float(H12))), 'filtro'), ('B2', 'niente venerdi', add(NOFRI), 'filtro'), ('B3', 'volrel 0,8-2,0', add(VOL), 'filtro'),
       ('B4', 'trend EMA D1 100', ema(100), 'filtro'), ('B5', 'stop 1,5 ATR', setp('exit.stop_atr', 1.5), 'exit')],
 'C': [('C1', 'trend EMA D1 200', addema200, 'filtro'), ('C2', 'volrel 0,8-2,0', add(VOL), 'filtro'), ('C3', 'compressione D1 < 0,8 ATR', add(lambda: flt('compression', p1=0.8)), 'filtro'),
       ('C4', 'niente venerdi', add(NOFRI), 'filtro'), ('C5', 'trail 4 ATR', setp('exit.trail_atr', 4.0), 'exit')],
 'D': [('D1', 'volrel 0,8-2,0', add(VOL), 'filtro'), ('D2', 'trend EMA D1 100', ema(100), 'filtro'), ('D3', 'stop 3 ATR', setp('exit.stop_atr', 3.0), 'exit'),
       ('D4', 'tempo 30 barre', setp('exit.time_bars', 30), 'exit'), ('D5', 'RSI p1 35', setp('entry.p1', 35), 'exit')]}
VICINI = {'A4': ('exit.stop_atr', (1.2, 1.8)), 'B5': ('exit.stop_atr', (1.2, 1.8)), 'A5': ('exit.time_bars', (24, 36)), 'D4': ('exit.time_bars', (24, 36)),
          'C5': ('exit.trail_atr', (3.5, 4.5)), 'D3': ('exit.stop_atr', (2.4, 3.6)), 'D5': ('entry.p1', (33, 37))}
def load(c): return json.load(open(os.path.join(HERE, BASE[c])))
def run(sp, d, m): return F.simula(sp, d, m)
def met(df, per):
    return [F.metriche(df, a, b) for a, b in per]
def pooled(df, per): return df[(df.t_in.dt.year >= per[0][0]) & (df.t_in.dt.year <= per[1][1])]
def dd_prop(df, risk=0.5):
    if not len(df): return 0.0
    r = df.sort_values('t_out').R.values * risk; c = np.cumsum(r); return float((np.maximum.accumulate(np.r_[0, c])[1:] - c).max())
def main():
    solo = sys.argv[sys.argv.index('--solo') + 1].split(',') if '--solo' in sys.argv else list('ABCD')
    out = {}; rng = np.random.default_rng(20261208)
    for c in solo:
        b = load(c); d, m = F.carica_mercato(b['market']); per = m['periodi']; bdf = run(b, d, m); bm = met(bdf, per); bp = pooled(bdf, per); bpf = F.pf(bp.R.values); nb = len(bp)
        res = {'base': dict(IS=(bm[0]['n'], bm[0]['pf']), OOS=(bm[1]['n'], bm[1]['pf']), HO=(bm[2]['n'], bm[2]['pf']), pool_pf=bpf, n=nb), 'leve': []}
        for cod, nome, fn, tipo in LEVE[c]:
            sp = fn(copy.deepcopy(b)); sp['name'] = b['name'] + '_' + cod; df = run(sp, d, m); mm = met(df, per); pp = pooled(df, per); ret = len(pp) / nb
            res['leve'].append(dict(cod=cod, nome=nome, tipo=tipo, IS=(mm[0]['n'], mm[0]['pf']), OOS=(mm[1]['n'], mm[1]['pf']), HO=(mm[2]['n'], mm[2]['pf']), pool_pf=F.pf(pp.R.values), n=len(pp), ret=ret, anni=mm[0]['anni_pos']))
        amm = [l for l in res['leve'] if l['ret'] >= 0.6 or l['cod'] == 'D5']
        if amm:
            best = sorted(amm, key=lambda l: (-round(l['IS'][1], 2), -l['IS'][0]))[0]; res['scelta'] = best['cod']
            fn = [x for x in LEVE[c] if x[0] == best['cod']][0][2]; sp = fn(copy.deepcopy(b)); sp['name'] = b['name'] + '_' + best['cod']; sp['market'] = b['market']
            json.dump(sp, open(os.path.join(HERE, 'specs', 'migliora', sp['name'] + '.json'), 'w'), indent=1)
            df = run(sp, d, m); pp = pooled(df, per); best['dd_prop'] = dd_prop(pp); res['base']['dd_prop'] = dd_prop(bp)
            if best['tipo'] == 'filtro':   # sottoinsiemi casuali della baseline
                pf_r = np.array([F.pf(bp.R.values[rng.choice(nb, size=min(len(pp), nb), replace=False)]) for _ in range(2000)]); best['rank_sub'] = float((pf_r < F.pf(pp.R.values)).mean() * 100)
                # esclusioni alternative
                alt = []
                if best['cod'] == 'B1':
                    for h in (0, 4, 8, 16, 20):
                        s2 = copy.deepcopy(b); s2['filters'].append(flt('hour', tf='H4', p1=float(16777215 - (1 << h)))); mm2 = met(run(s2, d, m), per); alt.append((h, mm2[0]['pf'], mm2[1]['pf']))
                elif best['cod'] in ('A1', 'B2', 'C4'):
                    for wd, nm in ((1, 'lun'), (2, 'mar'), (3, 'mer'), (4, 'gio')):
                        s2 = copy.deepcopy(b); s2['filters'].append(flt('dow', tf='H4', p1=float(62 - (1 << wd)))); mm2 = met(run(s2, d, m), per); alt.append((nm, mm2[0]['pf'], mm2[1]['pf']))
                if alt:
                    gi = best['IS'][1] - bm[0]['pf']; go = best['OOS'][1] - bm[1]['pf']
                    best['alt'] = alt; best['alt_sopra_meta'] = sum(1 for _, a, o in alt if (a - bm[0]['pf']) > gi / 2 and (o - bm[1]['pf']) > go / 2)
            else:
                path, vals = VICINI[best['cod']]; vic = []
                for v in vals:
                    s2 = copy.deepcopy(sp); a_, b_ = path.split('.'); s2[a_][b_] = v; dfv = run(s2, d, m); mv = met(dfv, per); vic.append((v, mv[0]['pf'], F.pf(pooled(dfv, per).R.values)))
                best['vicini'] = vic; best['vicini_ok'] = all((x[1] >= bm[0]['pf'] + 0.05) and (x[2] > bpf) for x in vic)
        out[c] = res
    json.dump(out, open(os.path.join(HERE, 'migliora_out.json'), 'w'), indent=1, default=float)
    for c, r in out.items():
        bs = r['base']; print('\n==', c, 'BASE IS %.2f(%d) OOS %.2f(%d) HO %.2f(%d) pool %.2f dd %.1f' % (bs['IS'][1], bs['IS'][0], bs['OOS'][1], bs['OOS'][0], bs['HO'][1], bs['HO'][0], bs['pool_pf'], bs.get('dd_prop', 0)))
        for l in r['leve']:
            print('%s %-28s IS %.2f(%d) OOS %.2f(%d) HO %.2f(%d) pool %.2f ret %.0f%%%s' % (l['cod'], l['nome'], l['IS'][1], l['IS'][0], l['OOS'][1], l['OOS'][0], l['HO'][1], l['HO'][0], l['pool_pf'], 100 * l['ret'], '  <- SCELTA' if l['cod'] == r.get('scelta') else ''))
            if l['cod'] == r.get('scelta'): print('    extra:', {k: v for k, v in l.items() if k in ('rank_sub', 'alt', 'alt_sopra_meta', 'vicini', 'vicini_ok', 'dd_prop')})
if __name__ == '__main__': main()
