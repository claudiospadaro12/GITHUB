#!/usr/bin/env python3
"""FASE 1 - Analizza ./input_sets/*.set, classifica i parametri e scrive config_mutazione.json.
Uso:  python 1_analyzer.py [--input input_sets] [--config config_mutazione.json] [--rigenera]
Poi: APRI config_mutazione.json, controlla le liste, e metti "confermato": true."""
import argparse, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import setlib

HERE = os.path.dirname(os.path.abspath(__file__))

DEFAULT_MUT = {
    "varianti_per_set": 20,
    "seed": 20261208,
    "pct_min": 10, "pct_max": 35,
    "orario_shift_min": [15, 60], "orario_arrotonda_min": 5,
    "ore_intere_shift": [1, 1],
    "quota_core_mutata": [0.6, 1.0],
    "distanza_min_tra_varianti_pct": 5.0,
    "tentativi_max_per_variante": 300,
    "rispetta_range_ottimizzazione": True,
    "magic_shift_base": 700000,
    "commento_suffisso": " V{n:02d}",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', default=os.path.join(HERE, 'input_sets'))
    ap.add_argument('--config', default=os.path.join(HERE, 'config_mutazione.json'))
    ap.add_argument('--rigenera', action='store_true', help='riparte da zero (perde forza_* e confermato)')
    a = ap.parse_args()

    files = sorted(glob.glob(os.path.join(a.input, '*.set')))
    if not files:
        print('Nessun .set in %s: copia li i set originali e rilancia.' % a.input)
        sys.exit(1)
    old = {}
    if os.path.exists(a.config) and not a.rigenera:
        old = setlib.load_json(a.config)
    cfg = {"confermato": False,
           "istruzioni": "Controlla le liste di ogni set. Per cambiare una decisione metti il nome del "
                         "parametro in forza_core / forza_bloccati. Poi imposta confermato=true.",
           "regole": old.get("regole", setlib.DEFAULT_RULES),
           "mutazione": {**DEFAULT_MUT, **old.get("mutazione", {})},
           "sets": {}}
    for f in files:
        sf = setlib.SetFile(f)
        cl = setlib.classify(sf, cfg["regole"])
        name = os.path.basename(f)
        prev = old.get("sets", {}).get(name, {})
        entry = {"codifica": sf.enc, "n_parametri": len(sf.params)}
        for cat, key in (('core', 'core'), ('bloccato', 'bloccati'), ('cosmetico', 'cosmetici'),
                         ('inerte', 'inerti'), ('da_confermare', 'da_confermare')):
            entry[key] = [n for n, v in cl.items() if v[0] == cat]
        entry["forza_core"] = prev.get("forza_core", [])
        entry["forza_bloccati"] = prev.get("forza_bloccati", [])
        entry["dettaglio_core"] = {n: {"valore": sf.params[n].value, "tipo": sf.params[n].type,
                                       "start": sf.params[n].start, "step": sf.params[n].step,
                                       "stop": sf.params[n].stop} for n in entry["core"]}
        cfg["sets"][name] = entry
    setlib.save_json(a.config, cfg)

    print('\n=== ANALISI (%d set) ===' % len(files))
    print('%-34s %5s %5s %7s %7s %6s %7s' % ('set', 'tot', 'core', 'bloccati', 'cosmet.', 'inerti', 'da conf.'))
    for name, e in cfg["sets"].items():
        print('%-34s %5d %5d %7d %7d %6d %7d' % (name[:34], e["n_parametri"], len(e["core"]),
              len(e["bloccati"]), len(e["cosmetici"]), len(e["inerti"]), len(e["da_confermare"])))
    for name, e in cfg["sets"].items():
        print('\n[%s] CORE (mutabili): %s' % (name, ', '.join(e["core"]) or '-'))
        if e["da_confermare"]:
            print('   DA CONFERMARE (numerici non riconosciuti, restano BLOCCATI se non li metti in forza_core): '
                  + ', '.join('%s=%s' % (n, sf_val(a.input, name, n)) for n in e["da_confermare"]))
        if len(e["core"]) < 4:
            print('   ATTENZIONE: pochi parametri core: le varianti non potranno essere davvero diverse.')
    print('\nScritto %s con "confermato": false.' % a.config)
    print('Controlla le liste, poi metti "confermato": true e lancia 2_mutator.py.')


def sf_val(inp, setname, pname):
    return setlib.SetFile(os.path.join(inp, setname)).params[pname].value


if __name__ == '__main__':
    main()
