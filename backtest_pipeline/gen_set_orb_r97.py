#!/usr/bin/env python3
"""R97: i 7 set ORB Master rimasti (DAX_M15_f, US500_M15_a/d, USTEC_M15_g, US30_M15_c/f/h, pacchetto V9.8 di Wim) con l'OROLOGIO CORRETTO.
Le finestre orarie dei set (Time_Source=2 = ora del broker) sono scritte per un server tipo IC/FTMO: GMT+2 con ora solare USA, GMT+3 con ora legale USA (= New York +7).
Il BCM e GMT+1 fisso: stessa finestra = orari -1 h con ora solare USA (versione A), -2 h con ora legale USA (versione B). Si lanciano entrambe sull'intero periodo
e in analisi si tengono i trade della versione giusta per data (cambio ora USA). Uso: gen_set_orb_r75.py <UPDATED_SETS_UBS_V9.8_5.zip> <cartella uscita>"""
import os, re, sys, zipfile
src, out = sys.argv[1], sys.argv[2]
SETS = {'DAXf': 'DAX_M15_f.set', 'US5a': 'US500_M15_a.set', 'US5d': 'US500_M15_d.set', 'UTEg': 'USTEC_M15_g.set', 'US3c': 'US30_M15_c.set', 'US3f': 'US30_M15_f.set', 'US3h': 'US30_M15_h.set'}
def rd(b): return b[2:].decode('utf-16-le') if b[:2] == b'\xff\xfe' else b.decode('utf-8')
def shift(t, n):
    def f(m):
        h, mi = int(m.group(2)[:2]), int(m.group(2)[3:]); h = (h - n) % 24
        return '%s%02d:%02d' % (m.group(1), h, mi)
    return re.sub(r'^((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)(?:Start|End)=)(\d\d:\d\d)', f, t, flags=re.M)
z = zipfile.ZipFile(src); os.makedirs(out, exist_ok=True)
for k, fn in SETS.items():
    c = [i for i in z.infolist() if i.filename.replace('\\', '/').endswith('ORB Master/' + fn)]
    assert len(c) == 1, (fn, len(c))
    t = rd(z.read(c[0]))
    ws = re.findall(r'^(?:Monday|Wednesday|Friday)(?:Start|End)=(\S+)', t, flags=re.M)
    for v, n in (('A', 1), ('B', 2)):
        tt = shift(t, n); assert tt != t
        open('%s/%s_%s.set' % (out, k, v), 'wb').write(b'\xff\xfe' + tt.encode('utf-16-le'))
    print(k, 'finestre originali', ws[:2], '-> A', re.findall(r'^MondayStart=(\S+)', shift(t, 1), flags=re.M), 'B', re.findall(r'^MondayStart=(\S+)', shift(t, 2), flags=re.M))
zp = os.path.join(os.path.dirname(out.rstrip('/')), 'UBS_R97_SET.zip')
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as zo:
    for f in sorted(os.listdir(out)): zo.write(os.path.join(out, f), f)
print(sorted(os.listdir(out)), zp)
