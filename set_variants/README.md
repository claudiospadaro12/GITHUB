# set_variants: varianti strutturali dei .set + validazione su MT5

1. Copia i `.set` originali in `input_sets/` e compila `config_mt5.json`.
2. `python 1_analyzer.py`  -> scrive `config_mutazione.json` (confermato=false). Controllalo, poi metti `"confermato": true`.
3. `python 2_mutator.py`   -> `generated_sets/` (+ manifest.csv/json con Diversity Score).
4. Chiudi MT5, `python 3_backtester.py` (prima `--solo-baseline` o `--dry-run` per controllare) -> `output_validati/`.
`python 3_backtester.py --selftest` prova il parser senza MT5. `avvia_giro.ps1` fa i tre passi con le conferme.

Limiti dichiarati: il Diversity Score misura la distanza dei PARAMETRI; la prova di diversita' vera e' la percentuale di
ingressi in comune (fase 3). Solo report HTML (XML non implementato). Le etichette italiane del report non sono verificate.
