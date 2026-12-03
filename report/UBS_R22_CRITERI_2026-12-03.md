# UBS R22 - INDICI E FOREX VELOCI DI TERZI: LISTA E CRITERI (scritti PRIMA dei numeri, 03/12/2026)
Richiesta di Claudio: ampliare la ricerca di EA (correlazione non conta, PF valido secondo i nostri requisiti), con i set del Portfolio report dell'utente (gbpusd_H1, US30_M15_h, VolUS500_c, UBS_NAS100_H1_A_P006). Lista: `UBS_NOTTE/CANDIDATI_R22_INDICI_FOREX.csv` (colonna tier). Oro in R20; Bitcoin e Tesla esclusi (swap FTMO / simbolo da verificare).

## Selezione dei candidati (regola scritta ora)
Dall'inventario (741 set distinti): indici (US500, USTEC, DE40, US30 diversi da a/b/c/g gia fatti, JP225), forex (GBPUSD, EURUSD, USDJPY, ecc.), argento; Excel di Zairex PF >= 1,3 con >= 100 operazioni, piu i 4 set del report utente anche se senza Excel. Copie identiche tolte (stesso simbolo/TF/PF/op). **Tier 1** = i 4 del report + i migliori 3 per simbolo per PF Excel; **tier 2** = il resto. Si parte dal tier 1; il tier 2 solo se Claudio vuole.

## Fasi
- **R22a (smoke):** 1 passata per simbolo di mappatura (US500->SPXUSD, USTEC->NASUSD, DE40->D30EUR, US30->U30USD, forex/argento nativi) per vedere 'Invalid stops' (tick size) e se il simbolo BCM c'e. Se un simbolo da errore si usa un clone con tick size corretto (come U30USD_T).
- **R22b (tick):** ogni set a TICK REALI BCM 2025-01..2026-11 (finestra A) e 2024-07..2024-12 (hold-out H, pochi operazioni, riportato non giudicato). Indici nativi BCM solo dal 2024: per questi non c'e storia lunga nativa.
- **R22c (storia lunga, solo sopravvissuti):** forex e argento: 1 minuto 2013-2019 (D1) o tick+1 minuto (H1/H4/M15); indici: solo se i dati lunghi hanno qualita >= 90% (NASUSD_EXT/SPXUSD_EXT hanno dato 6% e spread 0 nel pilota 2: se non regge, resta 'NON GIUDICABILE' sulla storia lunga e si decide solo su tick + varianti).
- **R22d:** per chi supera, controllo + 6 varianti +-20% (stile R19) con magic/commento propri, hard SL, chiusura del venerdi.

## Cancelli (soglie non abbassate)
Finestra A tick: >= 50 operazioni (>= 25 per D1), PF >= 1,15, PF >= 0,5 del PF Excel (non basta essere sopra 1 con un decimo del dichiarato). Hold-out H: se >= 8 operazioni, PF >= 1,0. Long history (forex/argento): PF >= 1,20 con >= 100 operazioni e >= 60% anni positivi. Max 2 set per famiglia.

## Previsioni
- P1: <= 30% dei set tier 1 passa la finestra A (il PF Excel di Zairex e a tick Vantage, il nostro feed BCM e diverso: mediana -20% gia osservata sul bundle) - 65%.
- P2: i 4 set del report utente: gbpusd_H1 (PF dichiarato 3,47 dal report, Excel 1,22) NON passa il cancello PF >= 0,5 x Excel con margine, cioe PF A < 1,5 - 60%.
- P3: almeno un indice (US500/USTEC/US30) passa A ma fallisce H (pochi dati, instabile) - 55%.
- P4: le prove su USTEC/US500/DE40 mostrano 'Invalid stops' o simbolo non mappabile in almeno uno dei 3 simboli al primo smoke - 50%.

## Limiti
Indici BCM solo dal 2024 (finestra corta, rialzo); sets di terzi costruiti su storia lunga e su altri feed (ICMarkets/MetaQuotes nel report utente); R4: la nostra ottimizzazione non migliora; il report utente e tutto in campione (lo dichiara).
