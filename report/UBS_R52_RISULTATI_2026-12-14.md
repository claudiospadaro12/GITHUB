# R52 risultato: 4 set Bitcoin del pacchetto TMGM sul BTCUSD di FTMO importato (14/12/2026, zip `ANNO_ORO_GRADINI_UBSR52_20261214_1557`)

Parser `backtest_pipeline/ubs_r52_parse.py`, stima swap `ubs_r52_swap.py`, dati `report/UBS_NOTTE/RISULTATI_R52_2026-12-14.csv`. Criteri e previsioni: `UBS_R52_CRITERI_2026-12-11.md` (scritti prima). Solo 1 minuto OHLC (nessun tick FTMO), simbolo `BTCUSD_F_T`, deposito 100.000, qualita storico 99% (84% nel 2018-21).

## Risultati (1 minuto; PF, operazioni, DD equity su 100.000)
| Set | X1 2022-23 | X2 2024-26 | X3 2022-26 (swap?) | Z 2022-26 swap 0 | X4 2018-21 (info) | DD X3 | lotto medio X3 |
|---|---|---|---|---|---|---|---|
| B1 BTC_Reaper_Aggr_5 | 1,73 / 390 | 1,83 / 531 | 1,78 / 921 | 1,78 | 1,26 / 727 | 0,67% | 0,23 |
| B2 H1_H | 1,47 / 317 | 2,06 / 329 | 1,72 / 646 | 1,72 | **0,53** / 524 | 0,36% | 0,26 |
| B3 ScalpCLike_1H_A | 4,65 / 313 | 5,70 / 910 | 5,43 / 1.223 | 5,43 | 9,22 / 444 | 0,22% | 0,10 |
| B4 ScalpCLike_4H_A | 5,99 / 562 | 9,24 / 897 | 7,87 / 1.459 | 7,87 | 7,07 / 732 | 0,16% | 0,10 |

## Cancelli (alla lettera) e problemi trovati
- **G1, G2, G3, G4 passano per tutti e 4** (X2 >= 1,20, X1 >= 1,15, X3 >= 1,15, DD <= 10%): formalmente 4 set "utilizzabili solo 1 minuto".
- **Lo swap NON e stato applicato dal tester:** X3 (swap FTMO) e Z (swap 0) sono identici al centesimo e lo swap nei report e 0 anche con posizioni oltre le 24 ore (12 nel Reaper, 71 nel 4H): il simbolo personalizzato con swap in "interesse % del prezzo" non e onorato dal tester. G3 e G4 non misurano quindi lo swap. **Stima mia dalle durate** (30% annuo x volume x prezzo, triplo il venerdi, `ubs_r52_swap.py`): X3 PF con swap B1 1,75 (da 1,78), B2 1,71, B3 5,34, B4 6,49 (da 7,87; swap circa -1.000 su +14.600). Piccolo, perche i set sono intraday (solo 5-134 operazioni su 650-1.460 passano una mezzanotte).
- **Durata: gli scalper non sono scalper "normali":** operazioni sotto i 2 minuti: B1 15-18%, B2 57%, B3 71-74%, B4 67-70% (mediana 0,01-0,03 ore = 30-100 secondi). Con barre da 1 minuto un'operazione che apre e chiude dentro la stessa barra non e risolvibile (percorso interno inventato dal modello): sull'oro il 1 minuto gonfia i set veloci 1,8-2,7x (R1b) e sul Dow l'8% (R14). **PF 5-9 con DD 0,2% e il segno tipico dell'artefatto, non un vantaggio da prendere alla lettera** (B3/B4). Inoltre la regola Upcomers sul tick scalping (operazioni < 2 minuti, anche occasionali) li escluderebbe e a FTMO ogni ordine/modifica conta nelle 2.000 richieste/giorno.
- **Il lotto reale non e 0,1 per i primi due set** (B1 0,13-0,37, B2 0,13-0,39; nel 2018-21 con prezzo basso fino a 1,0-1,25): scala col prezzo/saldo, quindi DD e PF non sono confrontabili con il piano a 0,1.
- X4 (2018-21, nei CSV senza weekend fino a settembre 2021): B2 0,53 (il set H1_H perde), B1 1,26, B3/B4 7-9 (nel 2021 +6.500-6.700 = un anno solo). Informativo.
- Weekend: operazioni a cavallo del sabato B1 1,3-2,3%, B2 0%, B3 3,8-5,8%, B4 5,1-7,7%: nessuno oltre il 10%.
- Anni (X3, netto): B1 4.026 / 2.129 / 3.573 / 1.936 / 2.260 (2022-26 tutti positivi); B2 603 / 642 / 643 / 822 / 537; B3 1.776 / 883 / 2.962 / 3.619 / 3.095; B4 2.629 / 1.856 / 3.227 / 3.619 / 3.311.

## Previsioni (scritte prima)
P1 import ok e 20 passate con operazioni (75%): giusta. P2 almeno 1 set utilizzabile (30%): **sbagliata** (4/4 formali). P3 B1 utilizzabile (20%): sbagliata. P4 B3 e B4 entrambi (12%): sbagliata. P5 PF(X3) <= PF(Z) - 0,10 (55%): sbagliata (identici: swap non applicato, non misurabile). P6 X1 < X2 in almeno 3 set su 4 (70%): giusta (4/4). P7 X4 < 1,15 in almeno 3 su 4 (60%): sbagliata (1/4). P8 un set con > 10% a cavallo del sabato (50%): sbagliata (max 7,7%). P9 lotto reale 0,1 ovunque (60%): sbagliata. **Totale 2/9.**

## Lettura
Il Bitcoin con swap FTMO/Upcomers (~31% annuo, long e short) per i set intraday NON e il problema: la stima dello swap toglie poco. Il problema e un altro: **la misura a 1 minuto non e affidabile per set con durata mediana di decine di secondi**. L'unico set con profilo credibile e **B1 BTC_Reaper_Aggr_5** (PF 1,73-1,83 in tre finestre, 2022-26 tutti gli anni positivi, durata mediana 0,6 h, DD 0,7%), ma e un set di terzi scelto da malek su 2026, senza conferma a tick (FTMO non ha tick nel tester), tenuto un solo mese di gara. B2 H1_H fallisce il 2018-21 (0,53); B3/B4 sono gli stessi sospetti di artefatto (e verosimilmente fuori regola Upcomers).
**Esito dei cancelli scritti prima: 4/4 "passa il 1 minuto"; nessuna promozione.** Strade (decide Claudio): (a) varianti nostre +-20% del solo B1 (stile R35) e correzione dello swap nel simbolo (swap in punti per anno) solo se si vuole una misura esatta; (b) chiudere il Bitcoin a 1 minuto; (c) cercare i tick Bitcoin di un altro broker (BCM non ha il BTC). Nessun consiglio su taglie.
