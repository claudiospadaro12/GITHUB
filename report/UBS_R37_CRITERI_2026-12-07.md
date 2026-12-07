# UBS R37 - criteri e previsioni (scritti PRIMA dei risultati, 07/12/2026)

**Cosa:** i set NOSTRI PROP/MEDIO/ALTO (v1) degli 8 set oro utilizzabili di R34A non ancora trattati (GinoLeoPro e GinoLeoRush = ex goldtradepro 9001 e v7 sono gia in R38). **IN CODA** (Claudio 07/12): dopo R35A/B/C, R36, R34B/C e R38; un tester alla volta. 72 passate, stima 8-14 ore, deposito 80.000, XAUUSD, motore UBS 9.5.

| Nome PROVVISORIO | Set originale (R34A) | TF | Magic | DD R34A a 0,1 lotti |
|---|---|---|---|---|
| GoldNewA | up2k_kp_goldnew_a_32401 | D1 | 992011-13 | 1,04% |
| GoldNewC | 22y2k_kp_goldnew_c_32403 | D1 | 992021-23 | 1,26% |
| NdreH | ndre_h | H1 | 992031-33 | 1,06% |
| LiveportD | v7_liveport_d | D1 | 992041-43 | 1,06% |
| GoldReap06 | up2k_kp_goldreaper_8006 | H1 | 992051-53 | 2,42% |
| ZairexC | Zairex_c | D1 | 992061-63 | 1,79% |
| GoldReap05 | 22y2k_kp_goldreaper_8005 | H1 | 992071-73 | 1,35% |
| DtpMain | daytradepro_main (Daytrade Pro, oro D1) | D1 | 992081-83 | 0,62% |

Dall'originale cambiano SOLO: magic, commento, `StartLots` (v1 = 0,1 x obiettivo DD 3/6/10% / DD R34A riportato a 80.000), `VirtualSL_Safety_Hardstop_dist` = 1,5 x `Exit_stop` (protezione da disastro, non stringe lo stop virtuale), `UseTradingTimeZones`/`KillPending`/`KillOpen` = true e `FridayEnd` 20:30 BCM (cartella `FTMO/`: 21:30, non provata). Lotti, magic e nomi in `report/UBS_NOTTE/R37_SET_NOSTRI_PROFILI_2026-12-07.csv`; generatore `backtest_pipeline/gen_set_r37.py`. Daytrade Pro: set `DtpMain` solo per completezza (decisione di Claudio 07/12: "nessuno escluso").

**Passate per set (9):** PROP, MEDIO, ALTO x (A 2013-2015, B 2020-2026.11, 1 minuto) = 6; MEDIO_H (solo hard SL, senza venerdi) x (A, B) = 2; MEDIO a tick reali 2025-2026.11 = 1. Riga corta `report/RIGA_UBS_R37.txt`, lunga `backtest_pipeline/righe/RIGA_LANCIA_UBS_R37.txt`, jobs `report/UBS_NOTTE/JOBS_R37.csv`, `gen_jobs_r37.py`/`gen_riga_ubs_r37.py`; zip `UBS_R37_SET.zip` (32 file); risultato `ANNO_ORO_GRADINI_UBSR37_<data>`.

## Cancelli (per set)
1. **DD** (equity USD / 80.000, peggiore di A e B): ordine PROP < MEDIO < ALTO e rapporto con l'obiettivo 3/6/10% fra 0,5 e 1,6 (come R23, v1 non ancora corretta; i set il cui lotto reale non e StartLots vanno in v2 come R24).
2. **PF MEDIO (con venerdi)** >= 1,15 in A e in B, e >= 0,70 del PF di R34A.
3. **Venerdi**: posizioni a cavallo del weekend = 0, esclusi i casi festivi (elencati a parte, come R25).
4. **Costo del venerdi**: PF e netto MEDIO (venerdi) contro MEDIO_H riportati; nessun cancello.
5. **Tick** (MEDIO): PF >= 1,15 con >= 30 operazioni (>= 15 per i D1) e rapporto col 1 minuto della stessa finestra >= 0,75 (il 1 minuto gonfia i set H1/H4).
6. **Peggior giorno** chiuso ALTO < 5% (informativo, limite FTMO).
Promozione = cancelli 1, 2, 3, 5 e decisione di Claudio; nessuna soglia modificata.

## Previsioni (probabilita che siano GIUSTE)
- P1 Per almeno 3 set su 8 il lotto reale NON e StartLots (scala col saldo o col prezzo: `LotPerBalance_step` 518-8604 in GoldNewA/C, NdreH, GoldReap06/05): **70%**.
- P2 Almeno 6 set su 8 hanno il DD MEDIO in B fra 0,5 e 1,6 x 6%: **55%**.
- P3 Il venerdi riduce il PF MEDIO di almeno il 10% in GoldNewC (14% di operazioni nel weekend): **65%**; i set H1 (weekend 0,8-1,8%) perdono meno del 10%: **70%**.
- P4 Residui nel weekend (festivita) in almeno 2 set D1: **60%**.
- P5 Almeno un ALTO supera il 5% di perdita giornaliera: **55%**.
- P6 Almeno 6 set su 8 hanno PF MEDIO >= 1,15 in A e B: **60%** (B e il blocco debole dei set di Wim).
- P7 Il tick ridimensiona il PF dei 3 set H1 piu del 20% rispetto al 1 minuto: **45%**.

## Limiti dichiarati
Set di Wim/community in campione (IS di Wim 2012-2023): il solo 2004-2011 e 2025-26 e fuori campione; tutti oro (stesso rischio di mercato); i T 2025-26 dei set di malek sono contaminati dalla scelta; lotti v1 provvisori; nomi provvisori (commento e magic non si cambiano a set attivo: Claudio sceglie PRIMA dell'uso); `FTMO/` 21:30 non provato; `DtpMain` e Daytrade Pro (fuori flotta finche non passa i cancelli). Nessun consiglio su taglie.
