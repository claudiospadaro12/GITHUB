#!/usr/bin/env python3
"""FASE 2 - Genera le varianti in ./generated_sets/ con "mutazioni intelligenti" e Diversity Score.
Uso: python 2_mutator.py [--config config_mutazione.json] [--mt5 config_mt5.json] [--input input_sets]
                         [--out generated_sets] [--solo NomeSet.set] [--force]
Rifiuta di partire se in config_mutazione.json non c'e' "confermato": true (a meno di --force)."""
import argparse, csv, math, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import setlib

HERE = os.path.dirname(os.path.abspath(__file__))


def effective_core(entry, sf, cl):
    core = [n for n in entry["core"] if cl.get(n, ('',))[0] == 'core']
    core += [n for n in entry.get("forza_core", []) if n in sf.params and n not in core]
    core = [n for n in core if n not in entry.get("forza_bloccati", [])]
    out = []
    for n in core:
        p = sf.params[n]
        if p.type not in ('int', 'float', 'time'):
            continue
        if p.type != 'time' and float(p.value) == 0.0:
            continue            # 0 non e' scalabile in modo relativo
        out.append(n)
    return out


def hour_like(name):
    t = setlib.tokens(name)
    return 'hour' in t or 'hours' in t


def new_numeric(p, rng, m):
    v = float(p.value)
    isint = p.type == 'int'
    dec = 0 if isint else p.decimals
    step = p.step if (p.step and p.step > 0) else 0
    lo, hi = p.start, p.stop
    use_range = m["rispetta_range_ottimizzazione"] and lo is not None and hi is not None and lo < hi \
        and lo <= v <= hi
    for _ in range(12):
        pct = rng.uniform(m["pct_min"], m["pct_max"]) / 100.0 * rng.choice((-1, 1))
        if isint and hour_like(p.name):
            sh = rng.randint(m["ore_intere_shift"][0], m["ore_intere_shift"][1]) * rng.choice((-1, 1))
            new = v + sh
        else:
            new = v * (1 + pct)
        if step:
            anchor = lo if (lo is not None and abs(((v - lo) / step) - round((v - lo) / step)) < 1e-9 and lo != 0) else 0.0
            new = anchor + round((new - anchor) / step) * step
        if isint:
            new = int(round(new))
        else:
            new = round(new, dec)
        if use_range:
            new = min(max(new, lo), hi)
        if abs(new - v) < 1e-12:    # arrotondamento annulla la mutazione: sposta di una unita' minima
            unit = step if step else (1 if isint else 10 ** -dec)
            new = v + unit * rng.choice((-1, 1))
            if use_range:
                new = min(max(new, lo), hi)
        if isint and hour_like(p.name) and not (0 <= new <= 24):
            continue
        if abs(new - v) > 1e-12:
            break
    else:
        return None
    s = str(int(new)) if isint else ('%.*f' % (dec, new))
    return s


def new_time(p, rng, m):
    cur = setlib.to_minutes(p.value)
    lo, hi = m["orario_shift_min"]
    rnd = m["orario_arrotonda_min"]
    for _ in range(12):
        sh = rng.uniform(lo, hi) * rng.choice((-1, 1))
        sh = max(rnd, int(round(sh / rnd)) * rnd)
        sh = sh if rng.random() < 0.5 else -sh
        n = cur + sh
        if 0 <= n <= 1439:
            return setlib.from_minutes(n, p.value)
    return None


def window_pairs(sf, names):
    """Coppie (inizio, fine) di finestre orarie: 'MondayStart'/'MondayEnd' ecc."""
    pairs = []
    for n in names:
        if sf.params[n].type != 'time':
            continue
        m = re.match(r'^(.*?)(start|begin|from)(.*)$', n, re.I)
        if m:
            for cand in (m.group(1) + 'End' + m.group(3), m.group(1) + 'end' + m.group(3),
                         m.group(1) + 'Stop' + m.group(3), m.group(1) + 'To' + m.group(3)):
                if cand in sf.params and sf.params[cand].type == 'time':
                    pairs.append((n, cand))
                    break
    return pairs


def make_variant(sf, mutable, pairs, rng, m):
    q = rng.uniform(*m["quota_core_mutata"])
    k = max(min(3, len(mutable)), int(math.ceil(q * len(mutable))))
    chosen = rng.sample(mutable, k)
    newv, changes = {}, []
    for n in chosen:
        p = sf.params[n]
        s = new_time(p, rng, m) if p.type == 'time' else new_numeric(p, rng, m)
        if s is None or s == p.value:
            continue
        newv[n] = s
    for a, b in pairs:        # coerenza: se la finestra era valida, deve restarlo
        oa, ob = setlib.to_minutes(sf.params[a].value), setlib.to_minutes(sf.params[b].value)
        na = setlib.to_minutes(newv.get(a, sf.params[a].value))
        nb = setlib.to_minutes(newv.get(b, sf.params[b].value))
        if oa < ob and not na < nb:
            newv.pop(a, None); newv.pop(b, None)
    for n, s in newv.items():
        p = sf.params[n]
        changes.append({"name": n, "kind": 'time' if p.type == 'time' else 'num', "old": p.value, "new": s,
                        "rel": setlib.rel_change(p.type if p.type == 'time' else 'num', p.value, s)})
    return newv, changes


def apply_cosmetics(sf, entry, idx, set_idx, m, base_name):
    for n in entry.get("cosmetici", []):
        p = sf.params.get(n)
        if p is None:
            continue
        nl = n.lower()
        if re.search(r'magic', nl) and p.type == 'int':
            p.set_value(str(int(p.value) + m["magic_shift_base"] + set_idx * 1000 + idx))
        elif 'comment' in nl and p.type == 'str' and p.value.strip():
            suff = m["commento_suffisso"].format(n=idx)
            p.set_value((p.value.rstrip() + suff)[:31])    # MT5: commento max 31 caratteri


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', default=os.path.join(HERE, 'config_mutazione.json'))
    ap.add_argument('--mt5', default=os.path.join(HERE, 'config_mt5.json'))
    ap.add_argument('--input', default=os.path.join(HERE, 'input_sets'))
    ap.add_argument('--out', default=os.path.join(HERE, 'generated_sets'))
    ap.add_argument('--solo')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()

    cfg = setlib.load_json(a.config)
    if not cfg.get("confermato") and not a.force:
        print('STOP: in %s manca "confermato": true. Controlla le liste e conferma (o usa --force).' % a.config)
        sys.exit(2)
    m = cfg["mutazione"]
    sog = setlib.load_json(a.mt5)["soglie"] if os.path.exists(a.mt5) else {}
    dmin, dmax = sog.get("diversity_min_pct", 15.0), sog.get("diversity_max_pct", 35.0)
    os.makedirs(a.out, exist_ok=True)
    manifest, rows = [], []
    for set_idx, (name, entry) in enumerate(sorted(cfg["sets"].items())):
        if a.solo and name != a.solo:
            continue
        sf = setlib.SetFile(os.path.join(a.input, name))
        cl = setlib.classify(sf, cfg["regole"])
        mutable = effective_core(entry, sf, cl)
        stem = os.path.splitext(name)[0]
        if len(mutable) < 3:
            print('[%s] SALTATO: solo %d parametri core mutabili (servono >= 3).' % (name, len(mutable)))
            continue
        rng = random.Random('%s|%s' % (m["seed"], name))
        accepted, kinds = [], {n: sf.params[n].type for n in mutable}
        base = {n: sf.params[n].value for n in mutable}
        tent, scarti = 0, {"diversity_bassa": 0, "diversity_alta": 0, "simile_ad_altra": 0, "vuota": 0}
        while len(accepted) < m["varianti_per_set"] and tent < m["tentativi_max_per_variante"] * m["varianti_per_set"]:
            tent += 1
            newv, changes = make_variant(sf, mutable, window_pairs(sf, mutable), rng, m)
            if not changes:
                scarti["vuota"] += 1; continue
            score = setlib.diversity_score(changes)
            if score < dmin:
                scarti["diversity_bassa"] += 1; continue
            if score > dmax:
                scarti["diversity_alta"] += 1; continue
            dists = [setlib.variant_distance(kinds, newv, v["nuovi"], base) for v in accepted]
            if dists and min(dists) < m["distanza_min_tra_varianti_pct"]:
                scarti["simile_ad_altra"] += 1; continue
            accepted.append({"nuovi": newv, "changes": changes, "score": score,
                             "dmin": min(dists) if dists else None})
        for i, v in enumerate(accepted, 1):
            vs = setlib.SetFile(os.path.join(a.input, name))
            for n, s in v["nuovi"].items():
                vs.params[n].set_value(s)
            apply_cosmetics(vs, entry, i, set_idx, m, name)
            fname = '%s__V%02d.set' % (stem, i)
            vs.write(os.path.join(a.out, fname))
            rows.append([fname, name, i, round(v["score"], 1), len(v["changes"]), len(mutable),
                         round(100.0 * len(v["changes"]) / len(mutable), 0),
                         '' if v["dmin"] is None else round(v["dmin"], 1)])
            manifest.append({"file": fname, "base": name, "indice": i, "diversity_pct": round(v["score"], 2),
                             "n_mutati": len(v["changes"]), "n_core": len(mutable), "modifiche": v["changes"]})
        print('[%s] core mutabili %d | varianti %d/%d | tentativi %d | scartate: %s'
              % (name, len(mutable), len(accepted), m["varianti_per_set"], tent,
                 ', '.join('%s=%d' % kv for kv in scarti.items())))
        if len(accepted) < m["varianti_per_set"]:
            print('   ATTENZIONE: meno varianti del richiesto (finestra diversity %.0f-%.0f%%).' % (dmin, dmax))
    with open(os.path.join(a.out, 'manifest.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['file', 'base', 'indice', 'diversity_pct', 'n_mutati', 'n_core', 'quota_pct', 'dist_min_altre_pct'])
        w.writerows(rows)
    setlib.save_json(os.path.join(a.out, 'manifest.json'), manifest)
    print('\nGenerate %d varianti in %s (manifest.csv / manifest.json).' % (len(rows), a.out))
    print('NOTA: il Diversity Score misura la distanza dei PARAMETRI, non dei trade. La prova vera e'' la fase 3.')


if __name__ == '__main__':
    main()
