#!/usr/bin/env python3
"""EA FACTORY, Modulo 4 (v0): tribunale. Legge i report .htm del tester MT5 (UTF-16, italiano) e calcola metriche per periodo,
parita fra due EA e verdetto con i cancelli di config/factory.json. Cancelli NON ancora implementati (dichiarato): plateau dei vicini
(servono passate vicine) e controllo ingressi casuali (serve il prezzo): il verdetto lo dice esplicitamente.
Uso: python3 validator.py parita <cartella_report> <prefisso_A> <prefisso_B>   |   python3 validator.py verdetto <report_IS> <report_OOS> [report_HO] [costo_extra_per_lotto]"""
import re, sys, json, os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, 'config', 'factory.json')))['validatore']

def leggi(p):
    b = open(p, 'rb').read()
    return b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')

def num(x):
    x = x.replace('\xa0', '').replace(' ', '')
    try: return float(x)
    except Exception: return np.nan

def deals(p):
    t = leggi(p)
    rows = [re.findall(r'<td[^>]*>([^<]*)</td>', r) for r in re.findall(r'<tr[^>]*>(.*?)</tr>', t, flags=re.S)]
    d = [r for r in rows if len(r) >= 12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d', r[0]) and r[3] in ('buy', 'sell') and r[4] in ('in', 'out')]
    return [(pd.Timestamp(r[0].replace('.', '-', 2)), r[3], r[4], num(r[5]), num(r[6]), num(r[8]), num(r[9]), num(r[10])) for r in d]

def trades(p):
    ap = {'buy': [], 'sell': []}; out = []
    for ts, tp, dr, vol, px, com, sw, pr in deals(p):
        if dr == 'in': ap[tp].append((ts, vol, px, com)); continue
        lato = 'sell' if tp == 'buy' else 'buy'          # il deal di uscita ha il tipo opposto
        if not ap[lato]: continue
        a = ap[lato].pop(0)
        out.append(dict(apre=a[0], chiude=ts, lato='long' if lato == 'buy' else 'short', vol=a[1], px_in=a[2], px_out=px, netto=pr + com + a[3] + sw, lordo=pr, comm=com + a[3], swap=sw))
    return pd.DataFrame(out)

def ripesa(df, swap_pct=None, costo_pct=0.0):
    """Sostituisce lo swap del tester (spec ODIERNA applicata a prezzi vecchi) con un modello % annuo del nozionale (long: swap_pct, short: 0)
    e aggiunge un costo % del nozionale per giro (spread di simboli custom a spread 0). Nozionale = vol * contratto * prezzo; il contratto e ricavato dai deal."""
    if df is None or len(df) == 0: return df
    d = df.copy(); dif = np.where(d.lato == 'long', d.px_out - d.px_in, d.px_in - d.px_out)
    ok = np.abs(dif * d.vol.values) > 1e-9
    cs = np.nanmedian((d.lordo.values[ok]) / (dif[ok] * d.vol.values[ok])) if ok.any() else 1.0
    giorni = (d.chiude - d.apre).dt.total_seconds() / 86400.0; nozionale = d.vol * cs * d.px_in
    sw = 0.0 if swap_pct is None else np.where(d.lato == 'long', swap_pct / 360.0 * giorni * nozionale, 0.0)
    d['netto'] = d.lordo + d.comm - sw - costo_pct / 100.0 * nozionale
    if swap_pct is None: d['netto'] = d.lordo + d.comm + d.swap - costo_pct / 100.0 * nozionale
    return d

def metriche(df, costo_extra=0.0):
    if df is None or len(df) == 0: return dict(n=0)
    x = df.netto.values - costo_extra * df.vol.values
    w = x[x > 0].sum(); l = -x[x < 0].sum()
    anni = df.groupby(df.chiude.dt.year).netto.sum()
    cum = np.cumsum(x); dd = (np.maximum.accumulate(np.r_[0, cum])[1:] - cum).max()
    return dict(n=len(df), pf=(w / l if l > 0 else np.inf), netto=float(x.sum()), anni_pos=float((anni > 0).mean()), dd=float(dd))

def qualita(p):
    """Qualita dello storico dichiarata dal report (0-100; 'ticks reali' = 100). Sotto 90% il verdetto e NON GIUDICABILE."""
    tx = re.sub(r'<[^>]+>', '|', leggi(p)); tx = re.sub(r'\|[\s|]*\|', '|', tx)
    m = re.search(r'Qualit[^|]*Storico:\|([^|]+)\|', tx)
    if not m: return np.nan
    if 'tick' in m.group(1).lower(): return 100.0
    n = re.search(r'(\d+)', m.group(1)); return float(n.group(1)) if n else np.nan

def parita(cart, A, B):
    righe = []
    for per in ('IS', 'OOS', 'HO'):
        fa = [f for f in os.listdir(cart) if f.startswith(A + '_' + per) and f.endswith('.htm')]
        fb = [f for f in os.listdir(cart) if f.startswith(B + '_' + per) and f.endswith('.htm')]
        if not fa or not fb: righe.append((per, 'MANCA')); continue
        ta, tb = trades(os.path.join(cart, fa[0])), trades(os.path.join(cart, fb[0]))
        ma, mb = metriche(ta), metriche(tb)
        da = set(ta.apre.dt.floor('4h')); db = set(tb.apre.dt.floor('4h'))
        comuni = len(da & db) / max(1, len(da | db))
        dn = abs(ma['n'] - mb['n']) / max(1, ma['n']); dp = abs(ma['pf'] - mb['pf']) / max(1e-9, ma['pf'])
        ok = dn <= 0.05 and dp <= 0.05 and comuni >= 0.90
        righe.append((per, ma['n'], mb['n'], round(ma['pf'], 2), round(mb['pf'], 2), round(comuni * 100), 'PARITA' if ok else 'DIVERSO'))
    return righe

def verdetto(rep_is, rep_oos, rep_ho=None, costo_extra=0.0):
    m = {'IS': metriche(trades(rep_is)), 'OOS': metriche(trades(rep_oos))}
    if rep_ho: m['HO'] = metriche(trades(rep_ho))
    x2 = metriche(pd.concat([trades(rep_is), trades(rep_oos)] + ([trades(rep_ho)] if rep_ho else [])), costo_extra)
    ntot = sum(v['n'] for v in m.values())
    g = []
    g.append(('PF IS >= %.2f' % CFG['pf_is_min'], m['IS'].get('pf', 0) >= CFG['pf_is_min'], round(m['IS'].get('pf', 0), 2)))
    g.append(('PF OOS >= %.2f' % CFG['pf_oos_min'], m['OOS'].get('pf', 0) >= CFG['pf_oos_min'], round(m['OOS'].get('pf', 0), 2)))
    g.append(('operazioni totali >= %d' % CFG['min_trade'], ntot >= CFG['min_trade'], ntot))
    allt = pd.concat([trades(rep_is), trades(rep_oos)] + ([trades(rep_ho)] if rep_ho else []))
    ap = float((allt.groupby(allt.chiude.dt.year).netto.sum() > 0).mean())
    g.append(('anni positivi >= %.0f%%' % (CFG['anni_positivi_min'] * 100), ap >= CFG['anni_positivi_min'], round(ap, 2)))
    g.append(('costi aggiuntivi x1 (costo extra %.1f per lotto): PF >= %.2f' % (costo_extra, CFG['costi_x2_pf_min']), x2.get('pf', 0) >= CFG['costi_x2_pf_min'], round(x2.get('pf', 0), 2)))
    if 'HO' in m: g.append(('hold-out PF >= 1.0 (aperto una volta)', m['HO'].get('pf', 0) >= 1.0, round(m['HO'].get('pf', 0), 2)))
    qs = [qualita(r) for r in (rep_is, rep_oos) + ((rep_ho,) if rep_ho else ())]
    g.append(('qualita storico >= 90%% (IS %s OOS %s)' % (qs[0], qs[1]), all(q >= 90 for q in qs if q == q), qs))
    esito = 'NON GIUDICABILE (qualita dello storico < 90%: il verdetto del tester non vale, giudicare con dati puliti)' if any(q < 90 for q in qs if q == q) else None
    if esito is None: esito = 'PROMUOVI (cancelli implementati superati; plateau e controllo casuale NON ancora verificati)' if all(c[1] for c in g) else 'SCARTA'
    return m, g, esito

if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    if sys.argv[1] == 'parita':
        for r in parita(sys.argv[2], sys.argv[3], sys.argv[4]): print(r)
    elif sys.argv[1] == 'verdetto':
        a = sys.argv[2:]
        ho = a[2] if len(a) > 2 and a[2].endswith('.htm') else None
        ce = float(a[-1]) if re.fullmatch(r'[\d.]+', a[-1]) else 0.0
        m, g, e = verdetto(a[0], a[1], ho, ce)
        for k, v in m.items(): print(k, {kk: (round(vv, 2) if isinstance(vv, float) else vv) for kk, vv in v.items()})
        for c in g: print(('OK  ' if c[1] else 'NO  '), c[0], '->', c[2])
        print('ESITO:', e)
