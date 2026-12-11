#!/usr/bin/env python3
"""R37: set NOSTRI PROP/MEDIO/ALTO degli 8 set oro utilizzabili di R34A non ancora trattati (GinoLeoPro/Rush gia fatti).
Cambiano SOLO: EA_MagicNumber, EA_Comment, StartLots (v1 = 0,1 x obiettivo DD / DD R34A riportato a 80.000), VirtualSL_Safety_Hardstop_dist (1,5 x Exit_stop),
UseTradingTimeZones/KillPending/KillOpen = true e FridayEnd 20:30 (BCM) / 21:30 (cartella FTMO). Nomi definitivi di Claudio (08/12): ClauOro, StefyGold, ArtuGolden (commento ArtùGolden), MaxGold; gli altri 4 PROVVISORI."""
import csv, os, re, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
S = '/tmp/claude-0/r34/s/'
SETS = [('ArtuGolden', 'XAUUSD_D1_up2k_kp_goldnew_a_32401'), ('ZoeGoldie', 'XAUUSD_D1_22y2k_kp_goldnew_c_32403'), ('StefyGold', 'XAUUSD_H1_ndre_h'),
        ('GoldHarbor', 'XAUUSD_D1_v7_liveport_d'), ('MaxGold', 'XAUUSD_H1_up2k_kp_goldreaper_8006'), ('ClauOro', 'XAUUSD_Zairex_c'),
        ('GoldReap05', 'XAUUSD_H1_22y2k_kp_goldreaper_8005'), ('DayGoldie', 'XAUUSD_D1_daytradepro_main')]
COMM = {'ArtuGolden': 'Art\u00f9Golden'}  # commento con accento (scelta di Claudio 08/12); nomi file ASCII
R = {r['set']: r for r in csv.DictReader(open('report/UBS_NOTTE/RISULTATI_R34A_2026-12-07.csv'), delimiter=';')}
def setv(t, key, val):
    pat = re.compile(r'^(' + re.escape(key) + r'=)([^|\r\n]*)', re.M)
    assert len(pat.findall(t)) == 1, key
    return pat.sub(lambda m: m.group(1) + str(val), t)
def get(t, key): return re.search(r'^' + re.escape(key) + r'=([^|\r\n]*)', t, re.M).group(1)
def wr(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b'\xff\xfe' + t.encode('utf-16-le'))
os.makedirs('forward_demo/R37_SET_NOSTRI/FTMO', exist_ok=True)
rows = []; test = '/tmp/claude-0/r37/testsets'; os.makedirs(test, exist_ok=True)
for i, (nome, f) in enumerate(SETS, 1):
    t = open(S + f + '.set', 'rb').read().decode('utf-16')
    key = [k for k in R if k.endswith(f.replace('XAUUSD_', ''))]; assert len(key) == 1, (f, key)
    dd80 = float(R[key[0]]['ddmax']) * 100000 / 80000.0
    stop = float(get(t, 'Exit_stop')); assert get(t, 'useVirtualStops') == '1'
    hard = int(round(stop * 1.5 / 50.0) * 50)
    for j, (prof, tgt) in enumerate((('PROP', 3), ('MEDIO', 6), ('ALTO', 10)), 1):
        lots = round(0.1 * tgt / dd80, 2); lots = max(lots, 0.01)
        x = setv(t, 'EA_MagicNumber', 992000 + 10 * i + j); x = setv(x, 'EA_Comment', '%s %s' % (COMM.get(nome, nome), prof))
        x = setv(x, 'Risk', '0'); x = setv(x, 'StartLots', '%.2f' % lots); x = setv(x, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % hard)
        for k in ('UseTradingTimeZones', 'KillPending', 'KillOpen'): x = setv(x, k, 'true')
        assert get(x, 'Time_Source') == '2'
        wr('forward_demo/R37_SET_NOSTRI/%s_%s.set' % (nome, prof), setv(x, 'FridayEnd', '20:30'))
        wr('forward_demo/R37_SET_NOSTRI/FTMO/%s_%s.set' % (nome, prof), setv(x, 'FridayEnd', '21:30'))
        if prof == 'MEDIO':   # controllo: solo hard SL, senza chiusura del venerdi (le altre regole come l'originale)
            h = setv(t, 'EA_MagicNumber', 992000 + 10 * i + j); h = setv(h, 'EA_Comment', '%s %s' % (COMM.get(nome, nome), prof))
            h = setv(h, 'Risk', '0'); h = setv(h, 'StartLots', '%.2f' % lots); h = setv(h, 'VirtualSL_Safety_Hardstop_dist', '%d.00000000' % hard)
            wr('%s/TEST_%s_MEDIO_H.set' % (test, nome), h)
        rows.append((nome, prof, 992000 + 10 * i + j, '%.2f' % lots, hard))
with open('report/UBS_NOTTE/R37_SET_NOSTRI_PROFILI_2026-12-07.csv', 'w', newline='\n') as fo:
    fo.write('set;profilo;magic;StartLots_v1;hard_sl\n'); fo.write('\n'.join(';'.join(map(str, r)) for r in rows) + '\n')
# zip per il tester
zp = 'report/UBS_R37_SET.zip'
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, _ in SETS:
        for p in ('PROP', 'MEDIO', 'ALTO'): z.write('forward_demo/R37_SET_NOSTRI/%s_%s.set' % (n, p), '%s_%s.set' % (n, p))
        z.write('%s/TEST_%s_MEDIO_H.set' % (test, n), 'TEST_%s_MEDIO_H.set' % n)
print(len(rows), 'set creati'); [print(r) for r in rows[:6]]
