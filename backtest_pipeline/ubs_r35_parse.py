#!/usr/bin/env python3
"""Parser di R35 (A/B/C): varianti nostre dei set oro utilizzabili di R34A.
Uso: python3 backtest_pipeline/ubs_r35_parse.py <cartella_estratta_con_slash_finale> <A|B|C> [data]
  - legge i report .htm UTF-16 delle cartelle UBSR35<tag>_<job>_M<mod>_100000_<anno>/*/report/*.htm
  - controlli A e B = valori di R34A (report/UBS_NOTTE/RISULTATI_R34A_2026-12-07.csv); controllo T = passata S<n>V0T (riproduzione)
  - cancelli scritti prima (report/UBS_R35_CRITERI_2026-12-07.md): controllo T riprodotto (op +-3%, PF +-0,03); variante utilizzabile = PF A e B >= 1,15 (>= 30 op),
    T PF >= 1,15 (>= 15 op D1 / >= 30 H1) e T >= 0,75 x PF T del controllo; set promosso se >= 4/6 varianti utilizzabili.
  Scrive report/UBS_NOTTE/RISULTATI_R35<tag>_<data>.csv e stampa tabella, verdetti e le previsioni P1-P9 verificabili."""
import glob, re, sys, os, statistics
import pandas as pd
B = sys.argv[1]; TAG = sys.argv[2]; DATA = sys.argv[3] if len(sys.argv) > 3 else '2026-12-08'
assert TAG in ('A', 'B', 'C')
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
J = pd.read_csv('report/UBS_NOTTE/JOBS_R35%s.csv' % TAG, sep=';')
R34 = pd.read_csv('report/UBS_NOTTE/RISULTATI_R34A_2026-12-07.csv', sep=';').set_index('set')
def num(x): return float(x.replace(' ', '').replace('\xa0', '').replace('%', ''))
rows = []
for r in J.itertuples():
    m = re.match(r'S(\d+)V(\d)([ABT])$', r.job); sid, v, w = int(m.group(1)), int(m.group(2)), m.group(3)
    h = glob.glob(B + 'UBSR35%s_%s_*/*/report/*.htm' % (TAG, r.job))
    d = dict(job=r.job, sid=sid, v=v, w=w, set=r.file.replace('.set', ''), tf=r.tf, ok=0)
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
D = pd.DataFrame(rows)
print('passate valide: %d / %d' % (int(D.ok.sum()), len(D)))
if D.ok.sum() == 0: sys.exit('nessun report trovato: controlla la cartella e il tag')
out = []; set_rows = []
for sid, gs in D.groupby('sid', sort=True):
    nm = gs.iloc[0]['set']; tf = gs.iloc[0]['tf']; c = R34.loc[nm]
    ct = gs[(gs.v == 0) & (gs.w == 'T')]
    ct_pf = float(ct.pf.iloc[0]) if len(ct) and ct.ok.iloc[0] else float('nan'); ct_op = int(ct.op.iloc[0]) if len(ct) and ct.ok.iloc[0] else -1
    rep = (ct_op > 0 and abs(ct_op - c.T_op) <= 0.03 * c.T_op and abs(ct_pf - c.T_pf) <= 0.03)
    tmin = 15 if tf == 'D1' else 30
    ut = 0; mancanti = 0; cadute = {'A': 0, 'B': 0, 'T': 0, 'rel': 0}; Tp = []
    for v in range(1, 7):
        g = {w: gs[(gs.v == v) & (gs.w == w)] for w in 'ABT'}
        if any(len(x) == 0 or not x.ok.iloc[0] for x in g.values()): mancanti += 1; out.append(dict(set=nm, v=v, esito='mancante')); continue
        a, b, t = g['A'].iloc[0], g['B'].iloc[0], g['T'].iloc[0]
        okA = a.pf >= 1.15 and a.op >= 30; okB = b.pf >= 1.15 and b.op >= 30; okT = t.pf >= 1.15 and t.op >= tmin; okR = (t.pf >= 0.75 * ct_pf) if ct_pf == ct_pf else True
        u = okA and okB and okT and okR; ut += u; Tp.append(t.pf)
        for k, okk in (('A', okA), ('B', okB), ('T', okT), ('rel', okR)): cadute[k] += (not okk)
        out.append(dict(set=nm, v=v, A_pf=a.pf, A_op=a.op, B_pf=b.pf, B_op=b.op, T_pf=t.pf, T_op=t.op, T_dd=t.dd, qual_T=t.qual, esito='UTILIZZABILE' if u else 'no (' + ','.join(k for k, okk in (('A', okA), ('B', okB), ('T', okT), ('rel', okR)) if not okk) + ')'))
    set_rows.append(dict(sid=sid, set=nm, tf=tf, ctrl_T_pf=ct_pf, ctrl_T_op=ct_op, rif_T_pf=c.T_pf, rif_T_op=c.T_op, riprodotto=rep, utilizzabili=ut, mancanti=mancanti,
                         promosso=(ut >= 4 and mancanti == 0), mediana_T_varianti=(statistics.median(Tp) if Tp else float('nan')), cadute_A=cadute['A'], cadute_B=cadute['B'], cadute_T=cadute['T'], cadute_rel=cadute['rel']))
O = pd.DataFrame(out); S = pd.DataFrame(set_rows)
f = 'report/UBS_NOTTE/RISULTATI_R35%s_%s.csv' % (TAG, DATA); O.to_csv(f, sep=';', index=False); S.to_csv(f.replace('.csv', '_SET.csv'), sep=';', index=False)
pd.set_option('display.width', 250)
print('\n== Per set (controllo T riprodotto? varianti utilizzabili su 6) =='); print(S.round(2).to_string(index=False))
print('\n== Varianti =='); print(O.round(2).to_string(index=False))
print('\n== Previsioni verificabili (R35 criteri) ==')
print('P1 controllo T riprodotto per tutti i set della riga:', 'SI' if S.riprodotto.all() else 'NO (%s)' % ', '.join(S[~S.riprodotto].set))
for nm_, p in (('ndre_h', 'P2'), ('kp_goldreaper_8006', 'P3'), ('kp_goldnew_a', 'P4'), ('liveport_d', 'P5')):
    x = S[S.set.str.contains(nm_)]
    if len(x): print('%s %s promosso (>=4/6): %s (%d/6)' % (p, nm_, 'SI' if x.promosso.iloc[0] else 'NO', x.utilizzabili.iloc[0]))
print('P6 (su questa riga) set promossi: %d su %d' % (int(S.promosso.sum()), len(S)))
tot_c = S[['cadute_A', 'cadute_B', 'cadute_T', 'cadute_rel']].sum(); print('P7 cadute per vincolo (A, B, T, relativo T):', tot_c.tolist(), '-> il blocco B e il piu frequente:', 'SI' if tot_c['cadute_B'] == tot_c.max() and tot_c['cadute_B'] > 0 else 'NO')
print('P8 PF T mediano delle varianti sotto il controllo (per set):', [('%s: %s' % (r.set, 'SI' if r.mediana_T_varianti < r.ctrl_T_pf else 'NO')) for r in S.itertuples()])
print('P9 almeno un set con 6/6 varianti utilizzabili:', 'SI' if (S.utilizzabili == 6).any() else 'NO')
print('\nScritto:', f, 'e', f.replace('.csv', '_SET.csv'))
