# -*- coding: utf-8 -*-
"""Riassunto giornaliero (UTC) dei CSV M1 IDX_<TAG>_<anno>.csv (ts_ms,o,h,l,c,...).
Uso: python idx_giornaliero.py <cartella_csv> <cartella_uscita> [TAG,TAG,...]
Scrive IDX_GIORNALIERO_<TAG>.csv: data;righe;prima_min;ultima_min;open;high;low;close
Sola lettura dei dati; nessuna rete."""
import sys, os, glob, datetime

def main():
    src, out = sys.argv[1], sys.argv[2]
    tags = sys.argv[3].split(',') if len(sys.argv) > 3 else ['DAX', 'DOW', 'NDX', 'SPX']
    os.makedirs(out, exist_ok=True)
    for tag in tags:
        files = sorted(glob.glob(os.path.join(src, 'IDX_%s_*.csv' % tag)))
        days = {}
        for fn in files:
            with open(fn, 'r', encoding='utf-8', errors='replace') as f:
                for line in f:
                    p = line.split(',')
                    if len(p) < 5:
                        continue
                    try:
                        ts = int(p[0]); o = float(p[1]); h = float(p[2]); l = float(p[3]); c = float(p[4])
                    except ValueError:
                        continue
                    d = ts // 86400000
                    m = (ts % 86400000) // 60000
                    x = days.get(d)
                    if x is None:
                        days[d] = [1, m, m, o, h, l, c, ts]
                    else:
                        x[0] += 1
                        if m < x[1]:
                            x[1] = m; x[3] = o
                        if m >= x[2]:
                            x[2] = m; x[6] = c
                        if h > x[4]: x[4] = h
                        if l < x[5]: x[5] = l
        dest = os.path.join(out, 'IDX_GIORNALIERO_%s.csv' % tag)
        with open(dest, 'w', encoding='utf-8') as g:
            g.write('data;righe;prima_min;ultima_min;open;high;low;close\n')
            for d in sorted(days):
                x = days[d]
                dt = datetime.date(1970, 1, 1) + datetime.timedelta(days=d)
                g.write('%s;%d;%d;%d;%s;%s;%s;%s\n' % (dt.isoformat(), x[0], x[1], x[2], x[3], x[4], x[5], x[6]))
        print(tag, len(files), 'file', len(days), 'giorni ->', dest)

main()
