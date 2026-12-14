#!/usr/bin/env python3
"""Parser di R57: varianti nostre di G50561 e Zairex_MT5_longterm_O (criteri: report/UBS_R57_CRITERI_2026-12-13.md).
Uso: python3 backtest_pipeline/ubs_r57_parse.py <cartella_estratta_con_slash_finale> [data]
Controlli A/B da R56 (RISULTATI_R56_2026-12-13.csv); controllo T da R34C (G50561 1,79/185 op; longterm_O 4,60/203 op)."""
import glob, re, sys, os, statistics
import pandas as pd
B = sys.argv[1]; DATA = sys.argv[2] if len(sys.argv) > 2 else '2026-12-14'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
J = pd.read_csv('report/UBS_NOTTE/JOBS_R57.csv', sep=';')
R56 = pd.read_csv('report/UBS_NOTTE/RISULTATI_R56_2026-12-13.csv', sep=';')
CT = {'XAUUSD_G50561': (1.79, 185), 'XAUUSD_Zairex_MT5_longterm_O': (4.60, 203)}
def num(x): return float(x.replace(' ', '').replace('\xa0', '').replace('%', ''))
rows = []
for r in J.itertuples():
    m = re.match(r'S(\d+)V(\d)([ABT])$', r.job); sid, v, w = int(m.group(1)), int(m.group(2)), m.group(3)
    h = glob.glob(B + 'UBSR57_%s_*/*/report/*.htm' % r.job)
    d = dict(job=r.job, sid=sid, v=v, w=w, set=r.file.replace('.set', ''), ok=0)
    if h:
        try:
            t = open(h[0], 'rb').read().decode('utf-16'); s = re.sub(r'<[^>]+>', '|', t); s = re.sub(r'[\s|]*\|[\s|]*', '|', s)
            def g(k):
                mm = re.search(re.escape(k) + r'[^|]*\|([^|]*)\|', s); return mm.group(1) if mm else ''
            q = re.search(r'(\d+)', g('Qualità dello Storico'))
            d.update(ok=1, pf=num(g('Fattore di Profitto')), op=int(g('Numero di Operazioni di Trading Totali')), net=num(g('Profitto Totale Netto')),
                     dd=num(g('Equità Drawdown Massima').split('(')[0]) / 1000.0, qual=float(q.group(1)) if q else -1)
        except Exception as e: d['err'] = str(e)
    rows.append(d)
D = pd.DataFrame(rows); print('passate valide: %d / %d' % (int(D.ok.sum()), len(D)))
out = []; sr = []
for sid, gs in D.groupby('sid'):
    nm = gs.iloc[0]['set']; tpf, top = CT[nm]
    ct = gs[(gs.v == 0) & (gs.w == 'T')].iloc[0]
    rep = abs(ct.op - top) <= 0.03 * top and abs(ct.pf - tpf) <= 0.03
    ut = 0; cad = dict(A=0, B=0, T=0, rel=0); Tp = []
    for v in range(1, 7):
        x = {w: gs[(gs.v == v) & (gs.w == w)].iloc[0] for w in 'ABT'}
        a, b, t = x['A'], x['B'], x['T']
        ok = dict(A=a.pf >= 1.15 and a.op >= 30, B=b.pf >= 1.15 and b.op >= 30, T=t.pf >= 1.15 and t.op >= 30, rel=t.pf >= 0.75 * tpf)
        u = all(ok.values()); ut += u; Tp.append(t.pf)
        for k in cad: cad[k] += (not ok[k])
        out.append(dict(set=nm, v=v, A_pf=a.pf, A_op=a.op, B_pf=b.pf, B_op=b.op, T_pf=t.pf, T_op=t.op, T_dd=t.dd, qualT=t.qual,
                        esito='UTILIZZABILE' if u else 'no (' + ','.join(k for k in ok if not ok[k]) + ')'))
    sr.append(dict(set=nm, ctrl_T_pf=ct.pf, ctrl_T_op=ct.op, rif_pf=tpf, rif_op=top, riprodotto=rep, utilizzabili=ut, promosso=ut >= 4,
                   med_T=statistics.median(Tp), max_T=max(Tp), **{'cad_' + k: c for k, c in cad.items()}))
O = pd.DataFrame(out); S = pd.DataFrame(sr)
f = 'report/UBS_NOTTE/RISULTATI_R57_%s.csv' % DATA; O.to_csv(f, sep=';', index=False); S.to_csv(f.replace('.csv', '_SET.csv'), sep=';', index=False)
pd.set_option('display.width', 250)
print(S.round(2).to_string(index=False)); print(O.round(2).to_string(index=False))
g, l = S.iloc[0], S.iloc[1]
print('P1 controllo T riprodotto entrambi:', 'SI' if S.riprodotto.all() else 'NO')
print('P2 G50561 promosso:', g.promosso, g.utilizzabili); print('P3 longterm_O promosso:', l.promosso, l.utilizzabili)
print('P4 entrambi:', bool(S.promosso.all()))
c = S[['cad_A', 'cad_B', 'cad_T', 'cad_rel']].sum(); print('P5 cadute A,B,T,rel:', c.tolist())
print('P6 mediana T varianti < controllo:', [(r.set, r.med_T < r.ctrl_T_pf) for r in S.itertuples()])
print('P7 longterm_O max T >= 3,0:', l.max_T >= 3.0, round(l.max_T, 2))
