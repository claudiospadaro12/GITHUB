#!/usr/bin/env python3
"""R30: 8 set di prima fascia per gli indici (pacchetto V9.8 di Wim). I 4 set con finestre orarie (DAX_M15_a/c, US500_M15_c, USTEC_M15_a: Time_Source=2 = ora del BROKER)
sono scritti per un server con l'ora della sede (DAX 09:00 = apertura CET). BCM e GMT+1 fisso: d'estate l'apertura e 1 ora PRIMA sul server. Si preparano due versioni: W = set originale (valida con ora solare), S = tutti gli orari -1 ora
(valida con ora legale: Europa per il DAX, USA per US500/USTEC). Si lancia ogni versione su tutto il periodo e nell'analisi si tengono le operazioni della versione giusta per stagione (apertura)."""
import os, re, zipfile
B = '/tmp/claude-0/upd98/'
SETS = {  # chiave: (file, simbolo clone, tf, gruppo-stagione)
 'DAXa': (B + 'Breakout_Support_Resistance/ORB Master/DAX_M15_a.set', 'D30EUR_T', 'M15', 'EU'),
 'DAXc': (B + 'Breakout_Support_Resistance/ORB Master/DAX_M15_c.set', 'D30EUR_T', 'M15', 'EU'),
 'US5c': (B + 'Breakout_Support_Resistance/ORB Master/US500_M15_c.set', 'SPXUSD_T', 'M15', 'US'),
 'UTEa': (B + 'Breakout_Support_Resistance/ORB Master/USTEC_M15_a.set', 'NASUSD_T', 'M15', 'US'),
 'V5a':  (B + 'Volatility Breakout/US500/VolUS500_a.set', 'SPXUSD_T', 'M15', None),
 'V5c':  (B + 'Volatility Breakout/US500/VolUS500_c.set', 'SPXUSD_T', 'M15', None),
 'NaL':  (B + 'Breakout_Support_Resistance/Other sets/NAS100/nas100_H1_L.set', 'NASUSD_T', 'H1', None),
 'NaG':  (B + 'Breakout_Support_Resistance/Other sets/NAS100/nas100_H1_G.set', 'NASUSD_T', 'H1', None)}
def rd(p):
    b = open(p, 'rb').read(); return (b[2:].decode('utf-16-le') if b[:2] == b'\xff\xfe' else b.decode('utf-8'))
def shift(t):
    def f(m):
        h, mi = int(m.group(2)[:2]), int(m.group(2)[3:]); h = (h - 1) % 24
        return '%s%02d:%02d' % (m.group(1), h, mi)
    return re.sub(r'^((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)(?:Start|End)=)(\d\d:\d\d)', f, t, flags=re.M)
d = '/tmp/claude-0/r30/sets'; os.makedirs(d, exist_ok=True)
for k, (p, sym, tf, g) in SETS.items():
    t = rd(p)
    versions = {'W': t, 'S': shift(t)} if g else {'N': t}
    for v, tt in versions.items():
        if v == 'S': assert tt != t
        open('%s/%s_%s.set' % (d, k, v), 'wb').write(b'\xff\xfe' + tt.encode('utf-16-le'))
zp = '/tmp/claude-0/r30/UBS_R30_SET.zip'
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(d)): z.write(os.path.join(d, f), f)
print(sorted(os.listdir(d)), zp)
