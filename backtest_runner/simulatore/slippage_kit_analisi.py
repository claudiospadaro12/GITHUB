"""Kit slippage: analisi cumulativa degli export ABTG_SlippageExport (FTMO) e verdetto per EmilyXau.
Uso: python3 -I slippage_kit_analisi.py <csv> [<csv> ...]
Criteri scritti prima in report/SLIPPAGE_KIT_CRITERI_2026-12-27.md. Solo lettura."""
import sys, os, csv, random, statistics as st
import pandas as pd, numpy as np
random.seed(11)
HERE = os.path.dirname(os.path.abspath(__file__))
EMILY = os.path.join(HERE, '..', '..', 'report', 'EMILYXAU_TRADES_R58_DATI_2026-12-27.csv')
MUL = 93.0
def f(x):
    try: return float(x)
    except Exception: return 0.0
rows = {}
for p in sys.argv[1:]:
    for r in csv.DictReader(open(p, encoding='latin-1'), delimiter=';'):
        if r.get('deal'): rows[r['deal']] = r
rows = list(rows.values())
print('deal unici letti: %d (da %d file)' % (len(rows), len(sys.argv) - 1))
ent = []; sl = []
for r in rows:
    if r['simbolo'] != 'XAUUSD': continue
    buy = (r['tipo_deal'] == '0'); op = f(r['ord_prezzo']); px = f(r['prezzo_deal'])
    if r['entry'] == '0' and r['ord_tipo'] in ('4', '5', '6', '7') and op > 0:
        ent.append(dict(t=r['tempo_server'], m=r['tempo_server'][:16], mag=r['magic'], px=px, adv=(px - op) if buy else (op - px)))
    if r['entry'] == '1' and r['reason'] == '4' and op > 0:
        sl.append(dict(t=r['tempo_server'], mag=r['magic'], adv=(px - op) if buy else (op - px)))
n = len(ent); eps = sorted(set(d['m'] for d in ent))
print('\nORO, ingressi su ordine stop: n=%d, episodi (minuti distinti)=%d' % (n, len(eps)))
if n:
    v = [d['adv'] for d in ent]
    print('  media %.3f mediana %.3f peggiore %.3f migliore %.3f  prezzo oro dei fill %.0f-%.0f' % (st.mean(v), st.median(v), max(v), min(v), min(d['px'] for d in ent), max(d['px'] for d in ent)))
    byep = {}
    for d in ent: byep.setdefault(d['m'], []).append(d['adv'])
    keys = list(byep)
    def boot(fn):
        b = []
        for _ in range(10000):
            s = [x for k in random.choices(keys, k=len(keys)) for x in byep[k]]
            b.append(fn(s))
        b.sort(); return b[500], b[9500]
    lo, hi = boot(st.mean); mlo, mhi = boot(st.median)
    print('  IC90 media (%.2f, %.2f) [bootstrap per episodio]  IC90 mediana (%.2f, %.2f)' % (lo, hi, mlo, mhi))
    for mg in sorted(set(d['mag'] for d in ent)):
        w = [d['adv'] for d in ent if d['mag'] == mg]; print('  magic %-8s n=%2d media %.3f' % (mg, len(w), st.mean(w)))
    print('  per episodio (media): ' + ', '.join('%s %.2f' % (k[5:], st.mean(byep[k])) for k in keys))
else:
    lo = hi = 0.0
sx = st.mean([d['adv'] for d in sl]) if sl else 0.0
print('ORO, uscite su stop loss: n=%d media %.3f' % (len(sl), sx))

df = pd.read_csv(EMILY, parse_dates=['e', 'x'])
df['prof'] = df.job.str.extract(r'S2(HH|P|M|A)')[0]; df['win'] = df.job.str[-1]
def pf(g, se, sxv):
    cost = np.maximum(se - g.tsl, 0) * g.lot * MUL + np.where(g.sl, sxv * g.lot * MUL, 0)
    x = g.net - cost; neg = -x[x < 0].sum()
    return (x[x > 0].sum() / neg) if neg > 0 else float('inf')
def be(g, target, sxv):
    a, b = 0.0, 8.0
    for _ in range(60):
        m = (a + b) / 2
        if pf(g, m, sxv) > target: a = m
        else: b = m
    return a
G = {'tick 2025-26 (guadagno rif. 2,09)': ('M', 'T'), '1 minuto 2020-26 (guadagno rif. 1,24)': ('M', 'B')}
print('\nPF di EmilyXau MEDIO con lo slippage misurato (sx = %.2f):' % sx)
res = {}
for nome, (p, w) in G.items():
    g = df[(df.prof == p) & (df.win == w)]
    print('  %s: n=%d  PF senza slippage %.2f | se media %.2f -> %.2f | se limite alto %.2f -> %.2f | se limite basso %.2f -> %.2f' % (
        nome, len(g), pf(g, 0, 0), st.mean([d['adv'] for d in ent]) if n else 0, pf(g, st.mean([d['adv'] for d in ent]) if n else 0, sx),
        hi, pf(g, hi, sx), lo, pf(g, lo, sx)))
    print('     se di pareggio (PF 1,00 / 1,15 / 1,50): %.2f / %.2f / %.2f' % (be(g, 1.0, sx), be(g, 1.15, sx), be(g, 1.5, sx)))
    res[w] = g
g = res['T']; mean = st.mean([d['adv'] for d in ent]) if n else 0.0
pm, ph = pf(g, mean, sx), pf(g, hi, sx)
print('\nVERDETTO (regole fisse):')
if n < 20 or len(eps) < 10:
    print('  NON DECIDIBILE: ingressi stop %d (servono >= 20) e episodi %d (servono >= 10). Numeri sopra, nessun verdetto.' % (n, len(eps)))
else:
    if pm >= 1.5 and ph >= 1.15: v = 'REGGE'
    elif pm < 1.15: v = 'EROSO'
    else: v = 'AL LIMITE'
    print('  %s  (PF a tick con la media %.2f, con il limite alto %.2f)' % (v, pm, ph))
print('  Nota: il PF a 1 minuto 2020-26 e riportato come confronto, non decide. Nessuna indicazione su taglie.')
