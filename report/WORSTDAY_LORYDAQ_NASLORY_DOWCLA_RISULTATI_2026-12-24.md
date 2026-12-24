# Giorno peggiore insieme LoryDaq + NasLory + DowCla (24/12/2026)

**Cosa e: se i due set sul Nasdaq (LoryDaq R103, NasLory R33) e DowCla (R29) girano insieme su 80.000, quanto si perde nel peggior giorno. FASE 1: profitti CHIUSI (report del tester BCM, set con venerdi), senza flottante.** Criteri e previsioni scritti prima: `WORSTDAY_LORYDAQ_NASLORY_DOWCLA_CRITERI_2026-12-24.md`. Script `backtest_runner/simulatore/worstday_3nas.py`, dati `WORSTDAY_LORYDAQ_NASLORY_DOWCLA_DATI_2026-12-24.csv`. Finestra comune 2024-09-26..2026-07-31; operazioni LoryDaq 258, NasLory 184, DowCla 295 (stesse in tutti i profili).

## Peggior giorno chiuso (% di 80.000)
| Profilo | LoryDaq solo | NasLory solo | DowCla solo (finestra) | **I tre insieme** | Somma dei 3 peggiori (se coincidessero) |
|---|---|---|---|---|---|
| PROP | -1,00% (21/05/2025) | -1,02% (17/10/2025) | -0,48% | **-1,05%** (21/05/2025) | -2,50% |
| MEDIO | -2,01% | -2,03% | -0,77% | **-2,11%** (21/05/2025) | -4,81% |
| ALTO | -3,37% | -3,41% | -0,96% | **-3,57%** (21/05/2025) | -7,75% |

Coppie (MEDIO): LoryDaq+NasLory -2,16%, LoryDaq+DowCla -1,96%, NasLory+DowCla -1,96%; ALTO: -3,63% / -3,31% / -3,32%. DowCla 2020-26 da solo: peggior giorno -2,83% MEDIO (28/06/2022), -3,50% ALTO: nella finestra comune e molto piu calmo.
Giorni con due o piu gambe sotto -1% nello stesso giorno: **0 in PROP e MEDIO, 1 in ALTO** (21/05/2025: LoryDaq -3,37% con NasLory -0,26%).

## Correlazione sui profitti chiusi (MEDIO, finestra comune)
LoryDaq-NasLory: giornaliera 0,21, settimanale 0,26, **mensile 0,57** (22 mesi, IC largo; sopra 0,5). LoryDaq-DowCla -0,02 / -0,09 / 0,21; NasLory-DowCla 0,12 / 0,13 / 0,34.

## Lettura
- I peggiori giorni singoli NON cadono lo stesso giorno (LoryDaq 21/05/2025, NasLory 17/10/2025, DowCla 15/05/2026): nei dati il giorno peggiore dei tre insieme (-2,11% in MEDIO) e solo di poco sopra il peggiore singolo (-2,01%). Sotto 4,0% e sotto il Guardian 4,7% in PROP e MEDIO; ALTO -3,57% passa il Guardian ma non il margine di 4,0% solo se si somma una coincidenza (vedi sotto).
- **Coincidenza forzata (stress):** se i tre peggiori giorni cadessero insieme, MEDIO -4,81% (sopra il Guardian 4,7%, sotto il 5%), ALTO -7,75% (oltre il limite FTMO). E un limite teorico: nei 22 mesi mai accaduto, ma la correlazione mensile 0,57 fra i due set Nasdaq dice che i mesi buoni e cattivi sono gli stessi.
- LoryDaq e NasLory sono due set dello stesso motore sullo stesso mercato: la sovrapposizione degli ingressi non e misurata (sarebbe da fare con le liste operazioni).

## Previsioni (scritte prima)
P1 MEDIO insieme fra 2,0 e 3,2%: **giusta** (2,11). P2 sotto 4,0%: **giusta**. P3 correlazione giornaliera LoryDaq-NasLory > 0,25: **sbagliata** (0,21; settimanale 0,26, mensile 0,57). P4 ALTO sopra 4,7% nella coincidenza forzata: **giusta** (7,75). P5 almeno 2 giorni con perdita > 1% su due gambe in MEDIO: **sbagliata** (0). **3 su 5.**

## Limiti
Solo profitti chiusi: nessun flottante (i set tengono posizioni di ore: il minimo del giorno e peggiore del chiuso; con NasLory + DowCla il flottante aveva dato -2,41% contro il -1,96% del chiuso, circa +0,45 punti). 22 mesi con indici in rialzo, baseline 80.000 fissi, gap e slippage non simulati. Per misurare il flottante servono le barre M1 di `NASUSD_T` (BCM, 2024-09..2026-11) da esportare dal PC (US30F_T e gia stato esportato il 21/12). Nessun consiglio su taglie.
