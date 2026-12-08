#!/usr/bin/env python3
"""Generatore di VARIANTI STRUTTURALI di un set UBS (non +-20% a caso: ricetta fissa e dichiarata, come R39).
Per ogni set in ingresso scrive in --out:
  <stem>__VARIANTI.csv   variante;descrizione;parametri   (formato 'K=V:i|K=V:i' per la riga del tester, come R39)
  JOBS_<tag>.csv         passate per il tester (controllo + varianti), stesso formato di JOBS_R39.csv
  sets/<stem>__SNN.set   il set con la variante APPLICATA (magic nuovo, commento + ' SNN'), codifica originale
Gruppi (--gruppi): pivot (L/R x0,5 e x1,5), countback (x0,5 e x1,6), tf (struttura un gradino su e due su; con il gruppo tfgiu anche uno giu),
offset (UpDiff/DownDiff x0,5 e x2), mindist (x3), comb (3 combinate A/B/C come R39), uscite (stop/limit x0,7 e x1,4; limit x0,7 e x1,5),
vol (AtrPeriod x0,6 e x1,6; DevFactor x0,75 e x1,35). Default: pivot,countback,tf,offset,mindist,comb = le 12 di R39.
Un gruppo si applica solo se i parametri esistono e sono != 0; i saltati sono elencati. NON misura nulla: i cancelli (ingressi in comune <= 30%,
PF >= 1,20 con >= 100 operazioni) si giudicano DOPO nel tester, con criteri e previsioni scritti PRIMA (vedi UBS_R39_CRITERI)."""
import argparse, csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'set_variants'))
import setlib

LADDER = [15, 30, 16385, 16386, 16388, 16392, 16408]          # M15 M30 H1 H2 H4 H8 D1
NAMES = {15: 'M15', 30: 'M30', 16385: 'H1', 16386: 'H2', 16388: 'H4', 16392: 'H8', 16408: 'D1'}


def val(sf, n):
    p = sf.params.get(n)
    if p is None or p.type not in ('int', 'float'):
        return None
    v = float(p.value)
    return None if v == 0 else v


def fmt(sf, n, x):
    p = sf.params[n]
    return str(int(round(x))) if p.type == 'int' else ('%.*f' % (p.decimals, x))


def scaled(sf, n, f, ov, rnd=0):
    v = val(sf, n)
    if v is None:
        return False
    x = v * f
    if rnd:
        x = round(x / rnd) * rnd
    ov[n] = fmt(sf, n, x)
    return True


def recipe(sf, gruppi):
    out, skip = [], []
    def add(desc, ov, grp, need):
        if ov and all(k in ov for k in need):
            out.append((desc, ov))
        else:
            skip.append('%s (%s: parametri assenti o a 0)' % (desc, grp))
    L, R = 'ST1_HL_strength_L', 'ST1_HL_strength_R'
    CB, UP, DN, MD, TF = 'ST1_countback', 'ST1_UpDiff', 'ST1_DownDiff', 'ST1_MinDist_to_HL', 'ST1_Timeframe'
    def pv(f, extra=()):
        ov = {}
        scaled(sf, L, f, ov); scaled(sf, R, f, ov); return ov
    if 'pivot' in gruppi:
        for f in (0.5, 1.5):
            add('L/R x%s' % str(f).replace('.', ','), pv(f), 'pivot', (L, R))
    if 'countback' in gruppi:
        for f in (0.5, 1.6):
            ov = {}; scaled(sf, CB, f, ov, rnd=10); add('countback x%s' % str(f).replace('.', ','), ov, 'countback', (CB,))
    if 'tf' in gruppi:
        base = int(float(sf.params[TF].value)) if TF in sf.params and sf.params[TF].type == 'int' else None
        if base in LADDER:
            i = LADDER.index(base)
            passi = [(1, 'un gradino su'), (2, 'due gradini su')] + ([(-1, 'un gradino giu')] if 'tfgiu' in gruppi else [])
            for d, lab in passi:
                j = i + d
                if 0 <= j < len(LADDER) and NAMES[LADDER[j]] != 'M15':
                    out.append(('timeframe struttura %s (%s)' % (NAMES[LADDER[j]], lab), {TF: str(LADDER[j])}))
        else:
            skip.append('timeframe (valore %s fuori scala nota)' % base)
    if 'offset' in gruppi:
        for f in (0.5, 2.0):
            ov = {}; a = scaled(sf, UP, f, ov); b = scaled(sf, DN, f, ov)
            add('offset ingresso x%s' % str(f).replace('.', ','), ov, 'offset', (UP,))
    if 'mindist' in gruppi:
        ov = {}; scaled(sf, MD, 3, ov); add('MinDist_to_HL x3', ov, 'mindist', (MD,))
    if 'comb' in gruppi:
        A, B, C = {}, {}, {}
        scaled(sf, L, 0.6, A); scaled(sf, R, 0.6, A); scaled(sf, CB, 0.5, A, 10); scaled(sf, UP, 0.6, A); scaled(sf, DN, 0.6, A)
        scaled(sf, L, 1.4, B); scaled(sf, R, 1.4, B); scaled(sf, CB, 1.6, B, 10); scaled(sf, UP, 1.5, B); scaled(sf, DN, 1.5, B); scaled(sf, MD, 2, B)
        base = int(float(sf.params[TF].value)) if TF in sf.params and sf.params[TF].type == 'int' else None
        if base in LADDER and LADDER.index(base) + 1 < len(LADDER):
            C[TF] = str(LADDER[LADDER.index(base) + 1])
        scaled(sf, L, 0.7, C); scaled(sf, R, 0.7, C); scaled(sf, UP, 1.3, C); scaled(sf, DN, 1.3, C)
        add('combinata A (L/R x0,6, countback x0,5, offset x0,6)', A, 'comb', (L,))
        add('combinata B (L/R x1,4, countback x1,6, offset x1,5, MinDist x2)', B, 'comb', (L,))
        add('combinata C (struttura un gradino su, L/R x0,7, offset x1,3)', C, 'comb', (TF, L))
    if 'uscite' in gruppi:
        for f in (0.7, 1.4):
            ov = {}; scaled(sf, 'Exit_stop', f, ov); scaled(sf, 'Exit_limit', f, ov)
            add('uscite stop+limit x%s' % str(f).replace('.', ','), ov, 'uscite', ('Exit_stop', 'Exit_limit'))
        for f in (0.7, 1.5):
            ov = {}; scaled(sf, 'Exit_limit', f, ov); add('target (Exit_limit) x%s' % str(f).replace('.', ','), ov, 'uscite', ('Exit_limit',))
    if 'vol' in gruppi:
        for f in (0.6, 1.6):
            ov = {}; scaled(sf, 'AtrPeriod', f, ov); add('AtrPeriod x%s' % str(f).replace('.', ','), ov, 'vol', ('AtrPeriod',))
        for f in (0.75, 1.35):
            ov = {}; scaled(sf, 'DevFactor', f, ov); add('DevFactor x%s' % str(f).replace('.', ','), ov, 'vol', ('DevFactor',))
    return out, skip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('set', nargs='+', help='uno o piu file .set')
    ap.add_argument('--out', default='varianti_out')
    ap.add_argument('--tag', default='VAR')
    ap.add_argument('--gruppi', default='pivot,countback,tf,offset,mindist,comb')
    ap.add_argument('--zip', default='UBS_SET.zip'); ap.add_argument('--simbolo', default='XAUUSD')
    ap.add_argument('--tf', default='H1'); ap.add_argument('--anno', default='2024'); ap.add_argument('--fine', default='2026.11.13')
    ap.add_argument('--mod', default='1'); ap.add_argument('--magic-shift', type=int, default=700000)
    a = ap.parse_args()
    gr = set(a.gruppi.split(','))
    os.makedirs(os.path.join(a.out, 'sets'), exist_ok=True)
    jobs = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
    for si, path in enumerate(a.set):
        sf0 = setlib.SetFile(path); stem = os.path.splitext(os.path.basename(path))[0]
        rec, skip = recipe(sf0, gr)
        print('[%s] %d varianti' % (stem, len(rec)) + ('; saltate: ' + ' | '.join(skip) if skip else ''))
        jobs.append(';'.join(('%s_C' % stem, a.zip, os.path.basename(path), a.simbolo, a.tf, a.anno, a.fine, '%s_V0' % a.tag, '', a.mod)))
        with open(os.path.join(a.out, stem + '__VARIANTI.csv'), 'w', newline='', encoding='utf-8') as fv:
            fv.write('variante;descrizione;parametri\nV0;controllo %s;\n' % stem)
            for i, (d, ov) in enumerate(rec, 1):
                imp = '|'.join('%s=%s:i' % (k, v) for k, v in ov.items())
                fv.write('V%d;%s;%s\n' % (i, d, imp))
                jobs.append(';'.join(('%s_S%02d' % (stem, i), a.zip, os.path.basename(path), a.simbolo, a.tf, a.anno, a.fine, '%s_V%d' % (a.tag, i), imp, a.mod)))
                sf = setlib.SetFile(path)
                for k, v in ov.items():
                    sf.params[k].set_value(v)
                for n, p in sf.params.items():
                    nl = n.lower()
                    if 'magicnumber' in nl and p.type == 'int':
                        p.set_value(str(int(p.value) + a.magic_shift + si * 1000 + i))
                    elif nl.endswith('comment') and p.type == 'str' and p.value.strip():
                        p.set_value((p.value.rstrip() + ' S%02d' % i)[:31])
                sf.write(os.path.join(a.out, 'sets', '%s__S%02d.set' % (stem, i)))
    with open(os.path.join(a.out, 'JOBS_%s.csv' % a.tag), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(jobs) + '\n')
    print('passate totali (controlli + varianti):', len(jobs) - 1)


if __name__ == '__main__':
    main()
