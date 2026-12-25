# LoryDaq: flotta con e senza — risultati (25/12/2026)

Criteri e previsioni scritti prima: `LORYDAQ_CON_SENZA_CRITERI_2026-12-25.md`. Script `backtest_runner/simulatore/worstday_lory_con_senza.py`, dati `LORYDAQ_CON_SENZA_DATI_2026-12-25.csv`. Flotta "come caricata" (10 gambe: LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, Emily, YenZoe, Stefy, Jack, Artu), flottante al minuto, 80.000, finestra comune 26/09/2024-31/07/2026 (estesa al 13/11/2026 in csv).

| Scenario | Netto | DD equity (minuto) | DD a fine giorno | Netto/DD | Peggior giorno | 2o / 3o | Giorni < -2% / < -3% | Giorni con >= 2 gambe < -1% |
|---|---|---|---|---|---|---|---|---|
| A tutte | +116.825 | 6,86% | 4,81% | 21,3 | **-3,70%** (17/10/2025) | -3,30 / -2,77 | 9 / 2 | 4 |
| B senza LoryDaq | +102.461 | 7,40% | 5,91% | 17,3 | **-3,70%** (17/10/2025) | -2,63 / -2,48 | 7 / 1 | 2 |
| C senza NasLory (con LoryDaq) | +99.907 | 6,49% | 4,28% | 19,2 | -3,17% (21/05/2025) | -2,44 / -2,23 | 3 / 1 | 2 |

LoryDaq da solo: netto +14.363, DD 6,35%, peggior giorno -2,01%; correlazione giornaliera con il resto della flotta 0,10, con NasLory 0,21.

## Lettura
- **Il giorno peggiore non cambia togliendo LoryDaq:** e il 17/10/2025 ed e di NasLory.
- **Senza LoryDaq il DD sale** (6,86 -> 7,40% al minuto, 4,81 -> 5,91% a fine giorno) e il netto scende del 12%: netto/DD 21,3 contro 17,3 = 1,23x. Con la regola scritta prima: **LoryDaq risulta "utile" in questa finestra, non "zavorra".** La sua perdita e quasi scorrelata dal resto (0,10).
- **Togliere NasLory (C) migliora di piu il profilo di rischio:** peggior giorno -3,17%, giorni sotto -2% da 9 a 3, DD 6,49%; costa circa il 14% di netto.
- Previsioni: P1 giusta, P2 sbagliata (DD scende CON LoryDaq), P3 giusta, P4 sbagliata (e "utile", al 40%), P5 giusta, P6 giusta. **4/6.**

## Limiti (importanti)
- Finestra 22 mesi con indici in rialzo: e la finestra favorevole a LoryDaq. Fuori campione (2013-16) il suo PF e sotto 1 (R106/R107), NasLory regge meglio sui regimi (R44/R86). **I due risultati non si contraddicono: misurano periodi diversi.**
- Netti SENZA slippage e senza i 4 EA nostri (Zoe, Artu, ClauBigben, Goldichi): i valori assoluti sono gonfiati dalle gambe oro (Emily, Stefy: con slippage misurato perdono quasi tutto il margine); contano i confronti A/B/C, non i netti.
- 1 minuto, nessuna news, DowMax MEDIO assunto, orologio BCM. Nessun consiglio su taglie: decide Claudio.
