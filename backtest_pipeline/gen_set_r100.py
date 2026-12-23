#!/usr/bin/env python3
"""R100: indici USA mai misurati (Nasdaq 10, S&P 500 10 versioni, Dow 5), set di terzi cosi come consegnati dal catalogo del container.
US500b/US500c hanno UseTradingTimeZones=true (finestre in ora broker, famiglia ORB Master): due versioni A (-1 h, ora solare USA) e B (-2 h, ora legale USA) come R75/R97.
Uso: python3 gen_set_r100.py  -> scrive report/UBS_R100_SET.zip, report/UBS_NOTTE/JOBS_R100.csv, report/UBS_NOTTE/R100_ELENCO_2026-12-23.csv"""
import json, os, re, zipfile, csv
S = '/tmp/claude-0/s/543974571352/scratchpad'
cat = json.load(open(S + '/catalogo.json'))
# (chiave, sottostringa del NOME nel catalogo, simbolo clone, TF tester, tipo, nota)
SETS = [
 ('NVA', 'UPDATED_SETS_UBS_V5.0.zip__NAS_VOL_M15_A.set', 'NASUSD_T', 'M15', 'N', 'NAS_VOL_M15_A (volatility)'),
 ('NVB', 'UPDATED_SETS_UBS_V5.0.zip__NAS_VOL_M15_B.set', 'NASUSD_T', 'M15', 'N', 'NAS_VOL_M15_B (volatility)'),
 ('NVC', 'UPDATED_SETS_UBS_V5.0.zip__NAS_VOL_M15_C.set', 'NASUSD_T', 'M15', 'N', 'NAS_VOL_M15_C (volatility)'),
 ('N1A', 'UPDATED_SETS_UBS_V5.0.zip__nas100_H1_A.set', 'NASUSD_T', 'H1', 'N', 'nas100_H1_A'),
 ('N1C', 'UPDATED_SETS_UBS_V5.0.zip__nas100_H1_C.set', 'NASUSD_T', 'H1', 'N', 'nas100_H1_C'),
 ('N1E', 'UPDATED_SETS_UBS_V5.0.zip__nas100_H1_E.set', 'NASUSD_T', 'H1', 'N', 'nas100_H1_E'),
 ('U13', 'UPDATED_SETS_UBS_V5.0.zip__US100_3.set', 'NASUSD_T', 'H1', 'N', 'US100_3 (Indicement H1)'),
 ('B27', '__x__ustec_h1-basa-2-7702-minlot.set', 'NASUSD_T', 'H1', 'N', 'ustec h1 basa-2-7702'),
 ('B10', '__x__ustec_h1-basa-10-7703-minlot.set', 'NASUSD_T', 'H1', 'N', 'ustec h1 basa-10-7703'),
 ('NQ', '__x__NAS100_H1_q_ok.set', 'NASUSD_T', 'H1', 'N', 'NAS100_H1_q_ok (formato 139 parametri, maggio 2025)'),
 ('U5a', 'UPDATED_SETS_UBS_V5.0.zip__US500a.set', 'SPXUSD_T', 'H1', 'N', 'US500a (H1)'),
 ('U5e', 'UPDATED_SETS_UBS_V5.0.zip__US500e.set', 'SPXUSD_T', 'D1', 'N', 'US500e (D1)'),
 ('U5f', 'UPDATED_SETS_UBS_V5.0.zip__US500f.set', 'SPXUSD_T', 'D1', 'N', 'US500f (D1)'),
 ('U5b', 'UPDATED_SETS_UBS_V5.0.zip__US500b.set', 'SPXUSD_T', 'M15', 'O', 'US500b (M15, orari in ora broker)'),
 ('U5c', 'UPDATED_SETS_UBS_V5.0.zip__US500c.set', 'SPXUSD_T', 'M15', 'O', 'US500c (M15, orari in ora broker)'),
 ('S5d', '20260727_wim_schrynemakers__x__d__13_.set', 'SPXUSD_T', 'M15', 'N', 'lettera d US500 (11000/9000, volatility, TF ipotizzato M15)'),
 ('S5e', '20260727_wim_schrynemakers__x__e__11_.set', 'SPXUSD_T', 'M15', 'N', 'lettera e US500 (101000/79000, volatility, TF ipotizzato M15)'),
 ('S5f', '20260727_wim_schrynemakers__x__f__11_.set', 'SPXUSD_T', 'M15', 'N', 'lettera f US500 (101000/81000, volatility, TF ipotizzato M15)'),
 ('U3V', 'Mistermember__x__UBS-US30-M15-U3V12.set', 'U30USD_T', 'M15', 'N', 'UBS-US30-M15-U3V12 (volatility)'),
 ('I3', '20260516_Till__portfolio_test.zip__IND_US30_3.set', 'U30USD_T', 'D1', 'N', 'IND_US30_3 (D1)'),
 ('V3d', '20260723_wim_schrynemakers__x__d__12_.set', 'U30USD_T', 'M15', 'N', 'US30_VOL_M15_d'),
 ('V3f', '20260723_wim_schrynemakers__x__f__10_.set', 'U30USD_T', 'M15', 'N', 'US30_VOL_M15_f'),
 ('V3h', '20260723_wim_schrynemakers__x__h__6_.set', 'U30USD_T', 'M15', 'N', 'US30_VOL_M15_h (volatility, non ORB)'),
]
def rd(b): return b[2:].decode('utf-16-le') if b[:2] == b'\xff\xfe' else b.decode('utf-8', 'replace')
def shift(t, n):
    def f(m):
        h, mi = int(m.group(2)[:2]), int(m.group(2)[3:]); h = (h - n) % 24
        return '%s%02d:%02d' % (m.group(1), h, mi)
    return re.sub(r'^((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)(?:Start|End)=)(\d\d:\d\d)', f, t, flags=re.M)
os.chdir('/home/user/GITHUB/report')
os.makedirs('/tmp/r100set', exist_ok=True)
for f in os.listdir('/tmp/r100set'): os.remove('/tmp/r100set/' + f)
jobs = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']; elenco = ['chiave;file_zip;simbolo;tf;nota;Exit_stop;Exit_limit;Run_Strategy;ST1_Timeframe;magic;tz;file_origine']
for k, sub, sym, tf, ty, nota in SETS:
    c = [x for x in cat if sub in x['name'] and x['Risk'] in ('0', '123', '999', '9999', '')]
    c = [x for x in c if os.path.exists(x['path'])]
    assert c, (k, sub)
    # preferisci Risk 0 e StartLots 0.1
    c.sort(key=lambda x: (x['Risk'] != '0', x['StartLots'] != '0.1', x['name']))
    x = c[0]
    raw = open(x['path'], 'rb').read()
    vers = [(k, raw)] if ty == 'N' else []
    if ty == 'O':
        t = rd(raw)
        for v, n in (('A', 1), ('B', 2)):
            tt = shift(t, n); assert tt != t
            vers.append((k + v, b'\xff\xfe' + tt.encode('utf-16-le')))
    for kk, data in vers:
        fn = kk + '.set'; open('/tmp/r100set/' + fn, 'wb').write(data)
        jobs.append(';'.join((kk + 'M', 'UBS_R100_SET.zip', fn, sym, tf, '2024', '2026.11.13', 'R100_' + kk, '', '1')))
        jobs.append(';'.join((kk + 'T', 'UBS_R100_SET.zip', fn, sym, tf, '2025', '2026.11.13', 'R100_' + kk + '_T', '', '4')))
        elenco.append(';'.join((kk, fn, sym, tf, nota, x['Exit_stop'], x['Exit_limit'], x['Run_Strategy'], x['ST1_Timeframe'], x['EA_MagicNumber'], x['UseTradingTimeZones'], os.path.basename(x['path'])[-70:])))
with zipfile.ZipFile('UBS_R100_SET.zip', 'w', zipfile.ZIP_DEFLATED) as zo:
    for f in sorted(os.listdir('/tmp/r100set')): zo.write('/tmp/r100set/' + f, f)
open('UBS_NOTTE/JOBS_R100.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(jobs) + '\n')
open('UBS_NOTTE/R100_ELENCO_2026-12-23.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(elenco) + '\n')
print(len(jobs) - 1, 'passate', len(os.listdir('/tmp/r100set')), 'set nello zip')
