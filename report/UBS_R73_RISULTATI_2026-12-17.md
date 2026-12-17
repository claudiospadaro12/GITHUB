# UBS R73, 9 set storyG di Wim a tick reali: RISULTATI (17/12/2026)

**Natura: MISURA dal tester** (BCM, motore UBS 9.5, `Risk=0`, `StartLots=0.1`, deposito 100.000, 2025-01-01..2026-11-13). Zip `ANNO_ORO_GRADINI_UBSR73_20261216_2310`: **18/18 valide**, qualita storico tick 100% (1 minuto 99%). Parser `backtest_pipeline/ubs_r73_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R73_2026-12-17.csv`. Criteri e previsioni scritti prima: `UBS_R73_CRITERI_2026-12-17.md` (commit f958ed8d).

## Tabella (T = tick, T1 = 1 minuto stessa finestra)
| Set | PF T | Op T | Netto T | PF T1 | T/T1 | DD T | Weekend % | Anni positivi | Cancelli 1+2 |
|---|---|---|---|---|---|---|---|---|---|
| F356 EURUSD D1 | 1,28 | 22 | +86 | 1,17 | 1,09 | 0,18% | 18 | 2/2 | **PASSA** |
| G357 EURUSD D1 | 4,26 | **12** | +509 | 4,29 | 0,99 | 0,22% | 42 | 2/2 | no (op < 15) |
| H368 EURUSD H4 | 2,62 | **14** | +295 | 2,64 | 0,99 | 0,10% | 29 | 2/2 | no (op < 15, per 1) |
| O3515 EURUSD D1 | 0,65 | 38 | -189 | 0,80 | 0,81 | 0,31% | 21 | 0/2 | no (PF) |
| P3516 EURUSD D1 | 0,43 | 32 | -221 | 0,75 | 0,57 | 0,27% | 16 | 0/2 | no (PF) |
| A341 USDJPY D1 | 1,47 | 44 | +395 | 1,45 | 1,01 | 0,37% | 36 | 2/2 | **PASSA** |
| D343 USDJPY D1 | 1,39 | 20 | +49 | 2,01 | **0,69** | 0,09% | 5 | 2/2 | no (T/T1 < 0,75) |
| E345 USDJPY D1 | 1,49 | **14** | +87 | 1,51 | 0,97 | 0,15% | 21 | 2/2 | no (op < 15, per 1) |
| G347 USDJPY D1 | 0,92 | 36 | -68 | 0,96 | 0,96 | 0,39% | 28 | 1/2 | no (PF) |

**2 set su 9 passano i due cancelli: F356 (EURUSD) e A341 (USDJPY).** Nessuno promosso: R73 da sola non promuove (regola scritta). H368 ed E345 mancano il cancello delle operazioni per UNA operazione (14 contro 15): la soglia non si cambia.

## Previsioni (scritte prima) contro risultati: 5 su 8
| | Previsione | Esito |
|---|---|---|
| P1 | 18 passate partono, ogni set >= 1 op (85%) | **giusta** |
| P2 | >= 4 set su 9 passano (15%) | **giusta** (2) |
| P3 | >= 6 set con < 15 op a tick (65%) | **sbagliata**: 3 (G357 12, H368 14, E345 14) |
| P4 | D343 ed E345 entrambi PF tick < 1,15 (75%) | **sbagliata**: 1,39 e 1,49 |
| P5 | mediana T/T1 >= 0,90 (70%) | **giusta**: 0,97 |
| P6 | >= 1 set passa (45%) | **sbagliata**: ne passano 2 |
| P7 | un EURUSD con PF >= 1,50 e >= 15 op (30%) | **giusta**: nessuno (G357 4,26 su 12 op, H368 2,62 su 14) |
| P8 | un set con > 10% di operazioni nel weekend (70%) | **giusta**: 7 su 9 |

## Lettura
1. **Il campione e piccolo per costruzione:** 12-44 operazioni in 23 mesi; netto +49..+509 su 100.000 a 0,1 lotti (PF alti come G357 4,26 su 12 operazioni non dicono niente). Nessuna differenza tick/1 minuto sul D1 (mediana 0,97), come in R7: il 1 minuto non gonfia i D1.
2. **F356 e A341 passano ma sono deboli:** F356 PF 1,28 su 22 operazioni (+86), A341 PF 1,47 su 44 (+395, DD 0,37%); entrambi positivi in 2025 e 2026. Dichiarato da Wim (xlsx, periodo ignoto): F356 PF 2,12/60 op, A341 1,12/132: **i due non hanno lo stesso ordine di grandezza del dichiarato** (F356 molto sotto, A341 sopra).
3. **Non Friday-safe:** weekend 18% (F356) e 36% (A341); D1 senza chiusura del venerdi. **Stesso mercato di YenZoe per A341** (USDJPY D1): correlazione non misurata, sovrapposizione probabile.
4. **P3516 e O3515 perdono a tick** (PF 0,43-0,65), a 1 minuto 0,75-0,80: il 1 minuto li gonfia un po (rapporto 0,57-0,81), l'unico caso di bias sui D1.
5. Set di terzi, periodo di ottimizzazione di Wim ignoto, un solo periodo a tick (23 mesi).

## Prossimi passi possibili (decide Claudio)
- **Secondo giro solo su F356 e A341** (regola scritta): blocchi a 1 minuto 2005-12 e 2013-19 (e 2020-24), poi varianti nostre +-20% e correlazione con YenZoe. Aspettativa bassa: edge piccolo, un solo EURUSD e un solo USDJPY, USDJPY D1 gia coperto da YenZoe.
- H368/E345 NON promossi per 1 operazione: restano esclusi dalle soglie scritte; non si riaprono.
- Contatore campagna +18 passate.
