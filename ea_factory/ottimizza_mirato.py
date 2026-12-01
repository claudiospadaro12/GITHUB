#!/usr/bin/env python3
"""EA Factory, M5 mirato: griglia RSI p1 x TP su celle scelte; scelta SOLO su IS (punteggio con vicini); poi tribunale sulla cella scelta. Uso: python3 ottimizza_mirato.py FX_GBPUSD FX_USDCAD NASUSD SPXUSD"""
import sys, os, json, subprocess, datetime
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fastsim as F
HERE = os.path.dirname(os.path.abspath(__file__)); P1 = [25, 30, 35]; TP = [1.0, 1.5, 2.0]; out = []
os.makedirs(os.path.join(HERE, 'specs', 'm5'), exist_ok=True)
cont = json.load(open(os.path.join(HERE, 'trial_counter.json')))
for mk in sys.argv[1:]:
    base = json.load(open(os.path.join(HERE, 'specs', 'lotto2', 'L2_%s_RSI14PB_H4.json' % mk))); d, m = F.carica_mercato(mk); (a, b) = m['periodi'][0]; minn = 70 if mk in ('NASUSD', 'SPXUSD') else 100
    pf = np.full((3, 3), np.nan); n = np.zeros((3, 3), int); pfo = np.full((3, 3), np.nan)
    for i, p1 in enumerate(P1):
        for j, tp in enumerate(TP):
            s = json.loads(json.dumps(base)); s['entry'].update(p1=p1, p2=100 - p1); s['exit']['tp_r'] = tp
            df = F.simula(s, d, m); r = F.metriche(df, a, b); pf[i, j] = r['pf']; n[i, j] = r['n']; pfo[i, j] = F.metriche(df, m['periodi'][1][0], m['periodi'][1][1])['pf']
    sc = np.full((3, 3), -1.0)
    for i in range(3):
        for j in range(3):
            if n[i, j] < minn or np.isnan(pf[i, j]): continue
            nb = [pf[x, y] for x in range(max(0, i - 1), min(3, i + 2)) for y in range(max(0, j - 1), min(3, j + 2)) if (x, y) != (i, j) and not np.isnan(pf[x, y])]
            sc[i, j] = (pf[i, j] + np.mean(nb)) / 2
    i, j = np.unravel_index(np.argmax(sc), sc.shape)
    s = json.loads(json.dumps(base)); s['name'] = 'M5_%s_RSIPB_opt' % mk; s['magic'] = base['magic'] + 100; s['entry'].update(p1=P1[i], p2=100 - P1[i]); s['exit']['tp_r'] = TP[j]
    s['note'] = 'M5: cella scelta su IS dalla griglia 3x3 (RSI p1 x TP): p1=%d TP=%.1f' % (P1[i], TP[j]); json.dump(s, open(os.path.join(HERE, 'specs', 'm5', s['name'] + '.json'), 'w'), indent=1)
    out.append((mk, P1[i], TP[j], pf, n, pfo)); cont['candidati'] += 9; cont['famiglie']['rsi_' + mk] = cont['famiglie'].get('rsi_' + mk, 0) + 9
json.dump(cont, open(os.path.join(HERE, 'trial_counter.json'), 'w'), indent=1)
L = ['# M5 mirato: griglie (IS PF per cella; OOS PF solo informativo, non usato per scegliere)', '']
for mk, p1, tp, pf, n, pfo in out:
    L += ['## %s: scelta p1=%d TP=%.1fR' % (mk, p1, tp), '', '| p1 \\ TP | 1,0R | 1,5R | 2,0R |', '|---|---|---|---|'] + ['| %d | ' % P1[i] + ' | '.join('IS %.2f (n %d) / OOS %.2f' % (pf[i, j], n[i, j], pfo[i, j]) for j in range(3)) + ' |' for i in range(3)] + ['']
open(os.path.join(HERE, 'M5_GRIGLIE_2026-12-01.md'), 'w').write('\n'.join(L)); print('\n'.join(L))
for mk, *_ in out:
    r = subprocess.run([sys.executable, os.path.join(HERE, 'tribunale.py'), os.path.join(HERE, 'specs', 'm5', 'M5_%s_RSIPB_opt.json' % mk)], capture_output=True, text=True).stdout
    print('\n=====', mk); print('\n'.join(l for l in r.splitlines() if 'ESITO' in l or l.startswith('| IS') or l.startswith('| OOS') or l.startswith('| HO') or l.startswith('- ')))
