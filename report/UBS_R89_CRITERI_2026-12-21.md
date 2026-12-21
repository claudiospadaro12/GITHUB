# UBS R89: EURUSD_i, SECONDO GIRO (criteri e previsioni scritti PRIMA, 21/12/2026)

Punto di partenza R88 (set di Wim `EURUSD_i`, EURUSD M15, motore volatility, 0,1 lotti, deposito 100.000): A 2013-19 PF 1,26 / 195 op, B 2020-26 PF 1,83 / 155 op, tick 2025-26 PF 2,10 / 39 op (T1 2,04), 56-62% delle operazioni attraversa un sabato, anni sotto 1 nel 2015-16, senza i 3 migliori a tick PF 1,61. Set di terzi, probabilmente in campione (ottimizzazione di Wim su storia lunga). Questo giro NON promuove nulla da solo: dice se il set e robusto ai parametri e se sopravvive alla chiusura del venerdi.

## Cosa si prova (22 passate, stima 3-5 ore)
- **C0T**: controllo a tick rifatto (deve riprodurre R88 EUT: 39 op, PF 2,10, +1.048).
- **V1-V6**: 6 varianti congiunte +-20% (seed 20261221, almeno 5 parametri cambiati, clampate al campo del set) sui 10 parametri attivi: minSize, AtrPeriod, DevFactor, Exit_stop, Exit_limit, Exit_TrailSL_size, Exit_TrailSL_Start, Exit_TrailTP_size, Exit_TrailTP_Start, Exit_BE_start. minSize (10) e AtrPeriod (5) sono sul minimo del campo: possono solo salire. Finestre A (1 minuto 2013-19), B (1 minuto 2020-26.11), T (tick 2025-26.11).
- **F**: set originale con `UseTradingTimeZones`, `KillPending`, `KillOpen` = true e `FridayEnd` 20:30 (BCM; 21:30 FTMO). Le altre 3 finestre come sopra. Unica differenza dal controllo: queste 4 righe.
- I controlli A e B sono quelli di R88 (stesse condizioni, non rifatti).

## Cancelli (scritti prima)
- **Controllo riprodotto (C0T)**: operazioni entro +-3% e PF entro +-0,05 da R88 EUT.
- **Variante utilizzabile**: PF A >= 1,15 con >= 60 op, PF B >= 1,15 con >= 60 op, PF T >= 1,15 con >= 25 op e >= 0,75 x PF del controllo (>= 1,58).
- **Set promosso come famiglia**: >= 4 varianti utilizzabili su 6.
- **Venerdi (F)**: operazioni >= 80% del controllo in A, B e T; PF >= 1,15 in A, B e T (T >= 25 op); al massimo 2 posizioni per passata che attraversano un sabato non festivo (festivi: Natale/Capodanno, Venerdi Santo, 3-4 luglio).
- DD equity <= 10% di 100.000 in tutte le passate; nessuna passata con 0 operazioni.
- Passare NON e promozione: serve poi PROP/MEDIO/ALTO, correlazione con la flotta, nome di Claudio, specifiche EURUSD del terminale di destinazione, demo.

## Previsioni
- P1 Controllo riprodotto: 85%.
- P2 Almeno 4 varianti utilizzabili su 6 (famiglia promossa): 40%.
- P3 PF mediano delle varianti in A inferiore al controllo (1,26): 55%.
- P4 PF mediano delle varianti a tick inferiore al controllo (2,10): 75% (il controllo e un picco su 39 operazioni).
- P5 F mantiene >= 80% delle operazioni in tutte e tre le finestre: 25% (il 56-62% delle operazioni attraversa un sabato: la chiusura del venerdi ne taglia molte).
- P6 F ha PF >= 1,15 in A, B e T: 40%.
- P7 F lascia al massimo 2 weekend non festivi in ogni passata: 55%.
- P8 Mediana degli ingressi in comune fra varianti e controllo entro 5 minuti >= 60% (NON rende i trade unici): 70%.

## Limiti dichiarati
Set di terzi in campione; 1 minuto (per i set lenti il gonfiamento e piccolo, ma a tick le operazioni sono solo 39); tick solo 23 mesi; stesso mercato EURUSD gia coperto da Daytrade-type e ClauBigben (GBPUSD); minSize/AtrPeriod al minimo del campo; nessuna stima di correlazione in questo giro (dopo, dai report). Contatore prove campagna +22.
