# Catalogo EA della flotta (09/12/2026)
Stato = esito dei cancelli scritti prima. Magic = PROP/MEDIO/ALTO. Regola: ogni EA chiude il venerdi (20:30 BCM / 21:30 FTMO), nome e magic non si cambiano a set attivo.

## A. EA nostri scritti da zero (MQL5)
| EA | Mercato/TF | Magic | Stato |
|---|---|---|---|
| GoldenZoe_H4 v1.14 | oro H4 long | 972321-23 (`_Venerdi`) | validato, set FTMO pronto |
| GoldenArtu v1.03 | oro H1 breakout | 974311 | validato a tick |
| ClauBigben | GBPUSD H4 RSI pullback | 976302 | categoria B (Claudio) |
| GoldichiClau v3.11 | oro H1 Ichimoku long | 979101-03 | categoria B |

## B. Set NOSTRI (PROP/MEDIO/ALTO) sul motore UBS di Wim
| Nome | Mercato/TF | Magic | Stato |
|---|---|---|---|
| GoldenCla / GoldenMax / GoldenTommy / GoldenLory / GoldenNiky / GoldenEmily | oro H1/H4 | 982011 / 982021 / 982031 / 982041 / 982051 / 982061 (+1, +2) | R24-R25 passati (Tommy, Cla, Max con residui festivi) |
| YenZoe | USDJPY D1 | 983011-13 | promosso (R27-R28) |
| DowCla | US30 M15 | 984011-13 | R29 passato; FTMO StartLots x10 da verificare |
| NasLory | Nasdaq H1 | 985011-13 | R33 passato |
| ArtuGolden | oro D1 | 992011-13 | R37 passa |
| GoldNewC (nome provvisorio) | oro D1 | 992021-23 | R37 passa |
| StefyGold | oro H1 | 992031-33 | R37 passa |
| GoldHarbor | oro D1 | 992041-43 | R37 passa (non promosso in R35A) |
| MaxGold | oro H1 | 992051-53 | R37 passa |
| ClauOro | oro D1 | 992061-63 | R37 passa |
| **DayGoldie** | **oro D1 (Daytrade Pro, set `daytradepro_main`)** | **992081-83** | **R37 passa; inserito in flotta su decisione di Claudio 09/12** |
| GoldReap05 (provvisorio) | oro H1 | 992071-73 | NON passa (PF 2013-15 1,10) |

## C. Set preparati su altri EA di Wim, non ancora provati
ReapKiraGold 987011-13, MaxBotOro 988011-13, GinoLeoPro 989011-13 e GinoLeoRush 989021-23, TommyPhantom 990011-13, EuroNiky 991011-13 e YenStefy 991021-23 (Daytrade Pro, 2 set singola coppia). Prova nel tester = R38 (non lanciata).

## DayGoldie, cosa sapere
R37 (set MEDIO): PF 1,67 (2013-15) / 1,93 (2020-26), tick 2,76 su 90 operazioni, DD 1,05-1,06 volte l'obiettivo, 0 weekend non festivi con venerdi, peggior giorno ALTO -4,07%, lotto 0,78 fisso. Limiti: e il set principale di un prodotto molto diffuso (Daytrade Pro): con 7-8 parametri cambiati (nome, magic, lotto, hard SL, venerdi) la strategia e identica a quella degli altri utenti, rischio FTMO 'stesso EA di terzi'; stop virtuali con hard SL 1,5 x Exit_stop (unita da verificare sul vero set); tutto oro, in campione di Wim.
