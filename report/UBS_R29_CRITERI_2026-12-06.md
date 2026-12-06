# UBS R29 - Dow nostro (variante V5 di `US30_VOL_M15_g`): criteri e previsioni scritti PRIMA (06/12/2026)

**Perche V5 e non un'altra.** Claudio: "Dow nostro (V5 di g)" dopo YenZoe. Regola di scelta fra le varianti nostre di R13/R14 (scritta prima dei numeri di R29, con i numeri di R13/R14 gia noti): escludere V3 (correlazione 0,99 col `g` di Wim: e' quasi il set originale), poi il piu basso fra PF tick 2025-26 (R13) e PF 1 minuto 2020-26 (R14): V2 min(2,28; 3,33) = 2,28, V5 min(2,33; 3,79) = 2,33 -> **V5** (V2 e V5 sono comunque la stessa famiglia, corr. 0,94). V5 = `g` con minSize 12000 (g 10000), AtrPeriod 32 (33), DevFactor 1,9 (2,1), Exit_stop 60000 (73000), Exit_limit 44000 (39000), Exit_TrailSL_size 3500 (4000). Misure gia note (R14, 1 minuto, 0,1 lotti, deposito 100.000): 301 operazioni 2020-26, PF 3,79, netto +972, DD chiuso 73, peggior giorno chiuso -62, PF per anno 1,71 / 1,09 / 2,10 / 8,34 / 9,15 / 14,41 / 6,73 (7/7 positivi, 2021 debole), durata mediana 0,3 h, p90 5,7 h, max 130 h, 8 operazioni su 301 attraversano il weekend.

**Avvertenza gia misurata (analisi M1 FTMO delle 301 operazioni):** adverse excursion mediana 35 punti, p90 244, p99 692, max 863; **un hard SL a 300 punti taglierebbe il PF in punti da 4,4 a 1,8 e uno a 500 a 1,9** (le operazioni con grande escursione contraria spesso rientrano e chiudono vicino a zero). La regola dei Golden "hard SL = 0,5 x Exit_stop" qui NON e' neutra (Exit_stop 60000 punti = 600 punti indice, 1 punto = 0,01): per questo R29 prova 60000 e 90000 (1,0 e 1,5 volte) invece di 0,5.

## Set di prova (8 file in `UBS_R29_SET.zip`, `gen_set_dow_nostro.py`; magic 984010-984013, commento provvisorio `DowNostro ...`, nome da decidere)
Lotti v1 provvisori PROP 2,5 / MEDIO 4,0 / ALTO 5,0 (DD ~950 per lotto misurato su g -> 3% = 2,5 lotti; peggior giorno chiuso V5 620 per lotto -> 3,9% a 5 lotti; 1 lotto = 1 USD per punto).
| passata | set | lotti | hard SL | venerdi 20:30 | simbolo / modello |
|---|---|---|---|---|---|
| CTRL | V5 originale | 0,1 | no | no | US30F_T 1 minuto 2020-01..2026-11, deposito 80.000 |
| MEDIO_N | MEDIO | 4,0 | no | no | idem |
| MEDIO_H60 / MEDIO_H90 | MEDIO | 4,0 | 60000 / 90000 | no | idem |
| MEDIO_F0 | MEDIO | 4,0 | no | si | idem |
| MEDIO_F60 | MEDIO | 4,0 | 60000 | si | idem |
| PROP_F60 / ALTO_F60 | PROP / ALTO | 2,5 / 5,0 | 60000 | si | idem |
| CTRL_T / MEDIO_F60_T | V5 0,1 / MEDIO | 0,1 / 4,0 | no / 60000 | no / si | U30USD_T, tick reali 2025-01..2026-11-13 |

## Cancelli (soglie non toccate)
1. **Controllo:** CTRL 1 minuto: 270-330 operazioni e PF >= 3,0 (R14 anno per anno: 301 / 3,79); CTRL_T: PF >= 1,5 con >= 50 operazioni (R13: 2,33 / 103).
2. **Linearita dei lotti:** netto di MEDIO_N pari a 40 volte il CTRL entro +-5% (e lotto mediano nel report = StartLots).
3. **Hard SL:** una distanza e' accettabile se PF >= 0,85 x PF(MEDIO_N), operazioni >= 90% di MEDIO_N E la perdita al hard SL (distanza in punti x lotti x 1 USD) e' <= 4% di 80.000 al lotto del profilo: 60000 punti (600 pt) = PROP 1.500 (1,9%), MEDIO 2.400 (3,0%), ALTO 3.000 (3,75%) ammesso; 90000 (900 pt) = PROP 2.250 (2,8%) ammesso, MEDIO 3.600 (4,5%) e ALTO 4.500 (5,6%) NON ammesso: la passata H90 serve solo a vedere l'effetto sul PF. Si sceglie la distanza piu stretta accettabile.
4. **Venerdi:** MEDIO_F0 e MEDIO_F60: PF >= 1,5, operazioni >= 90% di MEDIO_N/MEDIO_H60, 0 posizioni oltre il venerdi (fuori dai festivi).
5. **DD su 80.000 (equity del report / 80.000):** PROP 0,5-1,6 x 3%, MEDIO 0,5-1,6 x 6%, ALTO 0,5-1,6 x 10%; peggior giorno (somma chiusa del giorno) <= 5% per tutti, ALTO segnalato se > 4%.
6. **Tick:** MEDIO_F60_T PF >= 1,5, >= 50 operazioni, rapporto con CTRL_T >= 0,75.

## Previsioni (prima dei numeri)
P1 CTRL riproduce R14 (cancello 1): 85%. P2 hard SL 60000 accettabile (PF >= 0,85 x): 55%. P3 hard SL 90000 accettabile: 75%. P4 venerdi accettabile (cancello 4): 60% (il Dow fa le sue operazioni nella sessione USA fino alle 22:00, il venerdi 20:30 ne taglia l'ultima ora e mezza). P5 peggior giorno MEDIO <= 3,5%: 50%. P6 tick MEDIO_F60_T PF >= 1,5: 65%. P7 DD ALTO entro 1,6 x 10%: 70%.
Il sistema e' a pattern (volatility breakout) e l'edge e' in campione di Wim (IS 2020-23): R29 replica, non e' un fuori campione.

## Dopo R29
Se i cancelli passano: set v2 con i lotti corretti dalla misura + versione `FTMO/` (`US30.cash`, tick size 0,01, venerdi 21:30), challenge 80k con la flotta e YenZoe, nome definitivo (decide Claudio, prima dell'uso). Se l'hard SL non e' accettabile: il set resta senza hard SL e si usa il Guardian + uno stop manuale (decide Claudio).
