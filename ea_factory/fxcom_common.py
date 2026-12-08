import json, math, os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); CFG = json.load(open(os.path.join(HERE, 'config', 'factory.json')))['validatore']; CONT = os.path.join(HERE, 'trial_counter.json')
PER = ((2004, 2014), (2015, 2022), (2023, 2026))
COST = {'Argento': 0.00081, 'Oro': 0.0002, 'Rame': 0.0006, 'Platino': 0.0008, 'Palladio': 0.0015, 'Petrolio_Brent': 0.00074, 'Petrolio_WTI': 0.00089, 'Gas_naturale': 0.002, 'Gasolio_riscaldamento': 0.001, 'Benzina': 0.001, 'Mais': 0.001, 'Grano': 0.001, 'Soia': 0.001, 'Zucchero': 0.0012, 'Caffe': 0.0012, 'Cacao': 0.0012, 'Cotone': 0.0012}
SW_L, SW_S = 0.05, 0.02
def pf(a):
    a = np.asarray(a, float); w = a[a > 0].sum(); l = -a[a < 0].sum(); return w / l if l > 0 else (np.inf if w > 0 else np.nan)
def met(df, a, b, col='ret'):
    s = df[(df.t_in.dt.year >= a) & (df.t_in.dt.year <= b)]
    if len(s) == 0: return dict(n=0, pf=np.nan, tot=0.0, ap=np.nan)
    ya = s.groupby(s.t_in.dt.year)[col].sum(); return dict(n=len(s), pf=pf(s[col].values), tot=float(s[col].sum()), ap=float((ya > 0).mean()))
def pool(df): return df[(df.t_in.dt.year >= PER[0][0]) & (df.t_in.dt.year <= PER[1][1])]
def rank_req(fam):
    c = json.load(open(CONT)) if os.path.exists(CONT) else {'candidati': 0, 'famiglie': {}}; prev = c['famiglie'].get(fam, 0); return c, prev, min(99.0, CFG['rango_casuale_pattern_min'] + math.log2(1 + prev))
def bump(c, fam, k=1):
    c['candidati'] += k; c['famiglie'][fam] = c['famiglie'].get(fam, 0) + k; json.dump(c, open(CONT, 'w'), indent=1)
