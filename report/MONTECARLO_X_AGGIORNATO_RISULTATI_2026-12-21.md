# Monte Carlo con slippage oro misurato x0,36 (mediana) e x0,78 (media) - 21/12/2026

Criteri e previsioni scritti prima: `MONTECARLO_X_AGGIORNATO_CRITERI_2026-12-21.md`. Fase 1 80k, Guardian 4,7%/9,5%, 5.000 percorsi, K=1. Script: `montecarlo_tick.py`, `montecarlo_calo.py`, `montecarlo_flotta.py` (env `XLIST`/`KLIST`). Dati: `MONTECARLO_X_AGGIORNATO_*_DATI_2026-12-21.csv`.

| Finestra / gambe | x0,36 passate / fallite / giorni | x0,78 passate / fallite / giorni |
|---|---|---|
| 2025-26 a tick (7 gambe) | 99,9% / 0,1% / 78 | 98,8% / 1,2% / 97 |
| 2025-26 a 1 minuto | 100% / 0% / 76 | 99,8% / 0,2% / 93 |
| 2021-07..2026 (6 gambe, 1 minuto) | 98,6% / 0,8% / 149 (p10 71, p90 319) | 67,4% / 18,1% / 229 (p10 87, p90 478) |
| F1 2021-22, slippage costante | 95,6% / 2,4% / 165 | 35,6% / 50,3% / 229 |
| F1 2021-22, proporzionale al prezzo (post hoc) | 99,4% / 0,5% / 131 | 88,8% / 5,9% / 194 |
| F2 2013-15 (3 gambe), costante | 1,9% / 53,0% / 45% non finite | 0% / 100% |
| F2 2013-15, proporzionale | 56,6% / 1,1% / 371 (42% non finite) | 7,4% / 24,6% / 421 (68% non finite) |

Previsioni: P1 giusta (67,4% fra 60-80), P2 giusta (98,6 >= 95), P3 giusta (35,6 < 60), P4 giusta (88,8 >= 85), P5 giusta (56,6 >= 50), P6 giusta (98,8 >= 98): 6/6.

## Lettura
- Con il range misurato dai fill reali (x0,36-0,78) il risultato resta molto largo: da quasi certo (oro in rialzo, mediana) a fragile (2021-22 con slippage costante alla media: 36%).
- Il driver e lo slippage d'ingresso su Emily e Stefy: fra mediana e media dei fill il passaggio dal 98,6% al 67,4% sul 2021-26 mostra che la coda (pochi spike) conta piu del centro.
- Con gamba oro ridotta a 3 EA (2013-15) il percorso passa solo con slippage mediano e proporzionale al prezzo (57%).

## Limiti
8 fill, 5 episodi indipendenti; stesso x applicato a indici/JPY/Tesla; slippage a prezzi bassi dell'oro mai misurato (la versione proporzionale e un'assunzione post hoc); set in campione; nessun flottante; Zoe/Artu/ClauBigben/Goldichi/NasLory assenti; nessun consiglio su taglie.
