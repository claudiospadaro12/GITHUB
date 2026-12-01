#!/usr/bin/env python3
"""EA FACTORY, Modulo 2: genera un EA .mq5 (+ .set) da una specifica JSON, usando Engine.mqh + Blocks.mqh + PropFirmShield.mqh.
Uso: python3 mql5_generator.py specs/NOME.json [cartella_uscita]
Regole imposte (il generatore RIFIUTA la specifica se violate): SL fisico (exit.stop_atr > 0), al massimo 6 parametri liberi (tunable),
magic univoco fra le specifiche, nessuna parola di martingala/griglia/recovery, solo blocchi della libreria."""
import json, sys, os, re, hashlib, glob
TF = {'M1':'PERIOD_M1','M5':'PERIOD_M5','M15':'PERIOD_M15','M30':'PERIOD_M30','H1':'PERIOD_H1','H4':'PERIOD_H4','D1':'PERIOD_D1','W1':'PERIOD_W1'}
ENTRY = {'donchian':'EAF_E_DONCHIAN','rsi':'EAF_E_RSI','ibs':'EAF_E_IBS'}
FILT = {'trend_ema':'EAF_F_TREND_EMA','volrel':'EAF_F_VOLREL','dow':'EAF_F_DOW','compression':'EAF_F_COMPRESSION','hour':'EAF_F_HOUR'}
VIETATE = ('martingal','grid','griglia','recovery','averag','hedge_recover')
MAXPARAM = 6
HERE = os.path.dirname(os.path.abspath(__file__))

def fmt(v):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, int): return str(v)
    return repr(float(v))

def get(spec, path):
    cur = spec
    for k in path.split('.'):
        cur = cur[int(k[1:])] if re.fullmatch(r'f\d', k) and isinstance(cur, list) else cur[k]
    return cur

def valida(spec, altri_magic=()):
    txt = json.dumps(spec).lower()
    for w in VIETATE:
        if w in txt: raise ValueError('parola vietata nella specifica: ' + w)
    for k in ('name', 'magic', 'main', 'entry', 'exit'):
        if k not in spec: raise ValueError('manca ' + k)
    if not re.fullmatch(r'[A-Za-z0-9_]{3,40}', spec['name']): raise ValueError('nome non valido')
    if spec['main']['tf'] not in TF: raise ValueError('timeframe sconosciuto')
    if spec['entry']['type'] not in ENTRY: raise ValueError('ingresso sconosciuto')
    if not (spec['exit'].get('stop_atr', 0) > 0): raise ValueError('SL fisico obbligatorio: exit.stop_atr > 0')
    if spec['exit'].get('trail_atr', 0) < 0 or spec['exit'].get('tp_r', 0) < 0 or spec['exit'].get('time_bars', 0) < 0: raise ValueError('uscite negative')
    if len(spec.get('filters', [])) > 3: raise ValueError('massimo 3 filtri')
    for f in spec.get('filters', []):
        if f['type'] not in FILT: raise ValueError('filtro sconosciuto ' + f['type'])
        if f.get('tf', 'D1') not in TF: raise ValueError('timeframe filtro')
    tun = spec.get('tunable', [])
    if len(tun) > MAXPARAM: raise ValueError('parametri liberi %d > %d (anti-overfitting)' % (len(tun), MAXPARAM))
    if spec['magic'] in altri_magic: raise ValueError('magic duplicato')
    for t in tun: get(spec, t)
    return True

def nome_input(path):
    m = {'entry.n':'InpEntryN','entry.p1':'InpEntryP1','entry.p2':'InpEntryP2','exit.stop_atr':'InpStopAtr','exit.trail_atr':'InpTrailAtr','exit.tp_r':'InpTpR','exit.time_bars':'InpTimeBars'}
    if path in m: return m[path]
    mm = re.fullmatch(r'filters\.f(\d)\.(period|lookback|p1|p2)', path)
    if mm: return 'InpF%s%s' % (mm.group(1), mm.group(2).capitalize())
    raise ValueError('parametro libero non riconosciuto: ' + path)

def genera(spec):
    spec = json.loads(json.dumps(spec))
    # alias per i filtri: filters.f0.period ecc.
    inputs = {}; tipo = {}
    def val(path, v):
        if path in spec.get('tunable', []):
            nm = nome_input(path); inputs[nm] = v; return nm
        return fmt(v)
    e = spec['entry']; x = spec['exit']; mn = spec['main']
    righe_init = []
    righe_init.append('g_eng.SetMain(%s,%s);' % (TF[mn['tf']], fmt(mn.get('atr_period', 14))))
    righe_init.append('g_eng.SetEntry(%s,%s,%s,%s);' % (ENTRY[e['type']], val('entry.n', e.get('n', 0)), val('entry.p1', e.get('p1', 0.0)), val('entry.p2', e.get('p2', 0.0))))
    righe_init.append('g_eng.SetExit(%s,%s,%s,%s);' % (val('exit.stop_atr', x['stop_atr']), val('exit.trail_atr', x.get('trail_atr', 0.0)), val('exit.tp_r', x.get('tp_r', 0.0)), val('exit.time_bars', x.get('time_bars', 0))))
    sd = spec.get('sides', {'long': True, 'short': False})
    righe_init.append('g_eng.SetSides(%s,%s);' % (fmt(sd.get('long', True)), fmt(sd.get('short', False))))
    righe_init.append('g_eng.SetReentry(%s);' % fmt(spec.get('reentry', 0)))
    righe_init.append('g_eng.SetWaitAfterExit(%s);' % fmt(spec.get('wait_after_exit', True)))
    for i, f in enumerate(spec.get('filters', [])):
        pre = 'filters.f%d.' % i
        righe_init.append('g_eng.SetFilter(%d,%s,%s,%s,%s,%s,%s);' % (i, FILT[f['type']], TF[f.get('tf', 'D1')], val(pre + 'period', f.get('period', 0)), val(pre + 'lookback', f.get('lookback', 0)), val(pre + 'p1', f.get('p1', 0.0)), val(pre + 'p2', f.get('p2', 0.0))))
    h = hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:12]
    out = []
    out.append('//+------------------------------------------------------------------+')
    out.append('//| %s.mq5 - GENERATO da EA Factory (mql5_generator.py), NON modificare a mano |' % spec['name'])
    out.append('//| specifica sha %s  | EA proprietario, SL fisico, Prop Firm Shield            |' % h)
    out.append('//| parametri liberi (max %d): %s' % (MAXPARAM, ', '.join(nome_input(t) for t in spec.get('tunable', [])) or 'nessuno'))
    out.append('//+------------------------------------------------------------------+')
    out.append('#property copyright "Claudio - EA Factory (proprietario)"')
    out.append('#property version   "%s"' % spec.get('version', '1.00'))
    out.append('#include <EAF/Engine.mqh>')
    out.append('')
    out.append('input long   InpMagic = %d;   // magic univoco' % spec['magic'])
    for nm, v in inputs.items():
        out.append('input %s %s = %s;' % ('int   ' if isinstance(v, int) and not isinstance(v, bool) else 'double', nm, fmt(v)))
    out.append('')
    out.append('CPropShield g_shield;')
    out.append('CEafEngine  g_eng;')
    out.append('')
    out.append('int OnInit()')
    out.append(' {')
    out.append('  if(!g_shield.Init(InpMagic)) return INIT_FAILED;')
    for r in righe_init: out.append('  ' + r)
    out.append('  if(!g_eng.Init(GetPointer(g_shield),"%s")) return INIT_FAILED;' % spec.get('comment', spec['name'])[:18])
    out.append('  return INIT_SUCCEEDED;')
    out.append(' }')
    out.append('void OnDeinit(const int reason){ g_eng.Deinit(); }')
    out.append('void OnTick(){ g_eng.OnTick(); }')
    mq5 = '\n'.join(out) + '\n'
    # .set (UTF-16 LE con BOM, CRLF): parametri liberi + Shield
    sh = spec.get('shield', {})
    s = ['; %s - set generato da EA Factory' % spec['name'], 'InpMagic=%d' % spec['magic']]
    for nm, v in inputs.items(): s.append('%s=%s' % (nm, fmt(v)))
    mp = {'risk_pct':'InpShRiskPct','daily_dd_pct':'InpShDailyDDPct','total_dd_pct':'InpShTotalDDPct','init_balance':'InpShInitBalance','day_reset_hour':'InpShDayResetHour','max_spread_pts':'InpShMaxSpreadPts','sess_start':'InpShSessStart','sess_end':'InpShSessEnd','friday_close_hr':'InpShFridayCloseHr','max_req_day':'InpShMaxReqDay'}
    for k, nm in mp.items():
        if k in sh: s.append('%s=%s' % (nm, fmt(sh[k])))
    return mq5, '\r\n'.join(s) + '\r\n', h, len(inputs)

def main():
    if len(sys.argv) < 2: print(__doc__); return 1
    outd = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'generated')
    os.makedirs(outd, exist_ok=True)
    magics = {}
    for f in glob.glob(os.path.join(HERE, 'specs', '*.json')):
        try: magics[json.load(open(f))['magic']] = os.path.basename(f)
        except Exception: pass
    spec = json.load(open(sys.argv[1]))
    altri = [m for m, fn in magics.items() if fn != os.path.basename(sys.argv[1])]
    valida(spec, altri)
    mq5, setf, h, n = genera(spec)
    p = os.path.join(outd, spec['name'] + '.mq5'); open(p, 'w', encoding='ascii', newline='\n').write(mq5)
    ps = os.path.join(outd, spec['name'] + '.set'); open(ps, 'wb').write(b'\xff\xfe' + setf.encode('utf-16-le'))
    print('OK', spec['name'], 'sha', h, 'parametri liberi', n, '->', p)
    return 0
if __name__ == '__main__': sys.exit(main())
