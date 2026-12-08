#!/usr/bin/env python3
"""EA FACTORY, Modulo 4: TRIBUNALE automatico. Uso: python3 tribunale.py specs/NOME.json  (la specifica indica "market")
Cancelli (soglie di config/factory.json, scritte PRIMA dei risultati): PF IS, PF OOS, operazioni IS+OOS, anni positivi, costi x2, plateau dei vicini
(+-20% e +-40% di ogni parametro libero, un parametro alla volta), controllo con ingressi casuali (500 repliche: per i sistemi a PATTERN cancello DURO sul rango,
per i sistemi di TREND bandiera), hold-out a parte (mai usato per scegliere). Contatore delle prove: il rango richiesto sale col numero di candidati gia valutati."""
import sys, os, json, math, datetime, copy
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fastsim as F
HERE = os.path.dirname(os.path.abspath(__file__)); CFG = json.load(open(os.path.join(HERE, 'config', 'factory.json')))['validatore']
CONT = os.path.join(HERE, 'trial_counter.json')
def contatore(fam):
    c = json.load(open(CONT)) if os.path.exists(CONT) else {'candidati': 0, 'famiglie': {}}
    prev = c['famiglie'].get(fam, 0); return c, prev
def get_tunable(spec, path):
    import re
    if path.startswith('filters.'):
        m = re.fullmatch(r'filters\.f(\d)\.(\w+)', path); return spec['filters'][int(m.group(1))].get(m.group(2))
    a, b = path.split('.'); return spec[a].get(b)
def vicini(spec):
    out = []
    for t in spec.get('tunable', []):
        v = get_tunable(spec, t)
        for f in (0.6, 0.8, 1.2, 1.4):
            nv = v * f; nv = max(1, int(round(nv))) if isinstance(v, int) else round(nv, 4)
            if nv != v and nv > 0: out.append((t, f, nv))
    return out
def pooled(df, periodi, col='R'):
    s = df[(df.t_in.dt.year >= periodi[0][0]) & (df.t_in.dt.year <= periodi[1][1])]; return s
def main():
    spec = json.load(open(sys.argv[1])); nome = spec['name']; mk = spec['market']; d, m = F.carica_mercato(mk); per = m['periodi']
    pattern = spec['entry']['type'] in ('ibs', 'rsi', 'zscore', 'thrust'); fam = spec['entry']['type'] + '_' + mk   # 08/12: zscore e thrust = sistemi a pattern (cancello duro)
    cont, prev = contatore(fam)
    base = F.simula(spec, d, m); mi = [F.metriche(base, a, b) for a, b in per]
    # costi x2
    m2 = dict(m); m2['cost_abs'] *= 2; m2['cost_pct'] *= 2; m2['swap_long'] *= 2; m2['swap_short'] = m2.get('swap_short', 0.0) * 2; b2 = F.simula(spec, d, m2); pool = lambda df: pooled(df, per)
    pf2 = F.pf(pool(b2).R.values); pfb = F.pf(pool(base).R.values); npool = len(pool(base))
    ap = float((pool(base).groupby(pool(base).t_in.dt.year).R.sum() > 0).mean())
    # plateau
    vic = vicini(spec); res = []
    for t, f, nv in vic:
        dfv = F.simula(spec, d, m, ov={t: nv}); res.append((t, f, nv, F.pf(pool(dfv).R.values)))
    plat = float(np.mean([r[3] > 1.0 for r in res])) if res else 1.0
    # controllo ingressi casuali (rango del PF reale su IS e OOS)
    rng = np.random.default_rng(20261201); rank = []
    for (a, b), real in zip(per[:2], mi[:2]):
        r_a = F.simula(spec, d, m); 
        # frequenza per barra del periodo
        bars = F.barre(d, spec['main']['tf'], 'h1' if m['tipo'] != 'd1csv' else 'd1'); nb = ((bars.index.year >= a) & (bars.index.year <= b)).sum()
        p = real['n'] / max(1, nb) * 1.6
        pfs = []
        for _ in range(500):
            rr = F.simula(spec, d, m, rand=(rng, p)); pfs.append(F.metriche(rr, a, b)['pf'])
        pfs = np.array(pfs); rank.append(float((pfs < real['pf']).mean() * 100) if real['n'] else 0.0)
    rank_richiesto = min(99.0, CFG['rango_casuale_pattern_min'] + math.log2(1 + prev))
    G = []
    G.append(('PF IS >= %.2f' % CFG['pf_is_min'], mi[0]['pf'] >= CFG['pf_is_min'], round(mi[0]['pf'], 2)))
    G.append(('PF OOS >= %.2f' % CFG['pf_oos_min'], mi[1]['pf'] >= CFG['pf_oos_min'], round(mi[1]['pf'], 2)))
    G.append(('operazioni IS+OOS >= %d' % CFG['min_trade'], npool >= CFG['min_trade'], npool))
    G.append(('anni positivi >= %.0f%%' % (100 * CFG['anni_positivi_min']), ap >= CFG['anni_positivi_min'], round(ap, 2)))
    G.append(('costi x2: PF IS+OOS >= %.2f' % CFG['costi_x2_pf_min'], pf2 >= CFG['costi_x2_pf_min'], round(pf2, 2)))
    G.append(('plateau: vicini con PF > 1 >= %.0f%% (%d vicini)' % (100 * CFG['plateau_vicini_min'], len(res)), plat >= CFG['plateau_vicini_min'], round(plat, 2)))
    G.append(('ingressi casuali: rango >= %.1f in IS e OOS (%s)' % (rank_richiesto, 'CANCELLO DURO' if pattern else 'bandiera: sistema di trend, non blocca'), (min(rank) >= rank_richiesto) if pattern else True, [round(x) for x in rank]))
    flag = (not pattern) and min(rank) < 90
    ok = all(g[1] for g in G); esito = 'PROMUOVI' if ok else 'SCARTA'
    cont['candidati'] += 1; cont['famiglie'][fam] = prev + 1; json.dump(cont, open(CONT, 'w'), indent=1)
    L = ['# Tribunale: %s su %s (%s)' % (nome, mk, datetime.date.today()), '', '**ESITO: %s**' % esito, '', 'Periodi (IS / OOS / HO): %s. Contatore prove: candidato n. %d in totale, n. %d della famiglia `%s` (rango casuale richiesto %.1f).' % (per, cont['candidati'], prev + 1, fam, rank_richiesto), '',
         '| Periodo | Operazioni | PF | R totale | Anni positivi |', '|---|---|---|---|---|']
    for lab, x in zip(('IS', 'OOS', 'HO (non usato per scegliere)'), mi): L.append('| %s | %d | %.2f | %.1f | %s |' % (lab, x['n'], x['pf'], x['Rtot'], '%.0f%%' % (100 * x['anni_pos']) if x['n'] else '-'))
    L += ['', '## Cancelli', '']
    for g in G: L.append('- %s %s -> %s' % ('OK ' if g[1] else '**NO**', g[0], g[2]))
    if flag: L.append('- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.')
    L += ['', '## Plateau (PF IS+OOS dei vicini)', ''] + ['- %s x%.1f = %s -> PF %.2f' % (t, f, nv, p) for t, f, nv, p in res]
    L += ['', 'Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.']
    os.makedirs(os.path.join(HERE, 'verdetti'), exist_ok=True); p = os.path.join(HERE, 'verdetti', '%s_%s.md' % (nome, datetime.date.today())); open(p, 'w').write('\n'.join(L)); print('\n'.join(L)); print('->', p)
if __name__ == '__main__': main()
