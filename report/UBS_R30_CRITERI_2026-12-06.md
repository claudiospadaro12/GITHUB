# UBS R30 - indici (DAX, S&P 500, Nasdaq) con 8 set di Wim: criteri e previsioni scritti PRIMA (06/12/2026)

**Perche:** prossimo EA dopo YenZoe e DowCla (scelta di Claudio): mercato diverso dal Dow e dall'oro. Piano e motivazioni in `UBS_R30_INDICI_PIANO_2026-12-06.md`. Cloni con tick reali pronti (TICK_CLONI_20261206_184456: SPXUSD_T 549 giorni / 54,6 M tick, NASUSD_T 549 / 162,5 M, D30EUR_T 542 / 38,4 M, controlli ultimi 3 giorni uguali all'origine, 0 errori).

**Set (pacchetto V9.8 di Wim, tutti a 0,1 lotti, deposito 80.000):** `DAX_M15_a` (Excel PF 1,49 / 609 op), `DAX_M15_c` (1,32 / 602), `US500_M15_c` (1,64 / 312), `VolUS500_a` (1,78 / 219), `VolUS500_c` (1,57 / 229), `USTEC_M15_a` (1,63 / 317), `nas100_H1_L` (1,52 / 653), `nas100_H1_G` (1,51 / 755). Il TF di grafico dei `VolUS500` e M15 (famiglia volatility M15, VolTimeframe=15).

**Orologio (scoperta):** i 4 set `DAX_M15_a/c`, `US500_M15_c`, `USTEC_M15_a` hanno finestre orarie (`UseTradingTimeZones=true`, `Time_Source=2` = ora del BROKER, dal manuale): DAX 09:00-10:30, US500/USTEC 15:30-17:00, cioe l'apertura della sede in ora CET. Il BCM e GMT+1 fisso: con l'ora legale l'apertura e 1 ora PRIMA sul server (DAX 08:00, USA 14:30; per gli USA vale l'ora legale USA, che parte e finisce in date diverse da quella europea). Per ciascuno si preparano **due versioni: W (orari originali = ora solare) e S (tutti gli orari -1 ora = ora legale)**; ciascuna gira sull'intero periodo e in analisi si tengono le operazioni **con apertura nella stagione giusta** (DAX: ora legale europea; US500/USTEC: ora legale USA; fino a 8 minuti dopo il cambio non si cambia versione). Gli altri 4 set (`VolUS500_*`, `nas100_H1_*`) non hanno finestre (24 ore, `UseTradingTimeZones=false`): una sola versione N.

**Passate (24, `UBS_NOTTE/JOBS_R30.csv`, riga `RIGA_UBS_R30.txt`):** per ogni versione 1 minuto 2024.01.01-2026.11.13 (i cloni hanno dati dal 26/09/2024) e tick reali 2025.01.01-2026.11.13 (Modello 4). Deposito 80.000, lotto 0,1 fisso (`Risk=0`), simbolo imposto = clone.

## Cancelli (soglie invariate; si valutano sulle operazioni unite per stagione)
1. >= 50 operazioni a tick 2025-26 e >= 100 a 1 minuto 2024-26.
2. PF a tick >= 1,15; PF a 1 minuto 2024-26 >= 1,20; rapporto PF tick / PF 1 minuto sulla STESSA finestra 2025-26 >= 0,75.
3. DD equity a tick <= 1,5 x il DD a 1 minuto (stessa finestra).
4. Un set e candidato se supera tutti i cancelli; nessun hold-out lungo disponibile (una sola finestra, indici in rialzo): anche un candidato resta in categoria da confermare con lo storico FTMO (US500/US100/GER40 dal 12/2017) prima della flotta.

## Previsioni (prima dei numeri)
P1 almeno 1 dei 8 set supera tutti i cancelli: 40%. P2 i set con finestre orarie (ORB Master) con la versione sbagliata per stagione fanno peggio di quella giusta: 80%. P3 il rapporto tick/1 minuto mediano e < 0,9: 70%. P4 i DAX_M15 fanno peggio degli altri: 55%. P5 almeno un set `VolUS500` supera il PF 1,20 a 1 minuto: 50%. P6 nessun set supera sia PF tick >= 1,15 sia DD tick <= 1,5 x: 35%.
Limiti attesi: 22 mesi, un solo regime; set ottimizzati da Wim su altri periodi/broker; DAX `D30EUR` nativo e DAX vero solo dal 12/2023 nei dati lunghi; i volumi/spread dei cloni sono quelli del BCM (spread vero).
