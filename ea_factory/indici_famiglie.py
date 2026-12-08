#!/usr/bin/env python3
"""EA FACTORY, famiglie nuove su INDICI D1 (08/12/2026). Criteri scritti PRIMA: report/FACTORY_INDICI_CRITERI_2026-12-08.md.
Uso: python3 indici_famiglie.py A|B|C|D|E [--count] [--csv out.csv]   (--count aggiorna trial_counter.json)
Cancelli identici a config/factory.json (stesso modulo del tribunale: soglie lette dal file)."""
import sys, os, json, math, datetime
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fastsim as F
CFG = json.load(open(os.path.join(HERE, 'config', 'factory.json')))['validatore']
CONT = os.path.join(HERE, 'trial_counter.json')
PANIERE = ['Nasdaq100', 'Dow30', 'DAX', 'CAC40', 'Nikkei225', 'HangSeng']
PANIERE_C = ['Nasdaq100', 'Dow30', 'DAX', 'CAC40']
IS, OOS, HO = (2004, 2014), (2015, 2022), (2023, 2026)
COST_PCT, SW_LONG, SW_SHORT = 0.0002, 0.05, 0.02

class Mkt: pass
def carica(nome):
    d = pd.read_csv('/tmp/claude-0/d1/D1_%s.csv' % nome, sep=';', parse_dates=['date']).set_index('date').sort_index()
    d = d[(d.index.year >= 1999)]
    m = Mkt(); m.name = nome; m.d = d; m.O, m.H, m.L, m.C = [d[k].values.astype(float) for k in ('open', 'high', 'low', 'close')]; n = len(d); m.n = n; m.T = d.index
    pc = np.r_[m.C[0], m.C[:-1]]; tr = np.maximum(m.H - m.L, np.maximum(abs(m.H - pc), abs(m.L - pc))); m.ATR = pd.Series(tr).rolling(14).mean().values
    m.bad = (np.abs(m.O - pc) < 1e-9 * m.C) | (m.H <= m.L)
    iw = d.index.isocalendar(); key = (iw.year.values.astype(int) * 100 + iw.week.values.astype(int)); m.wk = key
    m.wk_last = np.r_[key[1:] != key[:-1], True]; m.wk_first = np.r_[True, key[1:] != key[:-1]]
    m.cache = {}; return m
def sma(m, n):
    k = ('sma', n)
    if k not in m.cache: m.cache[k] = pd.Series(m.C).rolling(n).mean().values
    return m.cache[k]
def rvpct(m):
    if 'rv' not in m.cache:
        r = np.log(m.C[1:] / m.C[:-1]); r = np.r_[np.nan, r]; rv = pd.Series(r).rolling(10).std().values
        out = np.full(m.n, np.nan)
        for t in range(262, m.n):
            w = rv[t - 252:t]; out[t] = np.mean(w <= rv[t]) if not np.isnan(rv[t]) else np.nan
        m.cache['rv'] = out
    return m.cache['rv']

def trade(m, k0, side, ent, dist, maxb, sigexit):
    O, H, L, C = m.O, m.H, m.L, m.C; stp = ent - side * dist; k = k0; held = 0; n = m.n
    while k < n:
        held += 1
        if side > 0:
            if k > k0 and O[k] <= stp: return k, O[k]
            if L[k] <= stp: return k, stp
        else:
            if k > k0 and O[k] >= stp: return k, O[k]
            if H[k] >= stp: return k, stp
        if m.wk_last[k] or held >= maxb: return k, C[k]
        if sigexit is not None and sigexit[k] and k + 1 < n: return k + 1, O[k + 1]
        k += 1
    return n - 1, C[n - 1]

def run(m, entries, stop_atr, maxb, sigexit=None):
    """entries: lista ordinata (k0, side, ent|None). ent None = apertura k0. dist = stop_atr x ATR(k0-1). Una posizione per volta."""
    out = []; last = -1
    for k0, side, ent in entries:
        if k0 <= last or k0 < 15 or m.bad[k0] or np.isnan(m.ATR[k0 - 1]) or m.ATR[k0 - 1] <= 0: continue
        e = m.O[k0] if ent is None else ent; dist = stop_atr * m.ATR[k0 - 1]
        ko, px = trade(m, k0, side, e, dist, maxb, sigexit); last = ko
        nights = (m.T[ko] - m.T[k0]).days
        out.append((m.T[k0], m.T[ko], side, e, px, dist, nights, m.name))
    return out

def costR(df, mult=1.0):
    sw = np.where(df.side > 0, SW_LONG, SW_SHORT) * mult
    return (COST_PCT * mult * df.ent) / df.dist + sw * df.nights / 360.0 * df.ent / df.dist

def fin(rows):
    df = pd.DataFrame(rows, columns=['t_in', 't_out', 'side', 'ent', 'ex', 'dist', 'nights', 'mkt'])
    if len(df):
        df['Rl'] = df.side * (df.ex - df.ent) / df.dist; df['cost'] = costR(df); df['R'] = df.Rl - df.cost
    return df

# ---------------- generatori di ingressi per famiglia ----------------
DEF = {'A': dict(n=7, sma=200, volpct=60, stop_atr=3.0), 'B': dict(sma=100, vl=50, vs=70, stop_atr=3.0), 'C': dict(stop_atr=3.0),
       'D': dict(nr=7, stop_atr=1.0), 'E': dict(stop_atr=3.0)}
TUN = {'A': ['n', 'sma', 'volpct', 'stop_atr'], 'B': ['sma', 'vl', 'vs', 'stop_atr'], 'C': ['stop_atr'], 'D': ['nr', 'stop_atr'], 'E': ['stop_atr']}
UNIV = {'A': PANIERE, 'B': PANIERE, 'C': PANIERE_C, 'D': PANIERE, 'E': PANIERE}
MAXB = {'A': 5, 'B': 99, 'C': 99, 'D': 1, 'E': 99}

def elig_bars(fam, m):
    """barre di ingresso possibili (k0) per il controllo casuale"""
    if fam == 'A' or fam == 'D': return np.arange(15, m.n)
    return np.where(m.wk_first)[0]

def entries_A(m, p):
    n = int(p['n']); C = m.C; mn = pd.Series(C).rolling(n).min().values; mx = pd.Series(C).rolling(n).max().values
    s = (C <= mn) & (C > sma(m, int(p['sma']))) & (rvpct(m) >= p['volpct'] / 100.0)
    ent = [(t + 1, 1, None) for t in np.where(s)[0] if t + 1 < m.n]; sx = (C >= mx); return ent, sx
def entries_B(m, p):
    S = sma(m, int(p['sma'])); pc = rvpct(m); C = m.C; ent = []
    for k in np.where(m.wk_first)[0]:
        if k < 1: continue
        c, s, v = C[k - 1], S[k - 1], pc[k - 1]
        if np.isnan(s) or np.isnan(v): continue
        if c > s and v < p['vl'] / 100.0: ent.append((k, 1, None))
        elif c < s and v >= p['vs'] / 100.0: ent.append((k, -1, None))
    return ent, None
def third_fridays(m):
    out = set()
    for (y, mo), g in pd.Series(m.T, index=m.T).groupby([m.T.year, m.T.month]):
        days = pd.date_range('%d-%02d-01' % (y, mo), periods=31, freq='D'); days = days[days.month == mo]
        fr = [x for x in days if x.dayofweek == 4]; tf = fr[2]; iw = tf.isocalendar(); out.add(int(iw[0]) * 100 + int(iw[1]))
    return out
def entries_C(m, p):
    tf = third_fridays(m); ent = [(k, 1, None) for k in np.where(m.wk_first)[0] if m.wk[k] in tf]; return ent, None
def entries_D(m, p):
    nr = int(p['nr']); rg = m.H - m.L; mn = pd.Series(rg).rolling(nr).min().values; ent = []
    for t in np.where(rg <= mn)[0]:
        k = t + 1
        if k >= m.n or np.isnan(m.ATR[t]): continue
        buy = m.H[t] + 0.05 * m.ATR[t]; sell = m.L[t] - 0.05 * m.ATR[t]; bh = m.H[k] >= buy; sh = m.L[k] <= sell
        if m.O[k] >= buy: ent.append((k, 1, m.O[k]))
        elif m.O[k] <= sell: ent.append((k, -1, m.O[k]))
        elif bh and sh: ent.append((k, 1, buy) if abs(m.O[k] - buy) <= abs(m.O[k] - sell) else (k, -1, sell))
        elif bh: ent.append((k, 1, buy))
        elif sh: ent.append((k, -1, sell))
    return ent, None
ENT = {'A': entries_A, 'B': entries_B, 'C': entries_C, 'D': entries_D}

def trades_family(fam, mk, p):
    rows = []
    if fam == 'E':
        # classifica settimanale fra i mercati: peggiore long, migliore short
        wr = {}
        for m in mk.values():
            lastc = {}
            for k in np.where(m.wk_last)[0]: lastc[m.wk[k]] = m.C[k]
            ks = sorted(lastc);
            for a, b in zip(ks[:-1], ks[1:]):
                pass
            m.cache['lastc'] = lastc; m.cache['wks'] = ks
        allw = sorted(set().union(*[set(m.cache['wks']) for m in mk.values()]))
        ent = {nm: [] for nm in mk}
        for i in range(2, len(allw)):
            w = allw[i]; w1, w2 = allw[i - 1], allw[i - 2]; r = {}
            for nm, m in mk.items():
                lc = m.cache['lastc']
                if w1 in lc and w2 in lc: r[nm] = lc[w1] / lc[w2] - 1
            if len(r) < 4: continue
            lo = min(r, key=r.get); hi = max(r, key=r.get)
            for nm, side in ((lo, 1), (hi, -1)):
                m = mk[nm]; ks = np.where((m.wk == w) & m.wk_first)[0]
                if len(ks): ent[nm].append((ks[0], side, None))
        for nm, m in mk.items(): rows += run(m, sorted(ent[nm]), p['stop_atr'], MAXB['E'])
        return fin(rows)
    for m in mk.values():
        ent, sx = ENT[fam](m, p); rows += run(m, ent, p['stop_atr'], MAXB[fam], sx)
    return fin(rows)

def null_replica(fam, mk, p, rng, prob, long_share, sx_cache):
    rows = []
    for nm, m in mk.items():
        el = elig_bars(fam, m); u = el[rng.random(len(el)) < prob[nm]]
        side = np.where(rng.random(len(u)) < long_share, 1, -1); ent = [(int(k), int(s), None) for k, s in zip(u, side)]
        sx = None
        if fam == 'A': sx = m.C >= pd.Series(m.C).rolling(int(p['n'])).max().values
        rows += run(m, ent, p['stop_atr'], MAXB[fam], sx)
    return fin(rows)

def pfper(df, per, col='R'):
    s = df[(df.t_in.dt.year >= per[0]) & (df.t_in.dt.year <= per[1])] if len(df) else df
    return F.pf(s[col].values) if len(s) else np.nan, len(s)

def vicini(fam, p):
    out = []
    for t in TUN[fam]:
        v = p[t]
        for f in (0.6, 0.8, 1.2, 1.4):
            nv = v * f; nv = max(1, int(round(nv))) if isinstance(DEF[fam][t], int) else round(nv, 4)
            if t == 'volpct' or t in ('vl', 'vs'): nv = min(99, nv)
            if nv != v and nv > 0: out.append((t, f, nv))
    return out

def main():
    fam = sys.argv[1]; count = '--count' in sys.argv; csvout = sys.argv[sys.argv.index('--csv') + 1] if '--csv' in sys.argv else None
    p = dict(DEF[fam]); univ = UNIV[fam]; mk = {nm: carica(nm) for nm in univ}
    df = trades_family(fam, mk, p); IS_PF, IS_N = pfper(df, IS); OO_PF, OO_N = pfper(df, OOS); HO_PF, HO_N = pfper(df, HO)
    pool = lambda x: x[(x.t_in.dt.year >= IS[0]) & (x.t_in.dt.year <= OOS[1])]
    P = pool(df); npool = len(P); ap = float((P.groupby(P.t_in.dt.year).R.sum() > 0).mean()) if npool else 0.0
    d2 = df.copy(); d2['R'] = d2.Rl - costR(d2, 2.0); pf2 = F.pf(pool(d2).R.values) if npool else np.nan
    # coerenza fra mercati
    permk = {nm: (F.pf(P[P.mkt == nm].R.values) if (P.mkt == nm).sum() else np.nan, int((P.mkt == nm).sum())) for nm in univ}
    nmk_ok = sum(1 for v in permk.values() if v[0] > 1.0); mk_req = math.ceil(len(univ) / 2)
    # plateau
    vic = vicini(fam, p); res = []
    for t, f, nv in vic:
        q = dict(p); q[t] = nv; dv = trades_family(fam, mk, q); res.append((t, f, nv, F.pf(pool(dv).R.values) if len(pool(dv)) else np.nan))
    plat = float(np.mean([r[3] > 1.0 for r in res])) if res else 1.0
    # controllo casuale
    cont = json.load(open(CONT)) if os.path.exists(CONT) else {'candidati': 0, 'famiglie': {}}; key = 'idx_' + fam; prev = cont['famiglie'].get(key, 0)
    req = min(99.0, CFG['rango_casuale_pattern_min'] + math.log2(1 + prev)); rng = np.random.default_rng(20261208)
    ls = float((df.side > 0).mean()) if len(df) else 1.0
    prob = {}
    for nm, m in mk.items():
        el = elig_bars(fam, m); yy = m.T[el].year; ne = ((yy >= IS[0]) & (yy <= OOS[1])).sum(); nr_ = int(((P.mkt == nm)).sum())
        prob[nm] = min(1.0, nr_ / max(1, ne) * (1.5 if fam in ('A', 'D') else 1.0))
    pfs_is, pfs_oo, nnull = [], [], []
    for _ in range(500):
        r = null_replica(fam, mk, p, rng, prob, ls, None); pfs_is.append(pfper(r, IS)[0]); pfs_oo.append(pfper(r, OOS)[0]); nnull.append(len(r))
    pfs_is, pfs_oo = np.array(pfs_is), np.array(pfs_oo)
    rank = [float(np.nanmean(pfs_is < IS_PF) * 100) if IS_N else 0.0, float(np.nanmean(pfs_oo < OO_PF) * 100) if OOS_N_ok(OO_N) else 0.0]
    hard = fam != 'B'
    G = [('PF IS >= %.2f' % CFG['pf_is_min'], IS_PF >= CFG['pf_is_min'], round(IS_PF, 2)), ('PF OOS >= %.2f' % CFG['pf_oos_min'], OO_PF >= CFG['pf_oos_min'], round(OO_PF, 2)),
         ('operazioni IS+OOS >= %d' % CFG['min_trade'], npool >= CFG['min_trade'], npool), ('anni positivi >= %.0f%%' % (100 * CFG['anni_positivi_min']), ap >= CFG['anni_positivi_min'], round(ap, 2)),
         ('costi x2: PF IS+OOS >= %.2f' % CFG['costi_x2_pf_min'], pf2 >= CFG['costi_x2_pf_min'], round(pf2, 2)),
         ('plateau: vicini PF>1 >= %.0f%% (%d vicini)' % (100 * CFG['plateau_vicini_min'], len(res)), plat >= CFG['plateau_vicini_min'], round(plat, 2)),
         ('ingressi casuali rango >= %.1f in IS e OOS (%s)' % (req, 'CANCELLO DURO' if hard else 'bandiera'), (min(rank) >= req) if hard else True, [round(x) for x in rank]),
         ('coerenza mercati: PF>1 in >= %d di %d' % (mk_req, len(univ)), nmk_ok >= mk_req, nmk_ok)]
    ok = all(g[1] for g in G); esito = 'PROMUOVI' if ok else 'SCARTA'
    flag = (not hard) and min(rank) < 90
    L = ['# Tribunale indici: famiglia %s (%s)' % (fam, datetime.date.today()), '', '**ESITO: %s**' % esito, '', 'Parametri: %s. Paniere: %s. Prova n. %d della famiglia `%s` (rango richiesto %.1f). Rango casuale: IS %.0f / OOS %.0f (media operazioni nulle %.0f).' % (p, univ, prev + 1, key, req, rank[0], rank[1], np.mean(nnull)), '',
         '| Periodo | Operazioni | PF |', '|---|---|---|', '| IS 2004-2014 | %d | %.2f |' % (IS_N, IS_PF), '| OOS 2015-2022 | %d | %.2f |' % (OO_N, OO_PF), '| HO 2023-2026 (non usato per scegliere) | %d | %.2f |' % (HO_N, HO_PF), '', '## Cancelli', '']
    for g in G: L.append('- %s %s -> %s' % ('OK ' if g[1] else '**NO**', g[0], g[2]))
    if flag: L.append('- BANDIERA: sistema di regime con rango casuale < 90.')
    L += ['', '## Per mercato (IS+OOS: PF, n)', ''] + ['- %s: %.2f (%d)' % (nm, v[0], v[1]) for nm, v in permk.items()]
    L += ['', '## Plateau (PF IS+OOS dei vicini)', ''] + ['- %s x%.1f = %s -> PF %.2f' % (t, f, nv, pf_) for t, f, nv, pf_ in res]
    L += ['', 'Lordo di costi: PF IS+OOS %.2f; R medio netto %.4f, costo medio %.4f R.' % (F.pf(pool(df).Rl.values) if npool else float('nan'), P.R.mean() if npool else float('nan'), P.cost.mean() if npool else float('nan'))]
    os.makedirs(os.path.join(HERE, 'verdetti'), exist_ok=True); path = os.path.join(HERE, 'verdetti', 'INDICI_%s_%s.md' % (fam, datetime.date.today())); open(path, 'w').write('\n'.join(L)); print('\n'.join(L)); print('->', path)
    if csvout and len(df):
        t = pd.DataFrame(dict(ts_open=df.t_in, ts_close=df.t_out, symbol=df.mkt, side=np.where(df.side > 0, 'long', 'short'), tag='IDX_' + fam, entry=df.ent, risk_price=df.dist, R_gross=df.Rl, cost_R=df.cost)).sort_values('ts_open'); t.to_csv(csvout, index=False); print('triage csv', csvout, len(t))
    if count:
        cont['candidati'] += 1; cont['famiglie'][key] = prev + 1; json.dump(cont, open(CONT, 'w'), indent=1); print('contatore aggiornato', cont['candidati'])
def OOS_N_ok(n): return n > 0
if __name__ == '__main__': main()
