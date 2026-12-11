# UBS R34B, set non oro del pacchetto TMGM di malek (11/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR34B_20261211_1612`, parser `backtest_pipeline/ubs_r34b_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R34B_2026-12-11.csv`. Criteri e previsioni scritti prima: `UBS_R34_CRITERI_2026-12-07.md` (indici: tick PF >= 1,15 con >= 50 op e 1 minuto PF >= 1,20 con >= 50 op; D1: PF >= 1,15 in A/B/C e tick, anni positivi >= 70%, DD <= 10%). Set cosi come consegnati, 0,1 lotti, deposito 100.000, nessuna chiusura del venerdi.

**24 passate: 12 valide, 12 non misurabili.** BCM non ha `XTIUSD` ne `BTCUSD` ('cannot select symbol in market watch', KO in 18-23 s): i 3 petrolio e i 3 Bitcoin NON sono misurabili su BCM (non sono 'falliti').

| Set | Blocchi (PF / operazioni) | Tick 2025-26 | Anni + | DD | Weekend | Esito |
|---|---|---|---|---|---|---|
| **nas100ea_g** (USTEC H1, NASUSD_T) | 1 min 2024-26: 1,39 / 225 | **1,32 / 196** | 2 su 3 (2024 -43) | 0,1-0,2% | 11 su 225 | **PASSA** |
| US100_4 (USTEC H1) | 1 min: 1,43 / 157 | 1,13 / 136 | 3 su 3 | 0,1% | 3 su 157 | NO (tick 1,13 < 1,15) |
| Daytrade Pro EURUSD D1 `daytradepro_main` | A 1,68 / 268, B 1,53 / 317, C 3,67 / 297 | 9,84 / 84 | 18 su 22 | max 1,8% | 85 su 297 (29%) | passa i cancelli, **weekend** |
| Daytrade Pro USDJPY D1 | A 1,48 / 237, B 1,54 / 290, C 1,71 / 257 | 1,49 / 70 | 19 su 22 | max 1,1% | 106 su 257 (41%) | passa i cancelli, **weekend** |
| 3 XTIUSD, 3 BTCUSD | non misurabili (simbolo assente su BCM) | | | | | n.d. |

## Letture
- **nas100ea_g e il primo nuovo candidato Nasdaq**: stesso motore S/R di NasLory ma set diverso: stesso TF dei livelli (H1) e stesso ATR, differenze su 36 parametri (L/R 22/22 contro 27/25, countback 170 contro 190, MinDist 800 contro 60, Exit_stop 26000 contro 23000, **Exit_limit 43000 contro 18000**, filtri volume attivi, MaxTrades 3, stessa famiglia di breakout). Durata mediana 3,2 h, 5% delle operazioni a cavallo del weekend senza chiusura del venerdi (NasLory 3 weekend in 26 mesi). Finestra 26 mesi con indici in rialzo, IS di Wim (e di malek) non noto: tick 2025-26 contaminato dalla scelta di malek.
- Atteso: stessa correlazione di NasLory con DowCla (indici USA in rialzo): da misurare prima di contarlo come gamba nuova.
- Daytrade Pro: passa i cancelli ma 29-41% delle operazioni attraversa il weekend e R38 ha mostrato che con la chiusura del venerdi EuroNiky perde il vantaggio: resta fuori dalla flotta finche non ha una versione venerdi-safe provata.
- Previsioni: P4 giusta (XTIUSD assente 55%, BTCUSD assente 90%), P6 giusta (Daytrade Pro tick >= 1,15, 60%), P7 sbagliata alla lettera (solo 1 dei 2 indici sotto 1,15; era 65% per entrambi), P5 non valutabile. **3 su 4.**

## Prossimi passi possibili (decide Claudio)
1. nas100ea_g: R35-style = controllo + 6 varianti +-20% (1 minuto 2024-26, tick 2025-26, + `NASUSD_F_T` 2013-22 come in R44 per i regimi di calo), poi set PROP/MEDIO/ALTO con venerdi, hard SL e nome tuo.
2. Correlazione di nas100ea_g con la flotta (NasLory, DowCla, YenZoe, ZoeNikkey).
3. Petrolio e Bitcoin: servono altri feed (FTMO ha `XTIUSD.cash`/`BTCUSD`? FTMO cripto escluso per swap): nessuna riga ora.
