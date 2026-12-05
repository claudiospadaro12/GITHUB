#!/usr/bin/env python3
"""Calendario dei festivi per FTMO (oro): regole -> CSV per ABTG_FestiviGuard, con convalida sui dati FTMO 2022-2026.
Uso: python3 gen_calendario_festivi.py <cartelle dati oro separate da :>  (default /tmp/claude-0/gold:/tmp/claude-0/dati_ftmo_D:/tmp/claude-0/dati_ftmo_C)"""
import sys, os, datetime as dt
import pandas as pd
D = dt.date
def nth_wd(y, m, wd, n):
    d = D(y, m, 1); d += dt.timedelta((wd - d.weekday()) % 7); return d + dt.timedelta(7 * (n - 1))
def last_wd(y, m, wd):
    d = D(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(1)
    return d - dt.timedelta((d.weekday() - wd) % 7)
def easter(y):
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mo = (h + l - 7 * m + 114) // 31; da = (h + l - 7 * m + 114) % 31 + 1
    return D(y, mo, da)
def observed(d):  # sabato -> venerdi, domenica -> lunedi
    return d - dt.timedelta(1) if d.weekday() == 5 else d + dt.timedelta(1) if d.weekday() == 6 else d
def rules(y):
    R = {}  # data -> (hhmm, nota)
    E19 = '19:00'; L21 = '21:30'
    for d, n in [(nth_wd(y, 1, 0, 3), 'MLK'), (nth_wd(y, 2, 0, 3), 'Presidents Day'), (last_wd(y, 5, 0), 'Memorial Day'),
                 (observed(D(y, 6, 19)), 'Juneteenth'), (observed(D(y, 7, 4)), 'Independence Day'), (nth_wd(y, 9, 0, 1), 'Labor Day')]:
        R[d] = (E19, n)
    tg = nth_wd(y, 11, 3, 4); R[tg] = (E19, 'Thanksgiving'); R[tg + dt.timedelta(1)] = (E19, 'Venerdi dopo Thanksgiving')
    if D(y, 12, 24).weekday() < 5: R[D(y, 12, 24)] = (E19, 'Vigilia di Natale')
    if D(y, 12, 31).weekday() < 5: R[D(y, 12, 31)] = (L21, 'Capodanno (1 gennaio chiuso)')
    R[easter(y) - dt.timedelta(3)] = (L21, 'Giovedi prima del Venerdi Santo')
    return R
def load(dirs):
    rows = []
    for y in range(2022, 2027):
        for d in dirs:
            p = f'{d}/ABTG_M1_XAUUSD_{y}.csv'
            if os.path.exists(p):
                df = pd.read_csv(p, sep=';', usecols=['time', 'tickvol']); df['t'] = pd.to_datetime(df.time, format='%Y.%m.%d %H:%M')
                rows.append(df[~((df.t.dt.hour == 0) & (df.t.dt.minute == 0) & (df.tickvol > 2000))][['t']]); break
    return pd.concat(rows).sort_values('t').drop_duplicates().reset_index(drop=True)
if __name__ == '__main__':
    dirs = (sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/gold:/tmp/claude-0/dati_ftmo_D:/tmp/claude-0/dati_ftmo_C').split(':')
    T = load(dirs); T['gap'] = T.t.diff().dt.total_seconds() / 3600; T['prev'] = T.t.shift(1)
    obs = {}
    for _, r in T[T.gap > 2.0].iterrows():
        s = r.prev
        if s.weekday() <= 3: obs[s.date()] = ('gap %.1f h dopo le %s' % (r.gap, s.strftime('%H:%M')), s)  # lun-gio: pausa > 2 h
    day = T.groupby(T.t.dt.date).t.max()
    for d, m in day.items():
        if d.weekday() == 4 and m.hour * 60 + m.minute < 22 * 60: obs[d] = ('venerdi chiude alle %s' % m.strftime('%H:%M'), m)
    exp = {}
    for y in range(2022, 2027): exp.update(rules(y))
    lo, hi = D(2022, 1, 1), D(2026, 12, 4)
    obs = {d: v for d, v in obs.items() if lo <= d <= hi}; exp = {d: v for d, v in exp.items() if lo <= d <= hi and d.weekday() < 5}
    miss = sorted(set(obs) - set(exp)); fa = sorted(set(exp) - set(obs)); ok = sorted(set(exp) & set(obs))
    # margine fra l'azione e l'ultima barra reale nei giorni coperti
    marg = []
    for d in ok:
        a = exp[d][0]; ah = int(a[:2]) * 60 + int(a[3:]); lb = day.get(d); marg.append(lb.hour * 60 + lb.minute - ah)
    print('osservati %d, previsti %d, coperti %d, MANCANTI %d, falsi allarmi %d' % (len(obs), len(exp), len(ok), len(miss), len(fa)))
    print('margine minimo fra azione e ultima barra (min):', min(marg), 'mediano', sorted(marg)[len(marg) // 2])
    print('MANCANTI:', [(str(d), obs[d][0]) for d in miss]); print('FALSI ALLARMI:', [(str(d), exp[d][1]) for d in fa])
    out = ['# ABTG_FestiviGuard: giorni in cui il mercato dell\'oro FTMO chiude in anticipo o per piu di 2 ore',
           '# data;ora_server;ambito;nota   (ora = ora del server del terminale; ambito ORO = magic oro, TUTTI = anche forex; regole in report/CALENDARIO_FESTIVI_CRITERI_2026-12-05.md)']
    fut = {}
    for y in (2026, 2027): fut.update(rules(y))
    for d in sorted(fut):
        if D(2026, 12, 6) <= d <= D(2027, 12, 31) and d.weekday() < 5:
            h, n = fut[d]; amb = 'TUTTI' if d.month == 12 or n.startswith('Giovedi prima') else 'ORO'
            out.append('%s;%s;%s;%s' % (d.strftime('%Y.%m.%d'), h, amb, n))
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mql5/Files/abtg_festivi_calendario.csv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('\n'.join(out))
