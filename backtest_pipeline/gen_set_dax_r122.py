#!/usr/bin/env python3
"""R122: set nostri DaxZoe (DAX_M15_a di Wim, ORB Master DAX) PROP/MEDIO/ALTO -> report/UBS_R122_SET.zip (per il tester BCM, versioni A/B) e forward_demo/DAXZOE_SET/ (FTMO, orari originali).
Dal set originale cambiano SOLO: EA_MagicNumber (998011/12/13), EA_Comment ('DaxZoe PROP/MEDIO/ALTO', NOME PROVVISORIO), StartLots v1, VirtualSL_Safety_Hardstop_dist (1,5 x Exit_stop, non testabile nel tester);
la variante K = MEDIO con KillOpen=true (domanda: chiude davvero ogni giorno a fine finestra?). N = originale byte-identico (controllo = R75/R121)."""
import os, re, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(b): assert b[:2] == b'\xff\xfe'; return b[2:].decode('utf-16-le')
def wr(t): return b'\xff\xfe' + t.encode('utf-16-le')
def setv(t, k, v):
    p = re.compile(r'^(' + re.escape(k) + r'=)([^|\r\n]*)', re.M); assert len(p.findall(t)) == 1, k
    return p.sub(lambda m: m.group(1) + v, t)
def shift(t, n):
    def f(m):
        h, mi = int(m.group(2)[:2]), int(m.group(2)[3:]); return '%s%02d:%02d' % (m.group(1), (h + n) % 24, mi)
    return re.sub(r'^((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)(?:Start|End)=)(\d\d:\d\d)', f, t, flags=re.M)
z = zipfile.ZipFile('report/UBS_R121_SET.zip')
base = {v: rd(z.read('DAXa_%s.set' % v)) for v in 'AB'}
DD0 = 150.97                       # DD equity a 0,1 lotti, R75 DAX_a 1 minuto 2024-26
PROF = {'PROP': (3, 998011), 'MEDIO': (6, 998012), 'ALTO': (10, 998013)}
LOT = {k: round(0.1 * (o / 100.0 * 80000) / DD0, 1) for k, (o, m) in PROF.items()}
ex = int(re.search(r'^Exit_stop=(\d+)', base['A'], re.M).group(1)); HARD = str(int(ex * 1.5))
def mk(t, prof, kill=False):
    o, mg = PROF[prof]
    t = setv(t, 'EA_MagicNumber', str(mg)); t = setv(t, 'EA_Comment', 'DaxZoe ' + prof)
    t = setv(t, 'StartLots', str(LOT[prof])); t = setv(t, 'VirtualSL_Safety_Hardstop_dist', HARD)
    if kill: t = setv(t, 'KillOpen', 'true')
    return t
out = {}
for v in 'AB':
    out['DaxA_N_%s.set' % v] = base[v]
    for p in PROF: out['DaxA_%s_%s.set' % (p[0] if p != 'ALTO' else 'H', v)] = mk(base[v], p)
    out['DaxA_K_%s.set' % v] = mk(base[v], 'MEDIO', kill=True)
os.makedirs('forward_demo/DAXZOE_SET/FTMO', exist_ok=True)
for p in PROF:
    t = shift(mk(base['A'], p), 1)            # A = orari BCM ora solare USA; +1 h = orari originali (ora server tipo IC/FTMO, NY+7)
    open('forward_demo/DAXZOE_SET/DaxZoe_%s.set' % p, 'wb').write(wr(mk(base['A'], p)))
    t = setv(t, 'ForceSymbol', 'GER40.cash')   # PROVVISORIO: simbolo FTMO da verificare con le specifiche
    open('forward_demo/DAXZOE_SET/FTMO/DaxZoe_%s_FTMO.set' % p, 'wb').write(wr(t))
os.remove('forward_demo/DAXZOE_SET/DaxZoe_PROP.set'); os.remove('forward_demo/DAXZOE_SET/DaxZoe_MEDIO.set'); os.remove('forward_demo/DAXZOE_SET/DaxZoe_ALTO.set')
with zipfile.ZipFile('report/UBS_R122_SET.zip', 'w', zipfile.ZIP_DEFLATED) as zo:
    for n, t in sorted(out.items()): zo.writestr(n, wr(t) if isinstance(t, str) else t)
print('StartLots', LOT, 'hard SL', HARD, sorted(out))
