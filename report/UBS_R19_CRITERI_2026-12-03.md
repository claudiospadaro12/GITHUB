# UBS R19: varianti NOSTRE di 3 set del bundle community oro H1: criteri e previsioni scritti PRIMA dei numeri (03/12/2026)

**Perche:** il bundle (10 set oro H1, Community_Share_2026-11) e pubblico e lo usano in tanti con gli stessi parametri: per Upcomers/FTMO set identici fra utenti sono un rischio. Per usarlo in una flotta servono set DIVERSI (parametri nostri) che reggano da soli. Stessa procedura del Dow (R13/R16).
**Set scelti (regola scritta ora sui numeri di R3, quindi vista dopo i risultati dei controlli):** i 3 con il piu alto min(PF 2004-19 a 1 minuto, PF tick 2025-26): G80388 (2,06 / 3,33), G80482 (1,88 / 2,90), G80480 (1,80 / 2,49). Correlazione fra loro 0,66-0,74: restano UNA famiglia/esposizione.
**Passate (42):** per ogni set controllo + 6 varianti congiunte, ciascuna +-20% (seed 20261203, griglia del set) su 10 parametri del motore pivot: `ST1_HL_strength_L/R`, `ST1_countback`, `ST1_MinDist_to_HL`, `ST1_UpDiff`, `ST1_DownDiff`, `Exit_stop`, `Exit_limit`, `Exit_TrailSL_size`, `Exit_TrailSL_Start` (almeno 6 cambiano per variante). Due finestre: A = 1 minuto 2004-01-01..2019-12-31 (fuori da ogni finestra di ottimizzazione dichiarata), B = tick reali 2025-01-01..2026-10-31. Lotto 0,1 scalato sul prezzo, deposito 100.000, EA UBS 9.5 (jobs `UBS_NOTTE/JOBS_R19.csv`, generatore `backtest_pipeline/gen_jobs_r19.py`).
**Variante utilizzabile:** A: PF >= 1,36 (1,10 dopo la correzione 1,24 del 1 minuto) con >= 800 operazioni; B: PF >= 1,60, >= 100 operazioni e >= 0,75 del PF del controllo B. **Set promosso:** >= 4 varianti utilizzabili su 6, e controllo che riproduce R3 (PF entro +-0,05).
## Previsioni
- **P1** almeno 2 set su 3 promossi: 55%.
- **P2** la mediana del PF A delle varianti e inferiore al controllo in almeno 2 set su 3: 75%.
- **P3** almeno una variante con PF B > controllo B: 80% (il rialzo 2025-26 aiuta chi entra piu volte).
- **P4** nessuna variante con PF A < 1,0: 60%.
## Limiti
Set di terzi (decisione 01/12: rivalutabili se nome/magic propri, testati da noi, magic unici): nessun magic/commento finche non c'e il risultato. 1 minuto 2004-19 gonfia l'H1 (1,24 mediana). I tre set sono una sola famiglia e dipendono dal trend dell'oro: in portafoglio contano come UN'esposizione, correlata a GoldenZoe/Artu/GoldichiClau. Tre set non diversificano rispetto al bundle intero: servono per avere set non pubblici. Stima 8-14 ore (le passate A a 1 minuto 2004-19 sono le piu lunghe). Nessun consiglio su taglie.
