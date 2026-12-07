#!/usr/bin/env python3
"""FASE 3 - Backtest automatico MT5 (baseline + varianti), estrazione metriche e filtro finale.
Uso:  python 3_backtester.py [--solo-baseline] [--max-varianti N] [--set Nome.set] [--dry-run] [--rifai]
      python 3_backtester.py --selftest      (prova parser e filtri su report finti, senza MT5)
Richiede MT5 chiuso (un solo tester alla volta). Legge config_mt5.json e generated_sets/manifest.json.
Report supportato: HTML del tester (UTF-16 o UTF-8, etichette inglesi/italiane). XML: NON implementato."""
import argparse, bisect, csv, datetime as dt, html.parser, json, math, os, re, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import setlib

HERE = os.path.dirname(os.path.abspath(__file__))
FMT = '%Y.%m.%d %H:%M:%S'


# ---------------------------------------------------------------- parser del report
class _Rows(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.rows, self.cur, self.cell = [], None, None
    def handle_starttag(self, tag, attrs):
        if tag == 'tr': self.cur = []
        elif tag in ('td', 'th') and self.cur is not None: self.cell = []
    def handle_endtag(self, tag):
        if tag in ('td', 'th') and self.cur is not None and self.cell is not None:
            self.cur.append(re.sub(r'\s+', ' ', ''.join(self.cell).replace('\xa0', ' ')).strip()); self.cell = None
        elif tag == 'tr' and self.cur is not None:
            self.rows.append(self.cur); self.cur = None
    def handle_data(self, d):
        if self.cell is not None: self.cell.append(d)


def read_text(path):
    raw = open(path, 'rb').read()
    if raw[:2] in (b'\xff\xfe', b'\xfe\xff'):
        return raw.decode('utf-16')
    for enc in ('utf-8', 'cp1252'):
        try: return raw.decode(enc)
        except UnicodeDecodeError: pass
    return raw.decode('latin-1')


def num(s):
    """'1 234.56', '1,234.56', '1.234,56', '-12.3%' -> float (None se impossibile)."""
    if s is None: return None
    t = re.sub(r'[\s ]', '', s)
    m = re.search(r'-?\d[\d.,]*', t)
    if not m: return None
    t = m.group(0)
    if ',' in t and '.' in t:
        t = t.replace(',', '') if t.rfind('.') > t.rfind(',') else t.replace('.', '').replace(',', '.')
    elif ',' in t:
        t = t.replace(',', '.') if len(t.split(',')[-1]) != 3 else t.replace(',', '')
    try: return float(t)
    except ValueError: return None


LABELS = {   # etichette cercate (minuscolo): chiave -> lista di sottostringhe; le italiane vanno verificate al primo report reale
    'pf': ['profit factor', 'fattore di profitto'],
    'net': ['total net profit', 'profitto netto totale', 'utile netto totale'],
    'trades': ['total trades', 'totale trade', 'totale operazioni', 'trade totali'],
    'sharpe': ['sharpe'],
    'quality': ['history quality', 'qualita', 'qualità'],
    'symbol': ['symbol', 'simbolo'],
    'dd_eq_max': ['equity drawdown maximal', 'drawdown di equity massimo', 'drawdown massimo dell', 'maximal drawdown'],
    'dd_eq_rel': ['equity drawdown relative', 'drawdown relativo'],
}


def parse_report(path):
    t = read_text(path)
    p = _Rows(); p.feed(t)
    rows = p.rows
    info = {}
    for r in rows:
        for i, c in enumerate(r):
            cl = c.lower().rstrip(':').strip()
            if not cl: continue
            for key, subs in LABELS.items():
                if key in info: continue
                if any(cl.startswith(s) for s in subs) and i + 1 < len(r):
                    nxt = next((x for x in r[i + 1:] if x), '')
                    info[key] = nxt
    out = {"pf": num(info.get('pf')), "net": num(info.get('net')),
           "trades": int(num(info.get('trades')) or 0), "sharpe": num(info.get('sharpe')),
           "quality": num(info.get('quality')), "symbol": (info.get('symbol') or '').split()[0] if info.get('symbol') else None}
    dd = info.get('dd_eq_max', '')
    m = re.search(r'\(([\d.,\s]+)%\)', dd)
    out["dd_pct"] = num(m.group(1)) if m else None
    if out["dd_pct"] is None and info.get('dd_eq_rel'):
        out["dd_pct"] = num(info['dd_eq_rel'].split('%')[0])
    # tabella dei deals
    hdr = None
    entries, exits = [], []
    for r in rows:
        low = [c.lower() for c in r]
        if hdr is None and 'deal' in low and any(x in low for x in ('direction', 'direzione')):
            hdr = {k: low.index(k) for k in low if k}
            ti = 0
            di = low.index('direction') if 'direction' in low else low.index('direzione')
            ty = low.index('type') if 'type' in low else (low.index('tipo') if 'tipo' in low else None)
            continue
        if hdr is not None and len(r) > di and re.match(r'^\d{4}\.\d{2}\.\d{2} \d{2}:\d{2}', r[0]):
            try: t0 = dt.datetime.strptime(r[0][:19] if len(r[0]) >= 19 else r[0][:16] + ':00', FMT)
            except ValueError: continue
            d = r[di].lower()
            typ = r[ty].lower() if ty is not None and len(r) > ty else ''
            if d == 'in': entries.append((t0, typ))
            elif d in ('out', 'in/out'): exits.append((t0, typ))
    out["entries"], out["exits"] = entries, exits
    if not out["trades"]: out["trades"] = len(entries)
    return out


# ---------------------------------------------------------------- confronti
def overlap_pct(var, base, minutes, use_dir=True):
    """% degli elementi della variante che hanno un corrispondente nella baseline (stessa direzione) entro N minuti."""
    if not var: return 0.0
    idx = {}
    for t, d in base:
        idx.setdefault(d if use_dir else '', []).append(t)
    for k in idx: idx[k].sort()
    win, hit = dt.timedelta(minutes=minutes), 0
    for t, d in var:
        arr = idx.get(d if use_dir else '', [])
        j = bisect.bisect_left(arr, t - win)
        if j < len(arr) and arr[j] <= t + win: hit += 1
    return 100.0 * hit / len(var)


def monthly_corr(a, b):
    ca, cb = {}, {}
    for t, _ in a: ca[t.strftime('%Y-%m')] = ca.get(t.strftime('%Y-%m'), 0) + 1
    for t, _ in b: cb[t.strftime('%Y-%m')] = cb.get(t.strftime('%Y-%m'), 0) + 1
    ms = sorted(set(ca) | set(cb))
    x, y = [ca.get(m, 0) for m in ms], [cb.get(m, 0) for m in ms]
    if len(ms) < 12: return None      # con meno di 12 mesi la correlazione e' rumore: il cancello non scatta
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sx = math.sqrt(sum((i - mx) ** 2 for i in x)); sy = math.sqrt(sum((i - my) ** 2 for i in y))
    return None if sx == 0 or sy == 0 else sum((i - mx) * (j - my) for i, j in zip(x, y)) / (sx * sy)


def valuta(v, b, s, win):
    """Cancelli della Regola d'Oro. Ritorna (ok, [motivi], misure)."""
    mot = []
    meas = {}
    meas["ratio_trades"] = v["trades"] / b["trades"] if b["trades"] else None
    meas["ratio_pf"] = v["pf"] / b["pf"] if (v["pf"] is not None and b["pf"]) else None
    meas["ratio_dd"] = (v["dd_pct"] / b["dd_pct"]) if (v["dd_pct"] is not None and b["dd_pct"]) else None
    meas["shared_open"] = overlap_pct(v["entries"], b["entries"], win)
    meas["shared_close"] = overlap_pct(v["exits"], b["exits"], win, use_dir=False)
    meas["freq_corr"] = monthly_corr(v["entries"], b["entries"])
    if v["trades"] < s["min_trade"]: mot.append('trade<%d' % s["min_trade"])
    if meas["ratio_trades"] is None or abs(meas["ratio_trades"] - 1) > s["tolleranza_trade_pct"] / 100:
        mot.append('n.trade fuori +-%d%%' % s["tolleranza_trade_pct"])
    if meas["ratio_pf"] is None or meas["ratio_pf"] < s["pf_min_ratio"]: mot.append('PF<%.0f%% baseline' % (100 * s["pf_min_ratio"]))
    if v["pf"] is not None and v["pf"] <= 1.0: mot.append('PF<=1')
    if meas["ratio_dd"] is not None and meas["ratio_dd"] > s["dd_max_ratio"]: mot.append('DD>%.0f%% baseline' % (100 * s["dd_max_ratio"]))
    if v["quality"] is not None and v["quality"] < s["qualita_storico_min_pct"]: mot.append('qualita storico bassa')
    if meas["shared_open"] > s["max_ingressi_comuni_pct"]: mot.append('ingressi in comune %.0f%%>%d%%' % (meas["shared_open"], s["max_ingressi_comuni_pct"]))
    if meas["freq_corr"] is not None and meas["freq_corr"] < s["min_corr_frequenza_mensile"]: mot.append('frequenza mensile diversa')
    return (not mot), mot, meas


# ---------------------------------------------------------------- esecuzione MT5
def terminal_running():
    if os.name != 'nt': return False
    r = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq terminal64.exe'], capture_output=True, text=True)
    return 'terminal64.exe' in r.stdout


def write_ini(path, cfg, setname, run_id, over):
    g = lambda k: over.get(k, cfg[k])
    lines = ['[Tester]', 'Expert=' + g('expert'), 'ExpertParameters=' + setname, 'Symbol=' + g('symbol'),
             'Period=' + g('timeframe'), 'Model=%d' % cfg['modello'], 'ExecutionMode=0', 'Optimization=0',
             'FromDate=' + cfg['date_inizio'], 'ToDate=' + cfg['date_fine'], 'ForwardMode=0',
             'Deposit=%s' % cfg['deposito'], 'Currency=' + cfg['valuta'], 'Leverage=%s' % cfg['leva'],
             'Report=ABTGVAR\\' + run_id, 'ReplaceReport=1', 'ShutdownTerminal=1', 'Visual=0', 'UseLocal=1']
    open(path, 'w', encoding='cp1252', newline='').write('\r\n'.join(lines) + '\r\n')


def find_report(cfg, run_id, since):
    base = cfg['data_dir'] if not cfg.get('portable') else os.path.dirname(cfg['terminal_exe'])
    for root in (base, os.path.dirname(cfg['terminal_exe'])):
        for ext in ('.htm', '.html'):
            for sub in ('ABTGVAR', ''):
                p = os.path.join(root, sub, run_id + ext)
                if os.path.exists(p) and os.path.getmtime(p) >= since - 2: return p
    return None


def run_one(cfg, setpath, run_id, over, rundir, args):
    resf = os.path.join(rundir, 'result.json')
    if os.path.exists(resf) and not args.rifai:
        r = json.load(open(resf)); r["entries"] = [(dt.datetime.strptime(a, FMT), b) for a, b in r["entries"]]
        r["exits"] = [(dt.datetime.strptime(a, FMT), b) for a, b in r["exits"]]; return r
    os.makedirs(rundir, exist_ok=True)
    data = cfg['data_dir'] if not cfg.get('portable') else os.path.dirname(cfg['terminal_exe'])
    prof = os.path.join(data, 'MQL5', 'Profiles', 'Tester'); os.makedirs(prof, exist_ok=True)
    os.makedirs(os.path.join(data, 'ABTGVAR'), exist_ok=True)
    shutil.copyfile(setpath, os.path.join(prof, run_id + '.set'))
    ini = os.path.join(rundir, 'run.ini'); write_ini(ini, cfg, run_id + '.set', run_id, over)
    if args.dry_run:
        print('   [dry-run] ini scritto: ' + ini); return None
    if cfg.get('controlla_terminale_aperto', True) and terminal_running():
        print('STOP: terminal64.exe e aperto. Chiudi MT5 (e ogni tester) e rilancia.'); sys.exit(3)
    t0 = time.time()
    cmd = [cfg['terminal_exe'], '/config:' + ini] + (['/portable'] if cfg.get('portable') else [])
    p = subprocess.Popen(cmd)
    try: p.wait(timeout=cfg['timeout_minuti'] * 60)
    except subprocess.TimeoutExpired:
        p.kill(); print('   TIMEOUT: %s' % run_id); return {"errore": "timeout"}
    rep = find_report(cfg, run_id, t0)
    if not rep:
        print('   nessun report trovato per %s (controlla il conto salvato nel terminale, simbolo, EA, date)' % run_id)
        return {"errore": "nessun report"}
    shutil.copyfile(rep, os.path.join(rundir, 'report.htm'))
    r = parse_report(rep)
    ser = dict(r); ser["entries"] = [(a.strftime(FMT), b) for a, b in r["entries"]]; ser["exits"] = [(a.strftime(FMT), b) for a, b in r["exits"]]
    json.dump(ser, open(resf, 'w'), indent=1)
    return r


# ---------------------------------------------------------------- selftest
def _fake_report(path, pf, net, trades, dd, quality, entries):
    rows = ['<tr><td>Symbol:</td><td><b>XAUUSD</b></td></tr>', '<tr><td>History Quality:</td><td><b>%d%%</b></td></tr>' % quality,
            '<tr><td>Total Net Profit:</td><td><b>%s</b></td><td>Profit Factor:</td><td><b>%.2f</b></td></tr>' % ('{:,.2f}'.format(net).replace(',', ' '), pf),
            '<tr><td>Equity Drawdown Maximal:</td><td><b>1 000.00 (%.2f%%)</b></td></tr>' % dd,
            '<tr><td>Total Trades:</td><td><b>%d</b></td><td>Sharpe Ratio:</td><td><b>0.55</b></td></tr>' % trades,
            '<tr><th>Time</th><th>Deal</th><th>Symbol</th><th>Type</th><th>Direction</th><th>Volume</th><th>Price</th></tr>']
    for i, (t, d) in enumerate(entries):
        rows.append('<tr><td>%s</td><td>%d</td><td>XAUUSD</td><td>%s</td><td>in</td><td>0.10</td><td>2000</td></tr>' % (t.strftime(FMT), 2 * i + 1, d))
        rows.append('<tr><td>%s</td><td>%d</td><td>XAUUSD</td><td>%s</td><td>out</td><td>0.10</td><td>2001</td></tr>' % ((t + dt.timedelta(hours=3)).strftime(FMT), 2 * i + 2, 'sell' if d == 'buy' else 'buy'))
    open(path, 'wb').write(b'\xff\xfe' + ('<html><body><table>' + ''.join(rows) + '</table></body></html>').encode('utf-16-le'))


def selftest():
    import tempfile, random
    d = tempfile.mkdtemp(); rng = random.Random(1)
    t0 = dt.datetime(2025, 1, 6, 9, 0)
    base_e = [(t0 + dt.timedelta(days=3 * i, minutes=rng.randint(0, 600)), rng.choice(('buy', 'sell'))) for i in range(100)]
    same = [(t + dt.timedelta(minutes=1), k) for t, k in base_e]                       # quasi cloni
    diff = [(t + dt.timedelta(hours=rng.randint(2, 9)), k) for t, k in base_e[:95]]   # ingressi spostati
    _fake_report(d + '/b.htm', 1.8, 5000, 100, 4.0, 100, base_e)
    _fake_report(d + '/c.htm', 1.75, 4800, 100, 4.1, 100, same)
    _fake_report(d + '/v.htm', 1.70, 4500, 95, 4.3, 99, diff)
    B, C, V = (parse_report(d + '/%s.htm' % x) for x in 'bcv')
    assert B["pf"] == 1.8 and B["net"] == 5000 and B["trades"] == 100 and B["dd_pct"] == 4.0 and B["quality"] == 100, B
    assert len(B["entries"]) == 100 and len(B["exits"]) == 100 and B["symbol"] == 'XAUUSD'
    s = setlib.load_json(os.path.join(HERE, 'config_mt5.json'))["soglie"]
    okc, motc, mc = valuta(C, B, s, 5); okv, motv, mv = valuta(V, B, s, 5)
    print('clone    : ok=%s ingressi comuni=%.0f%% motivi=%s' % (okc, mc["shared_open"], motc))
    print('spostata : ok=%s ingressi comuni=%.0f%% corr.freq=%s motivi=%s' % (okv, mv["shared_open"], mv["freq_corr"], motv))
    assert not okc and mc["shared_open"] > 90 and okv, (motv, mv)
    print('SELFTEST OK (parser UTF-16, metriche, deals, sovrapposizione ingressi, cancelli).')


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', default=os.path.join(HERE, 'config_mt5.json'))
    ap.add_argument('--mut', default=os.path.join(HERE, 'config_mutazione.json'))
    ap.add_argument('--input', default=os.path.join(HERE, 'input_sets'))
    ap.add_argument('--gen', default=os.path.join(HERE, 'generated_sets'))
    ap.add_argument('--out', default=os.path.join(HERE, 'output_validati'))
    ap.add_argument('--runs', default=os.path.join(HERE, 'runs'))
    ap.add_argument('--solo-baseline', action='store_true'); ap.add_argument('--set')
    ap.add_argument('--max-varianti', type=int); ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--rifai', action='store_true'); ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest: return selftest()
    cfg = setlib.load_json(a.config); s = cfg["soglie"]
    if os.path.exists(a.mut) and not setlib.load_json(a.mut).get("confermato"):
        print('STOP: config_mutazione.json non e confermato (confermato=false).'); sys.exit(2)
    man = setlib.load_json(os.path.join(a.gen, 'manifest.json'))
    bases = sorted({m["base"] for m in man if not a.set or m["base"] == a.set})
    os.makedirs(a.out, exist_ok=True); rows, nvalid = [], 0
    for bname in bases:
        over = cfg.get("per_set", {}).get(bname, {}); ov = {k: v for k, v in over.items() if k in ('symbol', 'timeframe', 'expert')}
        print('\n== %s : baseline' % bname)
        B = run_one(cfg, os.path.join(a.input, bname), os.path.splitext(bname)[0] + '__BASE', ov,
                    os.path.join(a.runs, os.path.splitext(bname)[0] + '__BASE'), a)
        if a.dry_run:
            for m in [m for m in man if m["base"] == bname][:a.max_varianti]:
                rid = os.path.splitext(m["file"])[0]
                run_one(cfg, os.path.join(a.gen, m["file"]), rid, ov, os.path.join(a.runs, rid), a)
            continue
        if B is None or "errore" in B:
            print('   baseline non disponibile: salto le varianti di questo set.'); continue
        print('   baseline: PF %s, trade %d, DD %s%%, qualita %s%%' % (B["pf"], B["trades"], B["dd_pct"], B["quality"]))
        if a.solo_baseline: continue
        vs = [m for m in man if m["base"] == bname][:a.max_varianti]
        for m in vs:
            rid = os.path.splitext(m["file"])[0]
            V = run_one(cfg, os.path.join(a.gen, m["file"]), rid, ov, os.path.join(a.runs, rid), a)
            if V is None or "errore" in V:
                rows.append([m["file"], bname, 'errore', (V or {}).get("errore", 'dry-run'), m["diversity_pct"]] + [''] * 16); continue
            ok, mot, ms = valuta(V, B, s, s["finestra_match_minuti"])
            if ok:
                shutil.copyfile(os.path.join(a.gen, m["file"]), os.path.join(a.out, m["file"])); nvalid += 1
            f = lambda x, n=2: '' if x is None else round(x, n)
            rows.append([m["file"], bname, 'VALIDA' if ok else 'scartata', '; '.join(mot), m["diversity_pct"],
                         f(B["pf"]), f(V["pf"]), f(ms["ratio_pf"]), B["trades"], V["trades"], f(ms["ratio_trades"]),
                         f(B["dd_pct"]), f(V["dd_pct"]), f(B["net"], 0), f(V["net"], 0), f(V["sharpe"]),
                         f(ms["shared_open"], 1), f(ms["shared_close"], 1), f(100 - ms["shared_open"], 1), f(ms["freq_corr"])])
            print('   %-34s %s %s' % (m["file"], 'VALIDA ' if ok else 'scartata', '; '.join(mot)))
    hdr = ['variante', 'base', 'stato', 'motivi', 'diversity_params_pct', 'pf_base', 'pf', 'ratio_pf', 'trade_base', 'trade',
           'ratio_trade', 'dd_base_pct', 'dd_pct', 'net_base', 'net', 'sharpe', 'ingressi_comuni_pct', 'uscite_comuni_pct',
           'decorrelazione_ingressi_pct', 'corr_frequenza_mensile']
    csvp = os.path.join(a.out, 'riepilogo_risultati.csv')
    with open(csvp, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(hdr); w.writerows(rows)
    print('\nVarianti valide: %d su %d. Riepilogo: %s' % (nvalid, len(rows), csvp))


if __name__ == '__main__':
    main()
