# UBS R121 - RISULTATO: DAX ORB Master (a, c, f) su Dukascopy 2014 + 2019-2025 (27/12/2026)

**Cosa e:** i tre set DAX ORB Master di Wim (orologio corretto, versione per stagione) provati sul DAX Dukascopy 2014 e 2019-2025 (8 anni validi) per vedere se l'effetto esisteva prima dell'ottimizzazione di Wim (IS dichiarato 2020-2023) e dopo. Criteri e previsioni: `UBS_R121_CRITERI_2026-12-27.md` (scritti prima). Zip `ANNO_ORO_GRADINI_UBSR121_20261227_2217`, parser `backtest_pipeline/ubs_r121_parse.py`, dati `UBS_NOTTE/RISULTATI_R121_2026-12-27.csv` e `TRADES_R121_2026-12-27.csv`.

**Esito: 18/18 passate valide, G0 (feed e orologio) passa per tutti e 3, NESSUN candidato.** DAX_a manca G2 per 0,01 (PF 2014+2019 = 1,190 contro 1,20); DAX_c e DAX_f falliscono piu cancelli.

## G0 - validita
- G0a (DAXD_T contro D30EUR_T nativo, 01/10/2024-31/12/2025): ops a 118/113, c 116/109, f 280/283 (tutte entro +-15%); PF a 2,00/1,91, c 1,13/1,20, f 1,32/1,30 (entro 0,25); ingressi comuni (stessa direzione, entro 5 minuti) 88% / 88% / 93% del maggiore dei due (>= 70%): **PASSA per tutti**.
- G0b (ingressi dentro 08:00-09:30 Berlino, versione per stagione): a 98,6%, c 98,8%, f 97,9% (>= 95%): **PASSA**.
- Qualita dello storico dei report: 2014 83%, 2019-2025 89%, D30EUR_T 97%: sotto 90% in 2014 e 2019-2025 (nessun cancello su questo in R121, dichiarato).

## Risultati per set (1 minuto, lotto del set 0,1 con variabili => volume medio 0,17, deposito 80.000)
| | DAX_a | DAX_c | DAX_f |
|---|---|---|---|
| P0 2014+2019 | n 142, PF **1,19** | n 141, PF 1,06 | n 382, PF 0,97 |
| IS 2020-2023 | n 392, PF 1,29 | n 383, PF 1,27 | n 1.081, PF 1,06 |
| POST 2024-2025 | n 173, PF 1,46 | n 170, PF 1,05 | n 417, PF 1,18 |
| 8 anni | n 707, PF 1,30, netto +526 | n 694, PF 1,17, +216 | n 1.880, PF 1,06, +233 |
| Anni con PF > 1 | 8/8 | 6/8 | 5/8 |
| Senza i 3 migliori | 1,27 | 1,12 | 1,04 |
| 1 punto extra per operazione | 1,22 | 1,07 | 0,98 |
| Long / short | 1,39 / 1,20 | 1,27 / 1,05 | 1,08 / 1,04 |
| 2025-01..09 / 2025-10..12 | 2,09 (77) / 1,15 (22) | 1,11 (74) / 0,69 (23) | 1,50 (179) / 1,00 (53) |

PF per anno DAX_a: 2014 1,12 (85 op), 2019 1,34, 2020 1,64, 2021 1,09, 2022 1,06, 2023 1,31, 2024 1,06, 2025 1,78. DAX_c: 1,06 / 1,06 / 1,60 / 0,88 / 1,13 / 1,42 / 1,17 / 0,99. DAX_f: 0,81 / 1,17 / 1,10 / 1,31 / 0,88 / 1,14 / 0,92 / 1,36.

## Cancelli
| | G1 (>=100 op P0) | G2 (PF P0 >= 1,20) | G3 (PF 8 anni >= 1,20 e >= 5/8 anni) | G4 (senza top3 >= 1,05) | G5 (POST >= 1,15) | G6 (+1 punto >= 1,10) |
|---|---|---|---|---|---|---|
| DAX_a | si | **NO (1,190)** | si (1,30; 8/8) | si (1,27) | si (1,46) | si (1,22) |
| DAX_c | si | NO (1,06) | NO (1,17; 6/8: PF ok ma < 1,20) | si (1,12) | NO (1,05) | NO (1,07) |
| DAX_f | si | NO (0,97) | NO (1,06) | NO (1,04) | si (1,18) | NO (0,98) |

**Candidati: 0.**

## Previsioni (scritte prima)
P1 G0a passa per tutti e 3 (50%): si, giusta. P2 G0b passa (85%): si, giusta. P3 DAX_a PF(P0) >= 1,20 (40%): no, giusta. P4 DAX_a IS >= 1,40 (65%): no (1,29), SBAGLIATA. P5 almeno un set passa tutto (20%): no, giusta. P6 DAX_a >= 5 anni su 8 (55%): si (8/8), giusta. P7 DAX_a POST >= 1,15 (40%): si (1,46), SBAGLIATA. P8 IS > P0 per tutti e 3 (75%): si, giusta. P9 18 passate valide (90%): si, giusta. **Totale 7 giuste su 9.**

## Lettura
- **DAX_a e l'unico con un vantaggio che si vede in tutti gli 8 anni (8/8 positivi, PF 1,30, 1,27 senza i 3 migliori, 1,22 con 1 punto extra) ed e positivo anche prima dell'IS (2014 1,12, 2019 1,34) e dopo (2024-25 1,46).** Il PF e pero basso e quasi uniforme: nessun anno sopra 1,78, quattro anni fra 1,06 e 1,12. Il cancello G2 manca per 0,01 su 142 operazioni (differenza di mezza operazione: non significativa), ma la soglia era scritta prima e non si tocca: **DAX_a NON e candidato alla lettera.** Se Claudio vuole metterlo in categoria B e una sua decisione (come ClauBigben o YenZoe), non una promozione dei cancelli.
- Il blocco IS di Wim (2020-23) e il PIU BASSO di DAX_a dopo P0 (1,29 contro POST 1,46): su questo feed il set non appare sovra-adattato all'IS, al contrario di quanto temevamo. Ma e un feed diverso (bid Dukascopy, spread fisso mediano, 1 minuto), non quello su cui Wim ha ottimizzato.
- DAX_c e DAX_f non reggono: c perde nel 2021 e 2025 (0,88 / 0,99), f ha PF 1,06 con 1.880 operazioni (costi che mangiano tutto: 0,98 con 1 punto extra).
- Il decadimento del 2025-10..12 visto in R75/R97 e confermato per c (0,69) e f (1,00); a mostra 1,15 su sole 22 operazioni.
- Netto assoluto minuscolo: DAX_a +526 EUR in 8 anni a 0,17 lotti medi (0,74 EUR per operazione).

## Limiti (dichiarati prima, piu questi)
Feed bid con spread fisso (non il reale), 1 minuto non tick (R75: tick/1 minuto 0,92 per DAX_a), qualita 83-89% nei 2014 e 2019-25, 2015-2018 assenti, tre set vicini fra loro, set ottimizzati da Wim con un altro broker; 2014 e 2019 non sono un vero hold-out (Wim puo averli visti). Nessun consiglio su taglie.

## Prossimi passi possibili (decide Claudio)
(1) Chiudere la famiglia ORB Master del DAX (R30, R75, R97, R121: nessun candidato). (2) DAX_a in categoria B per sua decisione: servirebbero set PROP/MEDIO/ALTO nostri, correlazione con la flotta, Friday-safe (durata mediana 43 minuti, 7 operazioni su 707 attraversano il giorno), prova a tick sul D30EUR_T e controllo di FTMO (GER40.cash, clock NY+7: la finestra originale del set sarebbe gia giusta). (3) Varianti nostre +-20% di DAX_a (regola "si puo migliorare?"), aspettativa bassa: il vantaggio e piccolo e uniforme.
