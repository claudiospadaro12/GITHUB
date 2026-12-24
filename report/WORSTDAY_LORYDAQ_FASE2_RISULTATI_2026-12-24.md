# Giorno peggiore insieme LoryDaq + NasLory + DowCla, FASE 2 (flottante al minuto) - RISULTATI (24/12/2026)

Criteri e previsioni: `WORSTDAY_LORYDAQ_FASE2_CRITERI_2026-12-24.md` (scritti prima). Script `backtest_runner/simulatore/worstday_3nas_flot.py`, dati `WORSTDAY_LORYDAQ_FASE2_DATI_2026-12-24.csv`.
Dati: zip `EXPORT_M1_NAS_20261224_121400` (NASUSD_T M1 26/09/2024-13/11/2026, 0 errori, 3 file) + US30F_T gia esportato il 21/12; operazioni dei report R103 (LoryDaq FW), R33 (NasLory FW), R29 (DowCla F60), deposito 80.000, set con chiusura del venerdi.

## Metodo (dichiarato)
- Equity di ogni gamba al minuto = profitti chiusi cumulati + flottante delle posizioni aperte; flottante al peggiore estremo del minuto (long sul low bid, short su high + spread); fattore EUR per punto-prezzo ricavato dal report.
- Perdita del giorno = equity al minuto - equity dell'ultimo minuto del giorno prima (cosi le posizioni tenute la notte contano). Giorno = giorno server BCM (differisce di 1 ora da quello FTMO).
- Le tre equity sono sommate minuto per minuto (ultimo valore tenuto fuori sessione).
- Finestra comune 2024-09-26..2026-07-31 (come fase 1) e estesa fino al 13/11/2026.

## Risultati
G0 (ingressi dentro la barra M1 con tolleranza dello spread): LoryDaq 253/258 (98%), NasLory 178/184 (97%), DowCla 112/112 (100%) = PASSA (prima di tenere conto dello spread era 75% / 84%: i long entrano all'ask, l'export e al bid).

| Profilo (3 EA insieme) | Peggior giorno | Insieme | LoryDaq | NasLory | DowCla | Somma dei 3 minimi singoli | Giorni con >= 2 gambe sotto -1% |
|---|---|---|---|---|---|---|---|
| PROP | 21/05/2025 | **-1,39%** | -1,00 | -0,34 | -0,38 | -3,30% | 0 |
| MEDIO | 21/05/2025 | **-2,65%** | -2,01 | -0,70 | -0,63 | -6,08% | 1 |
| ALTO | 21/05/2025 | **-4,50%** | -3,37 | -1,19 | -0,79 | -9,35% | 12 |

Finestra estesa al 13/11/2026: identico (il peggior giorno resta il 21/05/2025); cambia solo il minimo singolo di NasLory (MEDIO -2,09, ALTO -3,50).

Confronto con la fase 1 (solo profitti chiusi): MEDIO -2,11% -> -2,65%, ALTO -3,57% -> -4,50%, PROP -1,05% -> -1,39%. Il flottante peggiora il giorno peggiore di 0,3-0,9 punti.

## Cancelli e previsioni
G1 MEDIO <= 3,5%: PASSA (2,65). G2 ALTO <= 4,7%: PASSA, ma con soli 0,20 punti di margine sul Guardian (4,50); PROP <= 2%: PASSA. 
Previsioni scritte prima: P1 G0 passa (giusta), P2 MEDIO peggiore del chiuso ed entro -3,0% (giusta), P3 stesso giorno 21/05/2025 (giusta, era al 40%), P4 ALTO entro 4,7% (giusta), P5 classifica PROP < MEDIO < ALTO invariata (giusta): 5/5.

## Limiti
- Prezzi del tester BCM a 1 minuto (gli spike dentro il minuto non si vedono), nessuno slippage ne gap misurato (slippage reale su indici USA 1,2-1,3 punti per fill: va sommato a mano), nessuna news.
- 22 mesi con indici USA in rialzo: il 21/05/2025 e il giorno peggiore di QUESTA finestra, non il peggiore possibile (coincidenza forzata dei tre minimi: MEDIO -6,08%, sopra il 5% di FTMO; la regge solo il Guardian).
- Il giorno e quello BCM (00:00 BCM = 01:00 FTMO); fuori da questa analisi gli altri EA della flotta (Emily, YenZoe, Stefy, ScalpTommy, DowMax, Tesla): la somma con la flotta non e misurata.
- LoryDaq non e caricato su FTMO e `US100.cash` / `FTMO/` 21:30 non sono provati sul feed FTMO.
Nessun consiglio su taglie: decide Claudio.
