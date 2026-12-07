# UBS R33 - set NasLory v2 (lotti corretti) nel tester (07/12/2026): criteri e previsioni scritti PRIMA

**Perche:** R32 ha mostrato che i lotti v1 di Nas100L davano un DD di 1,31-1,34 volte gli obiettivi 3/6/10% su 80.000 (il lotto reale scala col prezzo del Nasdaq, non e StartLots). Claudio ha scelto il nome **NasLory** (07/12). R33 misura i **set v2 con lotti corretti**: StartLots 2,1 / 4,2 / 7,0 (= v1 x 0,75 / 0,74 / 0,74, obiettivo / DD osservato in R32), magic 985011/12/13 (mai usati dal vivo), commento `NasLory PROP/MEDIO/ALTO`, stesso hard SL 34500 punti e chiusura del venerdi 20:30 BCM. Set in `forward_demo/NASLORY_SET_NOSTRI/` (`FTMO/` = 21:30, equivalente provato in R32).

**Passate (6, `UBS_NOTTE/JOBS_R33.csv`, deposito 80.000, NASUSD_T H1):** W = 1 minuto 2024.01.01-2026.11.13 (PROP, MEDIO, ALTO), T = tick reali 2025.01.01-2026.11.13 (PROP, MEDIO, ALTO). Riferimenti R32 (v1): W PF 1,56 / 184 op, DD su 80k 3,94 / 8,06 / 13,44%; T MEDIO PF 1,25 / 158 op, DD 8,10%.

## Cancelli (scritti prima, soglie invariate)
1. **DD su 80.000 (equity USD / 80.000), W:** PROP / MEDIO / ALTO fra **0,8x e 1,2x** degli obiettivi 3 / 6 / 10% (piu stretto di R32: i lotti sono stati corretti apposta), ordine PROP < MEDIO < ALTO.
2. **Coerenza con R32:** PF di ogni profilo entro +-0,06 dal PF v1 (1,56) e operazioni entro +-3% (184); netto e DD circa x0,75 (+-15%).
3. **Peggior giorno chiuso (W):** ALTO sotto il 4,0% (margine sul 5%), MEDIO sotto il 3,0%. Il flottante non e incluso.
4. **Tick (T):** per ogni profilo >= 50 operazioni e PF >= 1,15; DD su 80k nella stessa banda 0,8x-1,2x.
5. **Weekend:** posizioni a cavallo del sabato <= 1 e solo festivita (atteso 28/11/2025), stessa misura di R32 (volume aperto).

## Previsioni (prima dei numeri)
P1 DD W dei tre profili tutti dentro 0,8x-1,2x: 65%. P2 PF entro +-0,06 da v1 per i tre profili: 75%. P3 peggior giorno ALTO < 4,0%: 70%. P4 DD tick MEDIO fra 4,8% e 7,2% (0,8x-1,2x): 60%. P5 weekend <= 1: 85%. P6 ordine PROP < MEDIO < ALTO: 97%. P7 almeno una delle 6 passate ha un lotto minimo/arrotondamento che sposta il DD oltre il 10% dalla scala x0,75: 35%.

## Limiti
Stessi di R32: un solo edge (varianti di R31 non indipendenti), 26 mesi con indici in rialzo, simulazione a 1 minuto con tick 2025-26 come riferimento, set di Wim, il lotto scala col prezzo (se il Nasdaq scende i lotti salgono e il DD per lotto non e stabile), simbolo FTMO `US100.cash` non verificato, correlazione mensile con DowCla fino a 0,64. Nessun consiglio su taglie.
