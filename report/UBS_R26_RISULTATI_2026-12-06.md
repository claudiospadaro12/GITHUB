# UBS R26 - 6 set EURUSD M15 Volatility Breakout di Wim: risultati (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR26_20261206_0926`, 30/30 passate valide (qualita storico 99-100%, tick reali nelle T). Parser `backtest_pipeline/ubs_r26_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R26_2026-12-06.csv`. Criteri e previsioni scritti prima: `UBS_R26_CRITERI_2026-12-06.md` (soglie non toccate). Deposito 100.000, lotto 0,1, 1 minuto salvo T.

## PF per finestra (operazioni fra parentesi)
| set | A 2004-11 | B 2012-19 | C 2020-26 | D 2025-26 (1 min) | T 2025-26 (tick) | dichiarato Wim |
|---|---|---|---|---|---|---|
| C10 | 1,79 (102) | 1,27 (209) | 1,48 (145) | 1,32 (35) | 1,32 (35) | 1,50 / 454 |
| C20 | 2,37 (89) | 1,34 (216) | 1,63 (146) | 0,90 (41) | 0,92 (41) | 1,62 / 450 |
| C35 | 1,64 (271) | 1,39 (538) | 1,20 (364) | 0,88 (96) | 1,00 (96) | 1,45 / 1.168 |
| C37 | 1,95 (92) | 1,43 (164) | 1,41 (108) | 1,42 (28) | 1,42 (28) | 1,59 / 361 |
| C55 | 2,01 (271) | 1,33 (537) | **1,14** (364) | 0,88 (96) | 0,88 (96) | 1,48 / 1.168 |
| C63 | 1,60 (68) | 1,55 (195) | **1,11** (131) | 1,01 (42) | 0,99 (42) | 1,47 / 393 |

Operazioni A+B+C: 456 / 451 / 1.173 / 364 / 1.172 / 394 contro 454 / 450 / 1.168 / 361 / 1.168 / 393: **replica del numero di operazioni 6/6** (entro 1%). Netto a 0,1 lotti A+B+C: 2.492 / 3.088 / 6.327 / 2.298 / 5.964 / 1.142 USD contro 3.307 / 3.794 / 9.045 / 2.962 / 8.732 / 1.562 attesi dal dichiarato (68-81%). Anni positivi su 23: 18-19 per tutti (78-83%). DD equity massimo 0,22-0,86% (lotto minimo, DD non rappresentativi).

## Verdetto secondo le regole scritte prima
- **Set utilizzabili: C10 e C37 = 2 su 6. Famiglia NON promossa (servono 4).** C20, C35, C55, C63 cadono sul tick 2025-26 (PF 0,92 / 1,00 / 0,88 / 0,99 contro 1,15); C55 e C63 cadono anche sul blocco 2020-26 (1,14 / 1,11).
- Il rapporto tick/1 minuto 2025-26 e' ~1,0 per tutti: il 1 minuto non gonfia su M15 con queste uscite. Quindi il calo recente non e' un artefatto del modello.
- **Decadimento nel tempo per TUTTI i set:** PF 1,6-2,4 nel 2004-11, 1,3-1,6 nel 2012-19, 1,1-1,6 nel 2020-26, 0,88-1,42 nel 2025-26 (4 set su 6 sotto 1,01).
- Previsioni: P1 replica operazioni giusta (6/6); P2 (>= 4/6 utilizzabili, 35%) sbagliata (2/6); P3 tick/1 minuto >= 0,85 giusta; P4 PF sotto il dichiarato giusta (rapporto netto 0,68-0,81); P5 PF tick mediano < 1,15 giusta (0,995).

## Letture e limiti
- Replica, NON fuori campione (Wim ha ottimizzato su 2004-2026). Il vantaggio vecchio (2004-11) e' il piu alto e il piu recente il piu basso: tipico di un effetto che decade o di sovra-adattamento sulla storia lunga.
- Netto per operazione minuscolo (~0,6-1,0 USD a 0,01 lotti dichiarati): i costi reali pesano. Stop virtuali, hard SL = 0, nessuna chiusura del venerdi (durate non misurate).
- C10 e C37 passano i cancelli ma con 28-35 operazioni nel 2025-26 e PF 1,32-1,42; sono due set quasi sovrapposti (stessa famiglia). Nessun consiglio su taglie.
- Regola fissa 'si puo migliorare?': la triage su C10/C37 (e sul pool dei 6) e' il passo successivo, con scelta sull'IS (2004-19) e giudizio sull'OOS (2020-26 e tick): decide Claudio.
