#!/usr/bin/env python3
"""R88: 6 set NON-ORO mai misurati (pacchetto V9.8 di Wim / community) cosi come consegnati, piu 2 versioni di orologio per GER40_VT_S5 (A = -1 h, B = -2 h:
finestre giornaliere Start/End e RNG_CheckHour spostati come in R75). Uso: gen_set_r88.py <cartella r64x con i set originali> <cartella uscita>"""
import os, re, sys, zipfile, hashlib
src, out = sys.argv[1], sys.argv[2]
SETS = {'EURUSD_i.set': 'Volatility Breakout/EURUSD/EURUSD_i.set',
        'USDJPY_H1_SL30.set': 'Breakout_Support_Resistance/Advanced Scalper/usdjpy_H1_SL30.set',
        'US500_M15_U5W10.set': 'Client sets/Till/UBS-US500-M15-U5W10.set',
        'XTI_H2_XT207.set': 'Client sets/Till/UBS-XTIUSD-H2-XT207.set',
        'XTI_H1_XTO06.set': 'Client sets/Till/9637043_Till_UBS-XTIUSD-H1-XTO06.set'}
GER = 'Client sets/BK/9637020_BK_C__Users_basju_Documents_Projects_strategy_GER40_VT_GER40_S5.set'
def rd(b): return b[2:].decode('utf-16-le') if b[:2] == b'\xff\xfe' else b.decode('utf-8')
def wr(p, t): open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
def shift(t, n):
    def f(m):
        h, mi = int(m.group(2)[:2]), int(m.group(2)[3:]); return '%s%02d:%02d' % (m.group(1), (h - n) % 24, mi)
    t2 = re.sub(r'^((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)(?:Start|End)=)(\d\d:\d\d)', f, t, flags=re.M)
    t3, k = re.subn(r'^(RNG_CheckHour=)(\d+)', lambda m: m.group(1) + str((int(m.group(2)) - n) % 24), t2, flags=re.M); assert k == 1
    return t3
os.makedirs(out, exist_ok=True)
for k, rel in SETS.items():
    b = open(os.path.join(src, rel), 'rb').read(); assert b[:2] == b'\xff\xfe', k
    open(os.path.join(out, k), 'wb').write(b); print(k, hashlib.md5(b).hexdigest())
t = rd(open(os.path.join(src, GER), 'rb').read())
print('GER40 orig MondayStart', re.findall(r'^MondayStart=(\S+)', t, flags=re.M), 'RNG_CheckHour', re.findall(r'^RNG_CheckHour=(\S+)', t, flags=re.M))
for v, n in (('A', 1), ('B', 2)):
    tt = shift(t, n); assert tt != t
    wr(os.path.join(out, 'GER40_VT_S5_%s.set' % v), tt)
    print('GER40', v, re.findall(r'^MondayStart=(\S+)', tt, flags=re.M), re.findall(r'^MondayEnd=(\S+)', tt, flags=re.M), re.findall(r'^RNG_CheckHour=(\S+)', tt, flags=re.M), re.findall(r'^FridayEnd=(\S+)', tt, flags=re.M))
zp = os.path.join(os.path.dirname(os.path.abspath(out.rstrip('/'))), 'UBS_R88_SET.zip')
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as zo:
    for f in sorted(os.listdir(out)): zo.write(os.path.join(out, f), f)
print(sorted(os.listdir(out)), zp)
