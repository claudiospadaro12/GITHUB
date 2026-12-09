# UBS R35C: risultati (09/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR35C_20261209_1515` (2 pezzi), parser `backtest_pipeline/ubs_r35_parse.py ... C`, dati `UBS_NOTTE/RISULTATI_R35C_2026-12-09*.csv`. 76/76 passate valide, qualita tick 100%. Criteri e cancelli di `UBS_R35_CRITERI_2026-12-07.md` (invariati).

| Set | Controllo T (op, PF) | Riferimento | Utilizzabili | Promosso |
|---|---|---|---|---|
| kp_goldnew_c (oro D1) = ZoeGoldie | 82 op, 3,54 | 3,58 (non riprodotto per 0,04) | 6/6 | SI |
| goldtradepro_a v7 (oro D1) = GinoLeoRush | 104 op, 2,51 | 2,51 | 5/6 (V4 cade sul relativo: 1,85) | SI |
| goldreaper_8005 (oro H1) | 211 op, 2,04 | 2,07 | 2/6 (V1-V3, V5 cadono sul blocco B 2012-19: PF 1,04-1,14) | NO |
| daytradepro_main (oro D1, Daytrade Pro) | 92 op, 2,94 | 2,94 | 6/6 | SI (fuori flotta) |

Previsioni verificabili: P1 (controllo riprodotto per tutti) NO per 0,04 di PF su kp_goldnew_c; P7 (il blocco B e il vincolo piu frequente) SI (4 su 5 cadute); P8 SI per 3 set su 4 (reaper_8005 no); P9 SI.
Lettura: conferma R37 (GoldReap05 non passa: il blocco 2012-19 e il suo punto debole). Le varianti +-20% restano 80-99% ingressi in comune con l'originale (robustezza, non unicita). Tutto oro in campione di Wim, T contaminato dalla scelta di malek. Set nostri PROP/MEDIO/ALTO gia fatti in R37 (ZoeGoldie, GinoLeoRush; DayGoldie fuori flotta). Nessun consiglio su taglie.
