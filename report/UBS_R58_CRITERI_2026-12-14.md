# UBS R58 - criteri e previsioni (scritti PRIMA dei risultati, 14/12/2026)

**Cosa:** i set NOSTRI PROP/MEDIO/ALTO (v1) di **LoryXau** (= G50561) e **EmilyXau** (= Zairex_MT5_longterm_O) nel tester, XAUUSD H1, motore UBS 9.5, deposito 80.000. 18 passate, stima 2-4 ore (stesso schema di R37). Set in `forward_demo/R57_SET_NOSTRI/` (zip `UBS_R58_SET.zip`, 6 set + 2 controlli `TEST_*_MEDIO_H`).

| Set | Magic | StartLots PROP/MEDIO/ALTO | Hard SL | DD a 0,1 lotti su 80k | Riferimenti |
|---|---|---|---|---|---|
| LoryXau | 993011-13 | 0,15 / 0,29 / 0,49 | 5150 | 2,04% | R56 A 1,66 / B 1,27; R34C tick 1,79 (185 op) |
| EmilyXau | 993021-23 | 0,10 / 0,20 / 0,34 | 6250 | 2,935% | R56 A 1,32 / B 1,60; R34C tick 4,60 (203 op) |

**Passate per set (9):** PROP/MEDIO/ALTO x (A 2013-2015.12, B 2020-2026.10, 1 minuto) = 6; MEDIO_H (solo hard SL, niente venerdi) x (A, B) = 2; MEDIO a tick reali 2025-01..2026-11-13 = 1. I blocchi A/B sono diversi da R56 (2004-11, 2012-19): sono finestre di regime (2013-15 oro in calo, 2020-26 rialzo).

## Cancelli (per set; nessuna soglia modificata rispetto a R37)
1. **DD** (equity USD / 80.000, peggiore di A e B): ordine PROP < MEDIO < ALTO e rapporto con l'obiettivo 3/6/10% fra 0,5 e 1,6.
2. **PF MEDIO (con venerdi)** >= 1,15 in A e in B (>= 30 operazioni).
3. **Venerdi:** posizioni a cavallo del weekend = 0, esclusi i casi festivi (elencati a parte).
4. **Tick (MEDIO):** PF >= 1,15 con >= 30 operazioni e >= 0,70 x PF del controllo R34C (il venerdi toglie operazioni; l'1 minuto della stessa finestra non e rilanciato).
5. **Costo del venerdi:** PF e netto MEDIO contro MEDIO_H, nessun cancello.
6. **Peggior giorno chiuso ALTO** < 5% (informativo, limite FTMO).
Promozione = cancelli 1, 2, 3, 4 + decisione di Claudio.

## Previsioni (probabilita che siano GIUSTE)
- P1 Il lotto reale NON e StartLots in almeno uno dei due set (`LotPerBalance_step=30` negli originali, scala col saldo/prezzo): **50%**.
- P2 DD MEDIO in B entro 0,5-1,6 x 6% per entrambi: **60%**.
- P3 PF MEDIO >= 1,15 in A e B per LoryXau: **45%** (B 2012-19 era 1,27; il 2013-15 e un regime in calo).
- P4 PF MEDIO >= 1,15 in A e B per EmilyXau: **50%** (R56 1,32 e anni negativi 2004-05 e 2018).
- P5 Il venerdi riduce il PF MEDIO di meno del 10% in entrambi (H1, weekend ~1%): **70%**.
- P6 Residui nel weekend solo nelle festivita (0 non festivi) in entrambi: **65%**.
- P7 Almeno un ALTO supera il 5% di perdita giornaliera: **40%**.
- P8 Tick PF MEDIO >= 1,15 con >= 0,70 x controllo per entrambi: **55%**.

## Limiti dichiarati
Set di terzi in campione (IS di Wim 2012-23 / G80xxx 2023-24); tutto oro (corr. 0,4-0,5 con le altre gambe oro); i lotti sono v1 stimati dal DD a 0,1 lotti; nomi definitivi (LoryXau/EmilyXau) ma `FTMO/` 21:30 non provato; non e unicita dei trade. Nessun consiglio su taglie.
