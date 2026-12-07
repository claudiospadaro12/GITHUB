# UBS R34A - risultato: 13 set oro del pacchetto TMGM di malek (07/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR34A_20261207_1440` (2 pezzi), 52/52 passate valide, qualita tick 100%, `backtest_pipeline/ubs_r34a_parse.py`, dati `UBS_NOTTE/RISULTATI_R34A_2026-12-07.csv` e `WEEKEND_R34A_2026-12-07.csv`. Criteri e previsioni: `UBS_R34_CRITERI_2026-12-07.md` (scritti prima). Set cosi come consegnati, 0,1 lotti, deposito 100.000, EA Ultimate Breakout 9.5.

PF (operazioni) per blocco; 'weekend' = quota di operazioni con volume aperto a cavallo del sabato (senza chiusura del venerdi); ordinato per il PF minimo fra i 4 blocchi.

| Set | TF | A 2004-11 | B 2012-19 | C 2020-26 | T tick 2025-26 | anni + | DD max | weekend C/T | min PF | Utilizzabile |
|---|---|---|---|---|---|---|---|---|---|---|
| D1_up2k_kp_goldnew_a_32401 | D1 | 2.06 (315) | 1.60 (379) | 2.10 (286) | 2.17 (73) | 22/23 | 1.0% | 7.0% / 4.1% | 1.60 | SI |
| D1_daytradepro_main | D1 | 2.30 (400) | 1.52 (546) | 2.03 (402) | 2.94 (92) | 22/23 | 0.6% | 3.2% / 2.2% | 1.52 | SI |
| H1_ndre_h | H1 | 1.83 (883) | 1.45 (1124) | 1.83 (850) | 2.56 (206) | 19/23 | 1.1% | 0.8% / 0.0% | 1.45 | SI |
| D1_v7_liveport_d | D1 | 2.38 (365) | 1.44 (463) | 2.38 (334) | 3.27 (78) | 21/23 | 1.1% | 3.0% / 3.8% | 1.44 | SI |
| D1_22y2k_goldtradepro_a_9001 | D1 | 2.10 (362) | 1.42 (442) | 2.04 (339) | 2.71 (82) | 22/23 | 0.8% | 5.6% / 4.9% | 1.42 | SI |
| D1_v7_goldtradepro_a | D1 | 2.28 (446) | 1.39 (574) | 2.04 (436) | 2.51 (104) | 21/23 | 1.8% | 5.0% / 5.8% | 1.39 | SI |
| H1_up2k_kp_goldreaper_8006 | H1 | 2.01 (869) | 1.36 (1123) | 1.92 (910) | 2.52 (224) | 23/23 | 2.4% | 1.8% / 0.9% | 1.36 | SI |
| Zairex_c | D1 | 2.25 (501) | 1.35 (652) | 1.43 (489) | 2.01 (121) | 23/23 | 1.8% | 1.2% / 2.5% | 1.35 | SI |
| D1_22y2k_kp_goldnew_c_32403 | D1 | 1.89 (369) | 1.35 (411) | 1.98 (329) | 3.58 (82) | 20/23 | 1.3% | 14.3% / 9.8% | 1.35 | SI |
| H1_22y2k_kp_goldreaper_8005 | H1 | 1.85 (915) | 1.16 (1122) | 2.08 (887) | 2.07 (211) | 19/23 | 1.4% | 1.1% / 0.9% | 1.16 | SI |
| H1_ndre_k | H1 | 1.68 (784) | 1.11 (996) | 2.25 (780) | 2.56 (180) | 18/23 | 1.5% | 1.8% / 1.1% | 1.11 | no |
| H1_goldold_h1opt_mt5_longterm_d | H1 | 0.93 (986) | 1.04 (1230) | 1.72 (942) | 2.39 (216) | 16/23 | 3.8% | 2.9% / 0.5% | 0.93 | no |
| H1_goldold_h1opt_mt5_longterm_e | H1 | 1.04 (935) | 0.80 (1054) | 1.84 (997) | 2.62 (285) | 13/23 | 5.4% | 2.5% / 0.4% | 0.80 | no |

## Esito
- **10 set su 13 passano i cancelli** (PF >= 1,15 in A, B, C e tick, anni positivi >= 70%, DD <= 10%). Falliscono: `ndre_k` (B 1,11), `goldold longterm_d` (A 0,93) e `longterm_e` (A 1,04, B 0,80, 13 anni su 23).
- Blocco B (2012-2019, oro in calo/laterale) e il piu basso per tutti (PF mediano 1,36 contro 2,01 / 2,03 / 2,56 negli altri): il vantaggio dipende dal regime dell'oro.
- DD equity massimo 0,6-2,4% a 0,1 lotti per i set utilizzabili.

## Previsioni (R34A)
P1 (>= 5 su 13 utilizzabili, 40%): **giusta (10)**. P2 (PF mediano A sotto C, 75%): **giusta di pochissimo** (2,01 contro 2,03; B e il blocco debole). P3 (>= 3 su 7 set H1 con tick < 1,15, 45%): **SBAGLIATA** (0 su 6; i set H1 sono 6, non 7). P4-P8 riguardano R34B/C.

## Letture e limiti
1. **Il blocco T non e indipendente** (malek ha scelto i set sul TMGM 2026 con PF >= 1,5): non usarlo come prova; il giudice pulito sono A e B (fuori dall'IS di Wim 2012-23 solo A; B e dentro l'IS di Wim per gli EA di Wim, fuori per i G* della community).
2. **Una sola famiglia di mercato (oro), non nuovi scorrelati.** 8 su 10 sono D1 (goldnew a/c, liveport_d, goldtradepro a/a_9001, Zairex_c, daytradepro_main) = la stessa famiglia 'oro D1 di Wim' di GoldJack (R2/R4/R5); `daytradepro_main` e Daytrade Pro (escluso dalla flotta finche Claudio non decide). I veri 'diversi' sono i H1: goldreaper 8005/8006 e `ndre_h`.
3. Weekend: i D1 goldnew/goldtradepro tengono 5-14% delle operazioni a cavallo del sabato (non Friday-safe); i H1 0,8-1,8%.
4. Set di terzi/Wim: nessuna chiusura del venerdi, nessun hard SL (R35 se si procede).
5. Il PF dei set H1 a tick (2,07-2,56) e sopra quello a 1 minuto: nessun gonfiamento visibile qui, ma T e contaminato dalla scelta.

## Regola per R35 (scritta ora, dopo aver visto i numeri: dichiarato)
Set utilizzabili con max 2 per famiglia, ordinati per PF minimo fra A/B/C/T (esclusi Daytrade Pro): famiglia H1 `ndre_h` (1,45) e `goldreaper_8006` (1,36); famiglia D1 `kp_goldnew_a` (1,60) e `liveport_d` (1,44); `goldtradepro_a_9001` (1,42) e `Zairex_c` (1,35) restano riserve (stessa famiglia GTP/D1 di GoldJack). Nessun consiglio su taglie; decide Claudio quali portare a R35 (6 varianti +-20%, PROP/MEDIO/ALTO, magic/commento propri, venerdi, nome).
