#!/usr/bin/env python3
"""EA FACTORY, Modulo 3b: simulatore Python veloce che esegue direttamente una specifica JSON con la STESSA logica di Engine.mqh
(segnale su barra chiusa, ingresso all'apertura della barra dopo, SL fisico ATR, stop mobile, TP in R, uscita a tempo, chiusura del venerdi,
rientro su nuovo segnale, attesa dopo l'uscita). Risultati in R (multipli della distanza dello stop) al netto dei costi del mercato.
Uso come libreria: from fastsim import carica_mercato, simula, metriche"""
import json, os, glob, numpy as np, pandas as pd
CACHE = '/tmp/claude-0/eaf_cache'; os.makedirs(CACHE, exist_ok=True)
TFMIN = {'M15': 15, 'M30': 30, 'H1': 60, 'H4': 240, 'D1': 1440}
# registro mercati: costi in % del prezzo per giro (cost_pct), costo assoluto in prezzo (cost_abs), swap % annuo per i long
MERCATI = {
    'XAUUSD': dict(tipo='h1csv', path='/tmp/claude-0/h1/ABTG_H1_XAUUSD.csv', cost_abs=0.35, cost_pct=0.0, swap_long=0.055, periodi=((2004, 2014), (2015, 2022), (2023, 2026))),
    'NASUSD': dict(tipo='m1idx', sym='NASUSD', shift_h=6, cost_abs=0.0, cost_pct=0.0002, swap_long=0.073, periodi=((2011, 2017), (2018, 2022), (2023, 2026))),
    'SPXUSD': dict(tipo='m1idx', sym='SPXUSD', shift_h=6, cost_abs=0.0, cost_pct=0.0002, swap_long=0.073, periodi=((2011, 2017), (2018, 2022), (2023, 2026))),
}

# lotto 1 (01/12): 10 cross forex H1 BCM 2005-26 (costo a giro in prezzo: ~1,5 pip majors, 2 pip JPY, 3 pip GBPJPY; swap non modellato = LIMITE dichiarato)
_FX = {'EURUSD': 0.00015, 'GBPUSD': 0.00018, 'AUDUSD': 0.00018, 'NZDUSD': 0.00020, 'USDCAD': 0.00020, 'USDCHF': 0.00020, 'EURGBP': 0.00020, 'USDJPY': 0.020, 'EURJPY': 0.025, 'GBPJPY': 0.035}
for _s, _c in _FX.items():
    MERCATI['FX_' + _s] = dict(tipo='h1csv', path='/tmp/claude-0/fxh1/ABTG_H1_%s.csv' % _s, cost_abs=_c, cost_pct=0.0, swap_long=0.0, periodi=((2005, 2014), (2015, 2022), (2023, 2026)))
def _d1_registro():
    for f in glob.glob('/tmp/claude-0/d1/D1_*.csv'):
        nome = os.path.basename(f)[3:-4].upper()
        MERCATI.setdefault('D1_' + nome, dict(tipo='d1csv', path=f, cost_abs=0.0, cost_pct=0.0002, swap_long=0.05, periodi=((1990, 2007), (2008, 2016), (2017, 2026))))
_d1_registro()
# campagna FX / materie prime (08/12/2026): FX D1 ricostruito dai H1 (fxcom_prep.py), swap conservativo 1,5% annuo su ENTRAMBI i lati; materie prime D1 Yahoo ripulite
for _s, _c in _FX.items():
    MERCATI['FXD_' + _s] = dict(tipo='d1csv', path='/tmp/claude-0/fxcom/FXD_%s.csv' % _s, cost_abs=_c, cost_pct=0.0, swap_long=0.015, swap_short=0.015, periodi=((2004, 2014), (2015, 2022), (2023, 2026)))
_CMD = {'Rame': 0.0006, 'Petrolio_Brent': 0.00074, 'Petrolio_WTI': 0.00089, 'Gas_naturale': 0.002, 'Gasolio_riscaldamento': 0.001, 'Benzina': 0.001, 'Mais': 0.001, 'Grano': 0.001, 'Soia': 0.001, 'Zucchero': 0.0012}
for _s, _c in _CMD.items():
    MERCATI['CMD_' + _s] = dict(tipo='d1csv', path='/tmp/claude-0/fxcom/CMD_%s.csv' % _s, cost_abs=0.0, cost_pct=_c, swap_long=0.05, swap_short=0.02, periodi=((2004, 2014), (2015, 2022), (2023, 2026)))

def carica_mercato(nome):
    m = MERCATI[nome]; cp = os.path.join(CACHE, nome + '.pkl')
    if os.path.exists(cp): return pd.read_pickle(cp), m
    if m['tipo'] == 'h1csv':
        d = pd.read_csv(m['path'], sep=';'); d['t'] = pd.to_datetime(d['date'], format='%Y.%m.%d %H:%M'); d = d.set_index('t').sort_index()[['open', 'high', 'low', 'close']]
    elif m['tipo'] == 'm1idx':
        parts = []
        for f in sorted(glob.glob('/tmp/idx/%s_M1_*/*.csv' % m['sym'])):
            x = pd.read_csv(f, usecols=['Time', 'Open', 'High', 'Low', 'Close']); x['t'] = pd.to_datetime(x.Time, format='%Y.%m.%d %H:%M') + pd.Timedelta(hours=m['shift_h'])
            x = x.set_index('t').resample('1h').agg({'Open': 'first', 'High': 'max', 'Low': 'min', 'Close': 'last'}).dropna(); x.columns = ['open', 'high', 'low', 'close']; parts.append(x)
        d = pd.concat(parts); d = d[~d.index.duplicated()].sort_index()
    else:
        d = pd.read_csv(m['path'], sep=';'); d['t'] = pd.to_datetime(d['date']); d = d.set_index('t').sort_index()[['open', 'high', 'low', 'close']]
    d.to_pickle(cp); return d, m

def barre(d, tf, tipo='h1'):
    if tf == 'D1' and tipo != 'h1': r = d
    elif tf == 'H1': r = d
    else: r = d.resample('%dmin' % TFMIN[tf], origin='start_day').agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
    return r[r.high > r.low]

def _ema(c, n): return pd.Series(c).ewm(span=n, adjust=False).mean().values
def _rsi(c, n):
    s = pd.Series(c); d = s.diff(); up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return (100 - 100 / (1 + up / dn.replace(0, np.nan))).values

def segnali(spec, r, d1=None, ov=None):
    """vettore sig[i] in {+1,-1,0} calcolato sulla barra i CHIUSA; ov = sovrascrive i parametri liberi (dict 'entry.n' ...)"""
    ov = ov or {}; e = spec['entry']; g = lambda k, dflt: ov.get('entry.' + k, e.get(k, dflt))
    O, H, L, C = [r[k].values for k in ('open', 'high', 'low', 'close')]; n = len(C); sig = np.zeros(n, int)
    if e['type'] == 'donchian':
        N = int(g('n', 20)); hh = pd.Series(H).rolling(N).max().shift(1).values; ll = pd.Series(L).rolling(N).min().shift(1).values
        sig[C > hh] = 1; sig[C < ll] = -1
    elif e['type'] == 'rsi':
        v = _rsi(C, int(g('n', 2))); sig[v < g('p1', 10)] = 1; sig[v > g('p2', 90)] = -1
    elif e['type'] == 'ibs':
        v = (C - L) / np.where(H > L, H - L, np.nan); sig[v < g('p1', 0.2)] = 1; sig[v > g('p2', 1.1)] = -1
    elif e['type'] == 'zscore':   # reversione: z della chiusura rispetto a media e dev. std. di N barre
        N = int(g('n', 20)); zz = float(g('z', 2.0)); mu = pd.Series(C).rolling(N).mean(); sdv = pd.Series(C).rolling(N).std(ddof=0); zv = ((pd.Series(C) - mu) / sdv).values
        sig[zv < -zz] = 1; sig[zv > zz] = -1
    elif e['type'] == 'thrust':   # spinta: variazione chiusura-chiusura > k ATR(14) precedente; mode +1 continuazione, -1 inversione
        k = float(g('k', 1.2)); mode = int(g('mode', 1)); pc = np.r_[C[0], C[:-1]]; tr = np.maximum(H - L, np.maximum(abs(H - pc), abs(L - pc))); A = pd.Series(tr).rolling(14).mean().shift(1).values
        dC = C - pc; up = dC > k * A; dn = dC < -k * A; sig[up] = mode; sig[dn] = -mode
    sd = spec.get('sides', {'long': True, 'short': False}); 
    if not sd.get('long', True): sig[sig > 0] = 0
    if not sd.get('short', False): sig[sig < 0] = 0
    for k, f in enumerate(spec.get('filters', [])):
        pre = 'filters.f%d.' % k; per = int(ov.get(pre + 'period', f.get('period', 0)))
        if f['type'] == 'trend_ema':
            ft = f.get('tf', 'D1')
            if ft == spec['main']['tf'] or d1 is None: ema = _ema(C, per); cl = C
            else:   # EMA del timeframe del filtro, solo barre completate (shift 1 sul giorno)
                dd = d1; em = pd.Series(_ema(dd.close.values, per), index=dd.index); cc = dd.close
                idx = r.index.normalize(); pos = dd.index.searchsorted(idx, side='left') - 1; ok = pos >= 0   # FIX 01/12: giorno PRECEDENTE (prima usava la chiusura D1 dello stesso giorno = lookahead); pos = np.clip(pos, 0, len(dd) - 1)
                ema = np.where(ok, em.values[pos], np.nan); cl = np.where(ok, cc.values[pos], np.nan)
            sig[(sig > 0) & ~(cl > ema)] = 0; sig[(sig < 0) & ~(cl < ema)] = 0
        elif f['type'] == 'hour':   # maschera bit 0..23 = ore server ammesse della barra di ENTRATA (barra successiva a quella del segnale)
            mask = int(ov.get(pre + 'p1', f.get('p1', 16777215))); he = np.roll(r.index.hour.values, -1)
            ok = ((mask >> he) & 1) == 1; sig[~ok] = 0
        elif f['type'] == 'er':   # regime: rapporto di efficienza di Kaufman su 'period' barre <= p1 (mercato non direzionale)
            per2 = per or 20; net = pd.Series(C).diff(per2).abs(); path = pd.Series(C).diff().abs().rolling(per2).sum(); er = (net / path).values
            ok = er <= float(ov.get(pre + 'p1', f.get('p1', 0.3))); sig[~ok] = 0
        elif f['type'] == 'dow':
            mask = int(ov.get(pre + 'p1', f.get('p1', 62))); dw = ((r.index.dayofweek.values + 1) % 7)   # 0 = domenica come MQL5
            ok = ((mask >> dw) & 1) == 1; sig[~ok] = 0
        elif f['type'] == 'volrel':
            pc = np.r_[C[0], C[:-1]]; tr = np.maximum(H - L, np.maximum(abs(H - pc), abs(L - pc))); a = pd.Series(tr).rolling(per or 14).mean(); m = a.shift(1).rolling(int(f.get('lookback', 50))).mean()
            ratio = (a / m).values; ok = (ratio >= f.get('p1', 0.8)) & (ratio <= f.get('p2', 2.0)); sig[~ok] = 0
        elif f['type'] == 'compression' and d1 is not None:
            rg = (d1.high - d1.low); pcc = d1.close.shift(1); trd = pd.concat([rg, (d1.high - pcc).abs(), (d1.low - pcc).abs()], axis=1).max(axis=1); a = trd.rolling(14).mean()
            okd = (rg < float(ov.get(pre + 'p1', f.get('p1', 0.8))) * a); idx = r.index.normalize(); pos = d1.index.searchsorted(idx, side='left') - 1; pos = np.clip(pos, 0, len(d1) - 1)
            sig[~okd.values[pos]] = 0
    return sig

def simula(spec, d, m, ov=None, rand=None, periodo=None):
    """ritorna DataFrame operazioni: t_in, t_out, R (netto), side. rand = (rng, frequenza) per il controllo casuale (stessi filtri e uscite)"""
    ov = ov or {}; mn = spec['main']; tf = mn['tf']; x = spec['exit']; sh = spec.get('shield', {})
    r = barre(d, tf, 'h1' if m['tipo'] != 'd1csv' else 'd1')
    d1 = barre(d, 'D1', 'h1' if m['tipo'] != 'd1csv' else 'd1') if tf != 'D1' else r
    O, H, L, C = [r[k].values for k in ('open', 'high', 'low', 'close')]; T = r.index; n = len(C)
    ap = int(mn.get('atr_period', 14)); pc = np.r_[C[0], C[:-1]]; tr = np.maximum(H - L, np.maximum(abs(H - pc), abs(L - pc))); ATR = pd.Series(tr).rolling(ap).mean().values
    sig = segnali(spec, r, d1, ov)
    if rand is not None:   # controllo casuale: stessi filtri, stesse uscite, ingressi a caso (lato a caso dove permesso)
        rng, p = rand
        spL = json.loads(json.dumps(spec)); spL['entry'] = {'type': 'ibs', 'p1': 2.0, 'p2': 9.0}; spS = json.loads(json.dumps(spec)); spS['entry'] = {'type': 'ibs', 'p1': -1.0, 'p2': -0.5}
        aL = segnali(spL, r, d1, ov) > 0; aS = segnali(spS, r, d1, ov) < 0; u = rng.random(n) < p; side = np.where(aL & aS, np.where(rng.random(n) < 0.5, 1, -1), np.where(aL, 1, np.where(aS, -1, 0)))
        sig = np.where(u, side, 0)
    stop_atr = ov.get('exit.stop_atr', x['stop_atr']); trail = ov.get('exit.trail_atr', x.get('trail_atr', 0.0)); tpR = ov.get('exit.tp_r', x.get('tp_r', 0.0)); tb = int(ov.get('exit.time_bars', x.get('time_bars', 0)))
    wait = spec.get('wait_after_exit', True); reent = spec.get('reentry', 0); frh = sh.get('friday_close_hr', -1)
    long_only = not spec.get('sides', {}).get('short', False)
    out = []; pos = 0; hadpos = -10; block = False; k0 = max(ap + 2, int(spec['entry'].get('n', 0)) + 2, 3)
    wd = T.dayofweek.values; hr = T.hour.values
    for k in range(k0, n):
        closed_open = False
        if pos != 0:
            fr = (frh >= 0 and wd[k] == 4 and hr[k] >= frh); te = (tb > 0 and k - kin >= tb)
            if fr or te:
                px = O[k]; out.append((T[kin], T[k], pos * (px - ent) / dist, pos, ent, dist, T[k] - T[kin])); pos = 0; hadpos = k; closed_open = True
                if fr and reent == 1: block = True
        if pos == 0:
            s = sig[k - 1]; fri_block = (frh >= 0 and wd[k] == 4 and hr[k] >= frh)
            if block and s == 0: block = False
            ok_wait = (hadpos <= k - 2) if wait else True
            if s != 0 and not block and not fri_block and ok_wait and not np.isnan(ATR[k - 1]) and ATR[k - 1] > 0:
                pos = int(s); ent = O[k]; dist = stop_atr * ATR[k - 1]; stp = ent - pos * dist; tp = ent + pos * tpR * dist if tpR > 0 else None; kin = k; ext = ent
        if pos != 0:
            hadpos = k
            if (pos > 0 and L[k] <= stp) or (pos < 0 and H[k] >= stp):
                px = min(O[k], stp) if pos > 0 else max(O[k], stp); out.append((T[kin], T[k], pos * (px - ent) / dist, pos, ent, dist, T[k] - T[kin])); pos = 0; continue
            if tp is not None and ((pos > 0 and H[k] >= tp) or (pos < 0 and L[k] <= tp)):
                out.append((T[kin], T[k], pos * (tp - ent) / dist, pos, ent, dist, T[k] - T[kin])); pos = 0; continue
            if trail > 0:
                ext = max(ext, H[k]) if pos > 0 else min(ext, L[k]); ns = ext - pos * trail * ATR[k]
                stp = max(stp, ns) if pos > 0 else min(stp, ns)
    df = pd.DataFrame(out, columns=['t_in', 't_out', 'Rlordo', 'side', 'ent', 'dist', 'dur'])
    if len(df):
        giorni = df.dur.dt.total_seconds() / 86400.0
        costo = (m['cost_abs'] + m['cost_pct'] * df.ent) / df.dist; sw = np.where(df.side > 0, m['swap_long'], m.get('swap_short', 0.0)) / 360.0 * giorni * df.ent / df.dist
        df['R'] = df.Rlordo - costo - sw; df['costo_R'] = costo + sw
    return df

def pf(a):
    a = np.asarray(a); w = a[a > 0].sum(); l = -a[a < 0].sum(); return w / l if l > 0 else np.nan
def metriche(df, a, b, col='R'):
    s = df[(df.t_in.dt.year >= a) & (df.t_in.dt.year <= b)] if len(df) else df
    if len(s) == 0: return dict(n=0, pf=np.nan, Rtot=0.0, anni_pos=np.nan)
    ya = s.groupby(s.t_in.dt.year)[col].sum(); return dict(n=len(s), pf=pf(s[col].values), Rtot=float(s[col].sum()), anni_pos=float((ya > 0).mean()))
