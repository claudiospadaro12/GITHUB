# UBS R16, Dow a/b/c con varianti NOSTRE: risultati (03/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR16_20261203_0013`: 63/63 passate valide (qualita W 98-99%, tick 100%). Parser `backtest_pipeline/ubs_r16_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R16_2026-12-03.csv`. Criteri e previsioni scritti prima: `UBS_DOW_R16_CRITERI_2026-12-02.md`.
**Controlli (V0) = riferimenti:** a W1 1,13 / W2 1,80 / tick 1,62; b 1,42 / 17,43 / 1,92; c 1,24 / 1,82 / 1,18: tutti entro la tolleranza scritta (VALIDI).

| Variante | W1 2020-23 PF (op) | W2 2024-26 PF (op) | Tick 2025-26 PF (op) | Utilizzabile |
|---|---|---|---|---|
| a V0 (controllo) | 1,13 (138) | 1,80 (142) | 1,62 (95) | no (W1 < 1,15) |
| a V1 | 0,72 | 1,96 | 2,04 (100) | no |
| a V2 | 1,13 | 1,50 | 1,41 (77) | no |
| a V3 | 0,94 | 1,62 | 1,46 (97) | no |
| **a V4** | **1,63 (87)** | **1,81 (98)** | **1,66 (67)** | **SI** |
| a V5 | 0,94 | 1,58 | 1,61 (83) | no |
| a V6 | 0,91 (273) | 1,25 | 1,28 (174) | no |
| b V0 | 1,42 (91) | 17,43 (103) | 1,92 (74) | si |
| b V1 | 0,93 | 2,89 | 1,26 (154) | no (tick < 0,75 x 1,92) |
| **b V2** | **1,49 (97)** | 14,81 (105) | **2,05 (72)** | **SI** |
| b V3 | 1,07 | 3,81 | 1,03 | no |
| b V4 | 0,99 | 1,61 | 1,21 | no |
| b V5 | 0,67 | 15,32 | 2,19 (68) | no |
| b V6 | 0,63 | 32,39 | 2,02 (65) | no |
| c V0 | 1,24 (146) | 1,82 (195) | 1,18 (111) | si |
| c V1 | 1,09 | 1,65 | 1,12 | no |
| c V2 | 0,96 | 1,87 | 1,46 (173) | no |
| c V3 | 1,42 | 1,81 | 1,06 | no |
| **c V4** | **1,16 (238)** | **1,61 (278)** | **1,25 (164)** | **SI** |
| c V5 | 1,37 (68) | 2,21 | 1,13 (50) | no (tick < 1,15) |
| **c V6** | **1,28 (204)** | **1,84 (243)** | **1,59 (141)** | **SI** |

**Famiglie promosse (>= 4/6 utilizzabili): NESSUNA.** a 1/6, b 1/6, c 2/6. Le singole varianti utilizzabili sono 4 (a V4, b V2, c V4, c V6): set diversi e unici, non un miglioramento, nessuna scelta sul PF.
**Lettura onesta:** a differenza del Dow g (R13: 4/6 passano), a/b/c sono FRAGILI: spostando i parametri del 20% il PF a 2020-23 va da 0,63 a 1,63 e il tick da 1,03 a 2,19; il controllo a non passa nemmeno il suo W1 (1,13). Il 2020-23 e il periodo in cui Wim ha costruito i set. Il cancello e stringente (3 finestre insieme): le 4 varianti che passano hanno anche quadro coerente (W2 1,6-1,8) ma vengono da un'estrazione di 18 varianti: possibile selezione per caso (contatore campagna +63).
**Previsioni:** P1 (a >= 4/6) SBAGLIATA (1/6); P2 (c <= 3/6) giusta (2/6); P3 (b >= 4/6 al tick) SBAGLIATA al tick: 4/6 hanno tick >= 1,15 con >= 50 op e >= 0,75 x controllo? (B2, B5, B6 e controllo si, B1/B3/B4 no = 3/6): sbagliata; P4 (mediana varianti sotto il controllo) a 1,54 contro 1,62 giusta, b 1,64 contro 1,92 giusta, **c 1,19 contro 1,18 sbagliata di 0,01**; P5 (fattore b > 3 anche sulle varianti) 4/6 sopra 3 (B2 7,2, B3 3,7, B5 7,0, B6 16), B1 2,3 e B4 1,3 sotto: in parte giusta. Esito: 2,5 su 5.
**Cosa NON misura:** swap, slippage, hard SL (0 nei set), simbolo FTMO `US30.cash`, licenza .ex5, DD insieme alla flotta; replica di Wim a 1 minuto (gonfia). Prossimi passi possibili (decide Claudio): correlazione delle 4 varianti utilizzabili con g/V2/V5 e con la flotta; triage 'si puo migliorare?' sulla famiglia a/c; nessuna aggiunta alla flotta senza conferma indipendente. Nessun consiglio su taglie.
