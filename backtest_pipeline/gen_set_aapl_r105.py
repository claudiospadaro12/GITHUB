#!/usr/bin/env python3
"""R105: AAPP07 (AAPL H1) con l'OROLOGIO CORRETTO. Le finestre Mon-Fri del set (16:30-22:45, Time_Source=2 = ora broker) sono scritte per un server NY+7 (IC/FTMO): 16:30 = 09:30 NY, 22:45 = 15:45 NY.
Il BCM e GMT+1 fisso: NY+6 con ora solare USA (versione A = -1 h: 15:30-21:45), NY+5 con ora legale USA (versione B = -2 h: 14:30-20:45). Sabato/domenica 00:00-00:01 NON si toccano.
Uso: gen_set_aapl_r105.py <UBS_R104_SET.zip> -> scrive report/UBS_R105_SET.zip con AAPP07_A.set e AAPP07_B.set (stessa codifica UTF-16 dell'originale)."""
import re, sys, zipfile, os
src = sys.argv[1]
z = zipfile.ZipFile(src); b = z.read('AAPP07.set')
t = b[2:].decode('utf-16-le')
def shift(t, n):
    def f(m):
        h, mi = int(m.group(2)[:2]), int(m.group(2)[3:]); h = (h - n) % 24
        return '%s%02d:%02d' % (m.group(1), h, mi)
    return re.sub(r'^((?:Monday|Tuesday|Wednesday|Thursday|Friday)(?:Start|End)=)(\d\d:\d\d)', f, t_, flags=re.M)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../report/UBS_R105_SET.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zo:
    for v, n in (('A', 1), ('B', 2)):
        t_ = t; tt = shift(t, n); assert tt != t
        d = [l for l, m in zip(tt.splitlines(), t.splitlines()) if l != m]
        assert len(d) == 10, len(d)          # 5 giorni x (Start, End)
        zo.writestr('AAPP07_%s.set' % v, b'\xff\xfe' + tt.encode('utf-16-le'))
        print(v, d[:2], d[-2:])
print(out)
