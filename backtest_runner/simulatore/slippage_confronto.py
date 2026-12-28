"""Confronto dello slippage fra due conti (FTMO e reale BCM) dai CSV di ABTG_SlippageExport.
Uso: python3 -I slippage_confronto.py <csv_ftmo> <csv_reale> [out_prefix]
Solo libreria standard. Slippage = peggio del prezzo richiesto, in unita di prezzo, in punti base (bps) del prezzo e in unita di spread.
"""
import sys, csv, random, statistics as st
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
random.seed(11)
NY = ZoneInfo('America/New_York')

def f(x):
    try: return float(x)
    except: return 0.0

def utc_ftmo(ts):  # server FTMO = New York + 7 h  ->  utc = server - 7h - offsetNY(utc)
    loc = datetime.strptime(ts[:19], '%Y.%m.%d %H:%M:%S')
    u = loc - timedelta(hours=2)
    for _ in range(3):
        u = loc - timedelta(hours=7) - u.replace(tzinfo=timezone.utc).astimezone(NY).utcoffset()
    return u

def utc_bcm(ts):  # BCM = UTC+1 fisso
    return datetime.strptime(ts[:19], '%Y.%m.%d %H:%M:%S') - timedelta(hours=1)

def carica(path, conv):
    rows = list(csv.DictReader(open(path, encoding='latin-1'), delimiter=';'))
    ent, sl, tp = [], [], []
    for r in rows:
        if not r['simbolo']: continue
        buy = (r['tipo_deal'] == '0'); en = r['entry']; opx = f(r['ord_prezzo']); px = f(r['prezzo_deal'])
        ot = r['ord_tipo']; rs = r['reason']
        if en == '0' and ot in ('4', '5', '6', '7') and opx > 0:
            adv = (px - opx) if buy else (opx - px)
            d = dict(sym=r['simbolo'], t=r['tempo_server'], utc=conv(r['tempo_server']), mag=r['magic'], buy=buy, opx=opx, px=px, adv=adv,
                     bps=adv / px * 1e4, tick=int(f(r['tick_n'])), vol=f(r['volume']))
            if d['tick'] > 0:
                trig = f(r['trig_ask']) if buy else f(r['trig_bid'])
                spr = f(r['trig_ask']) - f(r['trig_bid'])
                if trig > 0:
                    d['gap'] = (trig - opx) if buy else (opx - trig); d['post'] = adv - d['gap']
                    d['spr'] = spr; d['rit'] = int(f(r['ritardo_ms']))
                    d['adv_spr'] = adv / spr if spr > 0 else None
            ent.append(d)
        if en == '1' and rs in ('4', '5') and f(r['ord_prezzo']) > 0:
            adv = (px - f(r['ord_prezzo'])) if buy else (f(r['ord_prezzo']) - px)
            (sl if rs == '4' else tp).append(dict(sym=r['simbolo'], t=r['tempo_server'], mag=r['magic'], adv=adv, bps=adv / px * 1e4))
    comm = collections_comm(rows)
    return rows, ent, sl, tp, comm

def collections_comm(rows):
    out = {}
    for r in rows:
        if r['tipo_deal'] in ('0', '1') and f(r['volume']) > 0 and r['simbolo']:
            out.setdefault(r['simbolo'], []).append(abs(f(r['commissione'])) / f(r['volume']))
    return {k: st.median(v) for k, v in out.items() if v}

def ci_diff(a, b, fn=st.median, n=5000):
    if not a or not b: return None
    ds = sorted(fn(random.choices(a, k=len(a))) - fn(random.choices(b, k=len(b))) for _ in range(n))
    return ds[int(0.05 * n)], ds[int(0.95 * n)]

def ci1(v, fn=st.median, n=5000):
    b = sorted(fn(random.choices(v, k=len(v))) for _ in range(n)); return b[int(0.05 * n)], b[int(0.95 * n)]

def main():
    a_path, b_path = sys.argv[1], sys.argv[2]
    pref = sys.argv[3] if len(sys.argv) > 3 else None
    rowsA, entA, slA, tpA, cA = carica(a_path, utc_ftmo)
    rowsB, entB, slB, tpB, cB = carica(b_path, utc_bcm)
    out = []
    def P(s=''):
        print(s); out.append(s)
    P('CONFRONTO SLIPPAGE  FTMO (A)  contro  REALE BCM (B)')
    P('deal letti A %d, B %d; ingressi stop A %d, B %d; uscite SL A %d, B %d; uscite TP A %d, B %d' % (len(rowsA), len(rowsB), len(entA), len(entB), len(slA), len(slB), len(tpA), len(tpB)))
    syms = sorted(set(d['sym'] for d in entA) | set(d['sym'] for d in entB))
    P('\nINGRESSI SU ORDINE STOP  (adv = peggio del prezzo richiesto; bps = punti base del prezzo)')
    P('simbolo      conto  n  media_bps  mediana_bps  IC90 mediana (bps)   mediana adv  n_con_tick  mediana ritardo ms  spread_mediano')
    verdetti = []
    for s in syms:
        va = [d for d in entA if d['sym'] == s]; vb = [d for d in entB if d['sym'] == s]
        for nome, v in (('FTMO', va), ('REALE', vb)):
            if not v: P('%-12s %-6s 0' % (s, nome)); continue
            b = [d['bps'] for d in v]; lo, hi = ci1(b) if len(b) >= 3 else (float('nan'), float('nan'))
            ti = [d for d in v if 'gap' in d]
            rit = st.median(d['rit'] for d in ti) if ti else float('nan'); sp = st.median(d['spr'] for d in ti) if ti else float('nan')
            P('%-12s %-6s %2d  %8.2f  %10.2f   (%7.2f, %7.2f)  %10.3f  %9d  %14.0f  %14.3f' % (s, nome, len(v), st.mean(b), st.median(b), lo, hi, st.median(d['adv'] for d in v), len(ti), rit, sp))
        if len(va) >= 8 and len(vb) >= 8:
            ba = [d['bps'] for d in va]; bb = [d['bps'] for d in vb]
            ci = ci_diff(ba, bb); ma, mb = st.median(ba), st.median(bb)
            ratio = (ma / mb) if mb > 0 else float('inf')
            if ci[0] > 0 and ratio >= 1.5: v = 'FTMO PEGGIORE (differenza mediana %.2f bps, IC90 %.2f..%.2f, rapporto %.1f)' % (ma - mb, ci[0], ci[1], ratio)
            elif ci[1] < 0 and (1 / ratio if ratio > 0 else 9) >= 1.5: v = 'REALE PEGGIORE (differenza %.2f bps, IC90 %.2f..%.2f)' % (ma - mb, ci[0], ci[1])
            else: v = 'NESSUNA DIFFERENZA DIMOSTRATA (differenza %.2f bps, IC90 %.2f..%.2f, rapporto %.1f)' % (ma - mb, ci[0], ci[1], ratio)
        else:
            v = 'NON DECIDIBILE (servono >= 8 ingressi stop per conto: A %d, B %d)' % (len(va), len(vb))
        verdetti.append((s, v)); P('   >> %s: %s' % (s, v))
    P('\nUSCITE SU STOP LOSS (bps; n)')
    for s in sorted(set(d['sym'] for d in slA) | set(d['sym'] for d in slB)):
        for nome, L in (('FTMO', slA), ('REALE', slB)):
            v = [d['bps'] for d in L if d['sym'] == s]
            if v: P('  %-12s %-6s n=%2d media %.2f mediana %.2f max %.2f bps' % (s, nome, len(v), st.mean(v), st.median(v), max(v)))
    P('\nCOMMISSIONE mediana per lotto (valuta conto)')
    for s in sorted(set(cA) | set(cB)):
        P('  %-12s FTMO %s   REALE %s' % (s, ('%.3f' % cA[s]) if s in cA else '-', ('%.3f' % cB[s]) if s in cB else '-'))
    # eventi appaiati: stesso simbolo, stessa direzione, fill entro 120 s (convertiti in UTC)
    P('\nEVENTI APPAIATI (stesso simbolo e verso, fill entro 120 s in UTC): slippage in bps A contro B')
    coppie = []; usati = set()
    for da in entA:
        best = None
        for i, db in enumerate(entB):
            if i in usati or da['sym'] != db['sym'] or da['buy'] != db['buy']: continue
            dt = abs((da['utc'] - db['utc']).total_seconds())
            if dt <= 120 and (best is None or dt < best[0]): best = (dt, i, db)
        if best: usati.add(best[1]); coppie.append((da, best[2], best[0]))
    if coppie:
        for da, db, dt in coppie: P('  %-8s %s  FTMO adv %.3f (%.2f bps) | REALE adv %.3f (%.2f bps)  dt %.0f s' % (da['sym'], da['t'], da['adv'], da['bps'], db['adv'], db['bps'], dt))
        diffs = [da['bps'] - db['bps'] for da, db, _ in coppie]
        P('  coppie %d, differenza media FTMO-REALE %.2f bps%s' % (len(coppie), st.mean(diffs), ' (>= 5 coppie: lettura valida)' if len(coppie) >= 5 else ' (< 5 coppie: solo descrittivo)'))
    else:
        P('  nessuna coppia')
    if pref:
        open(pref + '_RISULTATI.txt', 'w', encoding='utf-8').write('\n'.join(out))
        with open(pref + '_INGRESSI.csv', 'w', encoding='utf-8') as fh:
            fh.write('conto;simbolo;tempo_server;magic;verso;prezzo_ordine;prezzo_fill;adv;bps;gap;post;ritardo_ms;spread\n')
            for nome, L in (('FTMO', entA), ('REALE', entB)):
                for d in L: fh.write('%s;%s;%s;%s;%s;%.5f;%.5f;%.5f;%.3f;%s;%s;%s;%s\n' % (nome, d['sym'], d['t'], d['mag'], 'buy' if d['buy'] else 'sell', d['opx'], d['px'], d['adv'], d['bps'], d.get('gap', ''), d.get('post', ''), d.get('rit', ''), d.get('spr', '')))

if __name__ == '__main__': main()
