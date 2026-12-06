# UBS R27 - set NOSTRI di hangsan_JPYc (provvisorio "HangsanJPY") nel tester + tick 2022-24 (criteri e previsioni scritti PRIMA, 06/12/2026)

Contesto: hangsan_JPYc (USDJPY D1, set community 9637059) e' in osservazione (B) per decisione di Claudio. Passi A (set nostri) e B (secondo periodo a tick, mai misurato 2022-24).

## Set nostri (`forward_demo/HANGSAN_SET_NOSTRI/`, `backtest_pipeline/gen_set_hangsan.py`)
- Dal set originale cambiano SOLO: magic 983011/983012/983013, commento `HangsanJPY PROP/MEDIO/ALTO`, `StartLots` 0,04 / 0,09 / 0,15 (v1 provvisorio: DD obiettivo 3/6/10% su 80.000 da DD 6,83% a 0,1 lotti nel W1 di R22; il lotto reale scala col saldo: come R23 si misura e si corregge in v2), `VirtualSL_Safety_Hardstop_dist` 600 punti (= 0,5 x Exit_stop 1.200, regola dei 6 Golden), `UseTradingTimeZones=true`, `KillOpen=true`, `FridayEnd` 20:30 (server BCM; cartella `FTMO/` 21:30 non provata). Nome provvisorio: il commento e il magic NON si cambiano a set attivo, scegliere il nome PRIMA dell'uso.

## Passate (12) - `UBS_NOTTE/JOBS_R27.csv`, deposito 80.000, set in `UBS_R27_SET.zip`
- A (1 minuto, W1 2013-19, W2 2020-26): PROP_F, MEDIO_F, ALTO_F (hard SL + venerdi) e MEDIO_H (solo hard SL) = 8.
- B (tick reali): controllo originale (`StartLots=0,1`), MEDIO_H e MEDIO_F su 2022-01..2024-12 + MEDIO_F su 2025-01..2026-11 = 4.

## Cancelli (scritti prima, soglie come R22d dove esistono)
1. **Hard SL neutro:** MEDIO_H contro MEDIO_F non serve; si confronta MEDIO_H con il controllo scalato (PF entro +-5% e operazioni entro +-3%) su T0 e, per W1/W2, con i PF di R22 (1,73 / 2,13): PF entro +-10%.
2. **Chiusura del venerdi:** MEDIO_F: PF >= 1,20 in W1 e W2, operazioni >= 75% di MEDIO_H, PF >= 0,75 x PF di MEDIO_H, 0 posizioni attraverso il weekend (esclusi festivi dichiarati).
3. **DD contro l'obiettivo (equity USD / 80.000, max W1/W2):** PROP 3%, MEDIO 6%, ALTO 10% entro 0,5x-1,6x dell'obiettivo; ordine PROP < MEDIO < ALTO.
4. **Tick 2022-24 (conferma su periodo nuovo):** controllo T0 PF >= 1,15 con >= 15 operazioni; MEDIO_F T0 PF >= 1,15 con >= 15 operazioni. Tick 2025-26 MEDIO_F: PF >= 1,15 con >= 15 operazioni (riferimento controllo 2,21 / 35 op).
- Nessuna soglia modificata dopo i numeri; nessuna promozione automatica: l'esito alimenta la decisione di Claudio (categoria B).

## Previsioni (probabilita)
- P1: hard SL neutro (cancello 1) - 80%.
- P2: la chiusura del venerdi passa il cancello 2 - 45% (D1 con posizioni di giorni: i trade che attraversano il weekend vengono tagliati o ritardati).
- P3: DD dei tre profili tutti entro 0,5x-1,6x - 40% (lotto che scala col saldo: R23 fu 2/5).
- P4: controllo T0 (2022-24) PF >= 1,15 - 70% (il tick 2025-26 e' 2,21, 2024 negativo -1.418 su 100.000 a 0,1 lotti).
- P5: MEDIO_F 2025-26 tick PF >= 1,15 - 70%.

## Limiti
Set community non fuori campione (periodo di costruzione ignoto); tick 2022-24 con poche operazioni (~40-80 attese); lotti v1 provvisori; il `KillOpen` agisce solo il venerdi (R25) ma con festivi diversi; nessun consiglio su taglie.
