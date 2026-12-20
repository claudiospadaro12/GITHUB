#!/usr/bin/env python3
"""Analisi della prova Easy Trend v1.01 su 4 mercati (GBPUSD, USDJPY, EURGBP, EURCAD) con l'ipotesi congelata L
(niente ingressi alle ore server 9 e 10). Criteri e previsioni: report/EASYTREND_TRIAGE_E_MERCATI_CRITERI_2026-12-20.md.
Uso: python3 -I easytrend_mercati_analisi.py <cartella_estratta> <out_csv_trade> """
import sys, re, glob, os, math, random, datetime as dt
import pandas as pd, numpy as np
def load(f):
    b = open(f, 'rb').read(); t = b.decode('utf-16') if b[:2] == b'\xff\xfe' else b.decode('utf-8', 'ignore')
    t = re.sub(r'<[^>]+>', '|', t); t = re.sub(r'\s+', ' ', t); return re.sub(r'(\| ?)+', '|', t)
def num(s): return float(s.replace(' ', '').replace('\u00a0', ''))
def g(t, k):
    m = re.search(re.escape(k) + r':\|([^|]+)\|', t); return m.group(1) if m else None
folder, out = sys.argv[1:3]
rows = []; meta = {}
for f in sorted(glob.glob(os.path.join(folder, 'ETMERC_ET101_S0_*_*_2*.htm'))):
    m = re.search(r'S0_([A-Z]+)_(IS|OOS|HO)_', os.path.basename(f)); sym, per = m.groups()
    t = load(f); meta[(sym, per)] = dict(q=g(t, 'Qualità dello Storico'), n=int(g(t, 'Numero di Operazioni di Trading Totali')), pf=g(t, 'Fattore di Profitto'),
                                         net=num(g(t, 'Profitto Totale Netto')), bars=g(t, 'Barre'), dd=g(t, 'Equità Drawdown Massima'))
    j = t.find('Affari|'); dtx = t[j:]; bal = 80000.0; cur = None
    for p in re.split(r'\|(?=\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d\|\d+\|' + sym + ')', dtx)[1:]:
        c = p.split('|'); tm, dl, sy, ty, di, vol, px, od, co, sw, pr, ba = c[:12]
        T = dt.datetime.strptime(tm, '%Y.%m.%d %H:%M:%S')
        if di == 'in': cur = dict(t0=T, side='long' if ty == 'buy' else 'short', co=num(co), bal=bal)
        elif cur:
            cost = cur['co'] + num(co) + num(sw); gross = num(pr); risk = 0.01 * cur['bal']; bal = num(ba)
            rows.append(dict(sym=sym, per=per, ts_open=cur['t0'], ts_close=T, side=cur['side'], R_gross=gross / risk, cost_R=-cost / risk)); cur = None
df = pd.DataFrame(rows); df['R'] = df.R_gross - df.cost_R; df['hour'] = df.ts_open.dt.hour
df.to_csv(out, index=False)
def pf(x): 
    gp = x[x > 0].sum(); gl = -x[x < 0].sum(); return gp / gl if gl > 0 else float('nan')
def wil(w, n, z=1.96):
    if n == 0: return (0, 0)
    p = w / n; d = 1 + z * z / n; c = p + z * z / (2 * n); a = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return ((c - a) / d, (c + a) / d)
def yrs(d): 
    s = d.groupby(d.ts_close.dt.year).R.sum(); return int((s > 0).sum()), len(s)
SK = (9, 10)
print('=== PER MERCATO E PERIODO (report del tester) ===')
for (s, p), m in sorted(meta.items(), key=lambda kv: (kv[0][0], ['IS', 'OOS', 'HO'].index(kv[0][1]))):
    d = df[(df.sym == s) & (df.per == p)]
    print(f"{s:7s} {p:3s} q={m['q']:>4s} barre={m['bars']:>6s} n={m['n']:4d} PFrep={m['pf']:>5s} net={m['net']:>10.2f} dd={m['dd']}  | R-PF={pf(d.R):.2f} primo={d.ts_open.min().date()} ultimo={d.ts_close.max().date()}")
print('\n=== DEFAULT PER MERCATO (IS+OOS 18 anni; tutti i periodi) ===')
res = {}
for s in ['GBPUSD', 'USDJPY', 'EURGBP', 'EURCAD']:
    d = df[df.sym == s]; io = d[d.per.isin(['IS', 'OOS'])]; w = int((io.R > 0).sum()); lo, hi = wil(w, len(io))
    pis = pf(d[d.per == 'IS'].R); poos = pf(d[d.per == 'OOS'].R); pho = pf(d[d.per == 'HO'].R)
    ypos, ny = yrs(io); x2 = pf(d.R - d.cost_R)  # costi (commissioni+swap) raddoppiati
    qual = meta[(s, 'IS')]['q']
    res[s] = dict(n_io=len(io), pis=pis, poos=poos, pho=pho)
    g1 = pis >= 1.20 and poos >= 1.20
    print(f"{s:7s} n_IS+OOS={len(io):4d} PF IS {pis:.2f} / OOS {poos:.2f} / HO {pho:.2f} | win {100*w/len(io):.1f}% Wilson[{100*lo:.0f}-{100*hi:.0f}] anni+ {ypos}/{ny} | PF IS+OOS {pf(io.R):.2f} | x2 costi PF {x2:.2f} | G1 {'PASS' if g1 else 'no'} G2 {'PASS' if ypos/ny>=0.6 else 'no'} G3 {'PASS' if x2>=1 else 'no'} G6 {'falsificato' if hi<0.70 else 'non falsificato'} qual={qual}")
allio = df[df.per.isin(['IS', 'OOS'])]; w = int((allio.R > 0).sum())
print(f"AGGREGATO default: n_IS+OOS={len(allio)} PF IS+OOS {pf(allio.R):.2f} (IS {pf(df[df.per=='IS'].R):.2f}, OOS {pf(df[df.per=='OOS'].R):.2f}, HO {pf(df[df.per=='HO'].R):.2f}) win {100*w/len(allio):.1f}% ; tutti i periodi n={len(df)} PF {pf(df.R):.2f}")
print('\n=== IPOTESI L: niente ingressi alle ore server 9 e 10 ===')
def lever(d, label):
    a = pf(d.R); sk = d[d.hour.isin(SK)]; ke = d[~d.hour.isin(SK)]; return a, pf(ke.R), pf(sk.R), len(sk), len(ke)
c1 = {}
for s in ['GBPUSD', 'USDJPY', 'EURGBP', 'EURCAD']:
    for lab, dd in (('tutti i periodi', df[df.sym == s]), ('IS+OOS', df[(df.sym == s) & df.per.isin(['IS', 'OOS'])])):
        a, ke, sk, nsk, nke = lever(dd, lab)
        ok = (ke >= a + 0.05) and (sk < 1.0) and (nsk >= 15)
        if lab == 'tutti i periodi': c1[s] = ok
        print(f"{s:7s} {lab:15s}: PF tutte {a:.2f} (n={len(dd)}) senza 9-10 {ke:.2f} (n={nke}) solo 9-10 {sk:.2f} (n={nsk}) -> C1 {'SI' if ok else 'no'}")
    for per in ('IS', 'OOS', 'HO'):
        a, ke, sk, nsk, nke = lever(df[(df.sym == s) & (df.per == per)], per)
        print(f"          {per:3s}: tutte {a:.2f} senza {ke:.2f} solo 9-10 {sk:.2f} (n {nsk})")
print('C1 per mercato (tutti i periodi):', c1, '=> mercati con C1:', sum(c1.values()), 'su 4')
# aggregato: tutti i periodi pooled e IS+OOS
for lab, dd in (('tutti i periodi', df), ('IS+OOS', allio)):
    a, ke, sk, nsk, nke = lever(dd, lab); print(f"AGGREGATO {lab}: PF tutte {a:.3f} (n={len(dd)}) senza 9-10 {ke:.3f} (n={nke}) solo 9-10 {sk:.3f} (n={nsk}); miglioramento {ke-a:+.3f}")
# rango contro coppie casuali
random.seed(20261220)
for lab, dd in (('tutti i periodi', df), ('IS+OOS', allio)):
    cnt = dd.groupby('hour').size(); hrs = [h for h in cnt.index if cnt[h] >= 8]
    a = pf(dd.R); imp_real = pf(dd[~dd.hour.isin(SK)].R) - a
    pairs = [(x, y) for i, x in enumerate(hrs) for y in hrs[i + 1:]]
    imps = []
    for _ in range(2000):
        x, y = random.choice(pairs); imps.append(pf(dd[~dd.hour.isin((x, y))].R) - a)
    imps = np.array(imps); rank = 100 * (imps < imp_real).mean(); ge = 100 * (imps >= imp_real).mean()
    print(f"RANGO {lab}: ore con >=8 op {hrs} ({len(pairs)} coppie); miglioramento reale {imp_real:+.3f}; mediana casuale {np.median(imps):+.3f}, p90 {np.percentile(imps,90):+.3f}; rango {rank:.1f}% (coppie casuali uguali o migliori {ge:.1f}%)")
print('\nOre di ingresso, aggregato (n, PF):')
for h, x in df.groupby('hour'): print(f"  ora {h:2d}: n={len(x):4d} PF {pf(x.R):.2f} R medio {x.R.mean():+.3f}")
