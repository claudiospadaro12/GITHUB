#!/usr/bin/env python3
"""Libreria comune della suite set_variants: lettura/scrittura .set MT5 (UTF-16LE con BOM,
righe 'Nome=valore||start||step||stop||flag'), classificazione dei parametri, misure di diversita'.
Solo libreria standard (nessuna dipendenza)."""
import json, math, os, re

TIME_RE = re.compile(r'^(\d{1,2}):(\d{2})(?::(\d{2}))?$')
INT_RE = re.compile(r'^[+-]?\d+$')
FLOAT_RE = re.compile(r'^[+-]?(\d+\.\d*|\.\d+)([eE][+-]?\d+)?$')
TIME_SCALE_MIN = 120.0     # 120 minuti di spostamento = 100% di diversita' per un orario
HOUR_SCALE = 6.0           # 6 ore = 100% per un parametro "ora" intero


def tokens(name):
    t = re.findall(r'[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+', name)
    return [x.lower() for x in t]


class Param:
    def __init__(self, name, parts, idx):
        self.name, self.parts, self.idx = name, parts, idx

    @property
    def value(self):
        return self.parts[0]

    def set_value(self, s):
        self.parts[0] = s

    @property
    def type(self):
        v = self.value.strip()
        if v.lower() in ('true', 'false'):
            return 'bool'
        if TIME_RE.match(v):
            return 'time'
        if INT_RE.match(v):
            return 'int'
        if FLOAT_RE.match(v):
            return 'float'
        return 'str'

    def _num(self, i):
        if len(self.parts) > i:
            try:
                return float(self.parts[i])
            except ValueError:
                return None
        return None

    @property
    def start(self): return self._num(1)
    @property
    def step(self): return self._num(2)
    @property
    def stop(self): return self._num(3)
    @property
    def flag(self): return self.parts[4].strip() if len(self.parts) >= 5 else None

    @property
    def decimals(self):
        v = self.value.strip()
        return len(v.split('.')[1].split('e')[0].split('E')[0]) if '.' in v else 0


class SetFile:
    def __init__(self, path):
        self.path = path
        raw = open(path, 'rb').read()
        self.bom = b''
        if raw[:2] == b'\xff\xfe':
            self.enc, self.bom, body = 'utf-16-le', b'\xff\xfe', raw[2:]
        elif raw[:2] == b'\xfe\xff':
            self.enc, self.bom, body = 'utf-16-be', b'\xfe\xff', raw[2:]
        elif raw[:3] == b'\xef\xbb\xbf':
            self.enc, self.bom, body = 'utf-8', b'\xef\xbb\xbf', raw[3:]
        else:
            self.enc, body = 'utf-8', raw
        try:
            text = body.decode(self.enc)
        except UnicodeDecodeError:
            self.enc = 'cp1252'
            text = body.decode(self.enc)
        self.nl = '\r\n' if '\r\n' in text else '\n'
        self.lines = []          # str (riga grezza) oppure Param
        self.params = {}
        for i, line in enumerate(text.split(self.nl)):
            if line and not line.startswith((';', '#', '[')) and '=' in line:
                name, rest = line.split('=', 1)
                p = Param(name, rest.split('||'), i)
                self.lines.append(p)
                self.params[name] = p
            else:
                self.lines.append(line)

    def to_text(self):
        out = []
        for l in self.lines:
            out.append(l if isinstance(l, str) else l.name + '=' + '||'.join(l.parts))
        return self.nl.join(out)

    def write(self, path):
        data = self.bom + self.to_text().encode(self.enc)
        open(path, 'wb').write(data)


DEFAULT_RULES = {
    "cosmetici": {
        "regex": ["magicnumber", "magic_number", "_magic$", "^magic", "comment", "colou?r", "^lic", "^url", "^print", "folder", "panel", "font",
                  "alert", "notif", "sound", "label", "autoloader", "^updateinfo", "^showinfo"],
        "tokens": ["comment", "color", "colour", "clr", "panel", "font", "alert", "sound",
                   "label", "arrow", "print", "info", "lic", "url", "folder"]},
    "bloccati": {
        "regex": ["maxtrades", "maxpending", "maxorders", "^(ep|rf|tr|mtr)$", "hardstop", "killopen",
                  "killpending", "tradingtimezones", "time_source", "timesource", "forcesymbol",
                  "closeat", "propfirm", "randomi[sz]", "^ir_", "virtualsl", "setvsl", "allowbuy",
                  "allowsell", "run_strategy", "usevirtual", "^overrideauto", "manualbalance",
                  "startlots", "maxlots"],
        "tokens": ["lot", "lots", "risk", "dd", "drawdown", "balance", "equity", "margin", "deposit",
                   "symbol", "timeframe", "tf", "leverage", "spread", "slippage", "friday", "gmt",
                   "news", "nfp", "cpi", "calendar", "mode", "source"]},
    "core": {
        "regex": ["countback", "lookback", "devfactor"],
        "tokens": ["period", "candles", "candle", "dev", "factor", "mult", "multiplier", "strength",
                   "countback", "lookback", "dist", "distance", "diff", "offset", "expiration", "hours",
                   "minutes", "stop", "limit", "trail", "trailsl", "trailtp", "size", "start", "step",
                   "be", "extra", "pips", "points", "threshold", "level", "bars", "shift", "sl", "tp",
                   "atr", "ma", "ema", "sma", "rsi", "adx", "monday", "tuesday", "wednesday",
                   "thursday", "saturday", "sunday", "window", "session", "hour"]},
}


def _match(name, spec):
    nl = name.lower()
    tk = set(tokens(name))
    return any(re.search(r, nl) for r in spec.get("regex", [])) or bool(tk & set(spec.get("tokens", [])))


def classify(sf, rules=None):
    """Ritorna {nome: (categoria, motivo)}: cosmetico | bloccato | core | inerte | da_confermare."""
    rules = rules or DEFAULT_RULES
    res = {}
    for name, p in sf.params.items():
        mutable_type = p.type in ('int', 'float', 'time')
        if _match(name, rules["cosmetici"]):
            res[name] = ('cosmetico', 'nome/commento/grafica')
        elif _match(name, rules["bloccati"]):
            res[name] = ('bloccato', 'rischio/identita/orari protettivi')
        elif mutable_type and _match(name, rules["core"]):
            res[name] = ('core', 'logica operativa')
        elif mutable_type:
            res[name] = ('da_confermare', 'numerico non riconosciuto (trattato come bloccato)')
        else:
            res[name] = ('bloccato', 'tipo non numerico')
    # parametri inerti: valore 0, oppure funzione spenta (Enable*/Use* = false)
    for name, p in sf.params.items():
        if p.type == 'bool' and p.value.strip().lower() == 'false':
            m = re.match(r'^(enable|use)_?(.+)$', name, re.I)
            if m:
                pref = m.group(2).lower().strip('_')
                for q in sf.params:
                    if q != name and q.lower().startswith(pref) and res[q][0] == 'core':
                        res[q] = ('inerte', 'funzione spenta (%s=false)' % name)
    for name, p in sf.params.items():
        if res[name][0] == 'core':
            v = p.value.strip()
            if p.type in ('int', 'float') and float(v) == 0.0:
                res[name] = ('inerte', 'valore 0 (non scalabile)')
    return res


# --- diversita' -------------------------------------------------------------
def to_minutes(s):
    m = TIME_RE.match(s.strip())
    return int(m.group(1)) * 60 + int(m.group(2))


def from_minutes(mins, like):
    mins = max(0, min(1439, int(mins)))
    sec = TIME_RE.match(like.strip()).group(3)
    return '%02d:%02d' % (mins // 60, mins % 60) + (':%s' % sec if sec else '')


def rel_change(kind, old, new, name=''):
    if kind == 'time':
        return min(1.0, abs(to_minutes(new) - to_minutes(old)) / TIME_SCALE_MIN)
    o, n = float(old), float(new)
    return 0.5 if o == 0 else min(0.5, abs(n - o) / abs(o))   # tetto 50%: 1->2 non deve valere +100%


def diversity_score(changes):
    """Media di gruppo (numerici / orari) delle variazioni relative dei SOLI parametri core modificati,
    in percentuale. I due gruppi pesano uguale, cosi' le 14 finestre orarie non coprono i parametri veri."""
    g = {'num': [], 'time': []}
    for c in changes:
        g['time' if c['kind'] == 'time' else 'num'].append(c['rel'])
    means = [sum(v) / len(v) for v in g.values() if v]
    return 100.0 * sum(means) / len(means) if means else 0.0


def variant_distance(kinds, a, b, base):
    """Distanza (%) fra due varianti: media, sui parametri modificati in almeno una, della differenza
    relativa fra i due valori (se una non lo ha modificato vale il valore originale)."""
    names = set(a) | set(b)
    if not names:
        return 0.0
    tot = []
    for n in names:
        va, vb = a.get(n, base[n]), b.get(n, base[n])
        if kinds[n] == 'time':
            tot.append(min(1.0, abs(to_minutes(va) - to_minutes(vb)) / TIME_SCALE_MIN))
        else:
            x, y = float(va), float(vb)
            den = max(abs(x), abs(y), 1e-12)
            tot.append(min(1.0, abs(x - y) / den))
    return 100.0 * sum(tot) / len(tot)


def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json(path, obj):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
