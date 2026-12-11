# R50: si puo migliorare US100_4? Leve una alla volta, criteri e previsioni scritti PRIMA (11/12/2026)

Richiesta di Claudio (11/12): 'voglio approfondire/migliorare US100_4' (invece delle varianti di nas100ea_g). Regola fissa del 02/12: ogni candidato debole si prova con leve prima di chiuderlo.

**Punto di partenza (R34B, set del pacchetto TMGM di malek, USTEC H1, 0,1 lotti, deposito 100.000):** 1 minuto 2024-26 PF 1,43 su 157 operazioni (DD 0,1%), tick reali 2025-26 **PF 1,13 su 136 operazioni**: cade solo sul tick (soglia 1,15); durata mediana 1,4 h, 3 operazioni su 157 a cavallo del weekend. Stesso motore S/R di NasLory ma set diverso (L/R 27/26, countback 170, MinDist 800, Exit_stop 22000, Exit_limit 19000, TrailSL 7500/6300).

**Disegno:** 11 parametri del motore (`ST1_HL_strength_L/R`, `ST1_countback`, `ST1_MinDist_to_HL`, `ST1_UpDiff`, `ST1_DownDiff`, `MinDist_orders`, `Exit_stop`, `Exit_limit`, `Exit_TrailSL_size`, `Exit_TrailSL_Start`) a -20% e +20% (arrotondati: interi per L/R/countback, 10 punti per i livelli, 100 punti per le uscite), gli altri al valore del controllo = **22 leve x 2 finestre (W 1 minuto 2024.01-2026.11.13, T tick reali 2025.01-2026.11.13, clone `NASUSD_T`) + 2 controlli rifatti = 46 passate** (`UBS_NOTTE/JOBS_R50.csv`, leve in `LEVE_R50.csv`). Non incluse (stato attivo non noto nel set): `Exit_TrailTP_*`, `Exit_BE_*`, filtri di volume/ATR.

**Cancelli (scritti prima):**
1. Controlli riprodotti: operazioni entro +-3% e PF entro +-0,03 da R34B (W 157 / 1,43; T 136 / 1,13); se no, nulla si giudica.
2. Leva MIGLIORATIVA se: (a) T PF >= controllo + 0,10 con >= 70% delle operazioni del controllo T e >= 50 operazioni; (b) W PF >= controllo W - 0,10 (la finestra a 1 minuto non peggiora) con >= 70% delle operazioni; (c) la direzione opposta della stessa leva NON migliora il tick (altrimenti e rumore: la leva non e monotona). Nessuna scelta sul PF di una sola finestra.
3. Il tick 2025-26 e il giudice (R3-R4: il 1 minuto gonfia i set H1); T e W si sovrappongono (stessi 26 mesi in gran parte): una leva che migliora entrambe NON e una conferma indipendente. Secondo giro (R51, non in questa riga) = combinazione delle leve migliorative + finestra storica `NASUSD_F_T`.
4. Un set 'migliorato' vale solo se T >= 1,15 e W >= 1,20 con >= 100 operazioni e non perde il 30% delle operazioni; resta set di terzi in campione (IS non noto), un solo regime (indici in rialzo 2025).

**Previsioni:** P1 almeno 1 leva migliorativa 45%; P2 piu di 3 leve migliorative 10%; P3 i controlli riproducono R34B 90%; P4 meno della meta delle leve (< 11 su 22) lascia il tick >= 1,15 (cioe il tick 1,13 e fragile: il punto e vicino a una soglia) 55%; P5 l'allargamento di `Exit_limit` (+20%) migliora il tick 40%; P6 la riduzione di `MinDist_to_HL` (-20%) peggiora il tick 55%; P7 almeno 3 leve riducono le operazioni sotto il 70% 40%.

**Cosa NON misura:** unicita dei trade (le varianti +-20% hanno 68-99% di ingressi in comune con l'originale), correlazione con NasLory/DowCla, venerdi/hard SL/festivi, spread/slippage reali, simbolo FTMO `US100.cash`. Se esce una leva reale, passo successivo = set PROP/MEDIO/ALTO con venerdi e nome tuo PRIMA dell'uso.
