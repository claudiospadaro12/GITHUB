# ClauBigben (GBPUSD H4) nella tabella per regime (21/12/2026)

**Che cosa e':** la cella che mancava nella tabella unica. Fonte = i 4 report del tester BCM gia esistenti (`EAF_RUN_m6_gbpusd_h_20261201_1147`: M6G_M1_IS 2005-14, OOS 2015-22, HO 2023-26 a 1 minuto + M6G_TICK_2425), letti anno per anno con `backtest_pipeline/allinea_parse.py` (PF = definizione del tester, tutti i deal con swap e commissioni). Nessuna nuova passata. Regimi dalla regola scritta (rendimento annuo di GBPUSD BCM, `ALLINEA_RENDIMENTI_ANNUI_MERCATI_2026-12-21.csv`): ribasso <= -10%, rialzo >= +10%, laterale in mezzo. Cancelli: quelli di `ALLINEA_TEST_CRITERI_2026-12-21.md` (non cambiati). **Previsioni NON scritte prima per questa cella** (avevo visto i PF annuali mentre leggevo i report); la classificazione dei regimi e pero meccanica e non dipende dai PF.

## Regimi di GBPUSD (anni completi 2004-2025)
- Ribasso: 2005 (-10,23, borderline), 2008 (-26,63), 2016 (-16,33), 2022 (-10,61, borderline).
- Rialzo: 2006 (+13,73), 2009 (+10,52, borderline). 2017 (+9,59) e laterale per 0,41 punti.
- Laterale: tutti gli altri (15 anni testati: 2007, 2010-15, 2017-21, 2023-25).
- 2026 parziale: escluso.

## PF per regime (tester BCM, 1 minuto, set `EAF_RSIPB_GBPUSD_H`, rischio 0,5% del test)
| Regime | Anni | Operazioni | PF | Netto | Anni positivi | DD chiuso anno peggiore (su 80.000) |
|---|---|---|---|---|---|---|
| Rialzo | 2006, 2009 | 39 | 1,31 | +1.854 | 1/2 | 1,74% |
| Ribasso | 2005, 2008, 2016, 2022 | 66 | 1,46 | +4.560 | 3/4 | 2,69% |
| Laterale | 15 anni | 244 | 1,32 | +12.124 | 12/15 | 2,49% |
| Ribasso + laterale (ostili) | 19 anni | 310 | 1,35 | | 15/19 | |
| Tutti gli anni completi | 21 anni | 363 | 1,35 | | 16/21 (76%) | |

Per anno (PF, n): 2005 0,68 (20), 2006 0,77 (20), 2007 0,78 (22), 2008 1,24 (13), 2009 2,15 (19), 2010 2,89 (17), 2011 1,57 (7), 2012 1,23 (22), 2013 1,65 (16), 2014 1,59 (15), 2015 1,24 (21), 2016 2,31 (25), 2017 1,56 (22), 2018 0,98 (16), 2019 1,70 (16), 2020 1,63 (14), 2021 0,59 (14), 2022 4,10 (8), 2023 1,48 (13), 2024 1,62 (13), 2025 1,15 (16). A tick reali 2024-26: 2024 0,91 (7 op), 2025 1,15 (16), 2026 1,40 (15).

## Lettura contro i cancelli
- **Ostili (ribasso + laterale) PF 1,35 su 310 operazioni >= 1,10: passa. Anni positivi 16/21 = 76% >= 70%: passa. Tutti e tre i regimi coperti (>= 30 operazioni): esito scritto = REGGE I TRE REGIMI.**
- DD per regime contro l'obiettivo 3/6/10%: NON confrontabile (il test e a rischio 0,5% per operazione, non a un profilo PROP/MEDIO/ALTO); il DD chiuso dell'anno peggiore e 2,7% di 80.000 (2008-2016-2022 ribasso).

## Limiti (da dire)
1. **Ribasso = 66 operazioni in 4 anni, due borderline (2005 -10,23 e 2022 -10,61):** senza i due il ribasso e 2008 + 2016 = 38 operazioni con PF 1,85. Il PF 1,46 e dominato da 2016 (2,31) e dal 2022 (4,10 su 8 operazioni).
2. **Rialzo = 2 soli anni, uno perdente (2006 0,77)**; il PF 1,31 su 39 operazioni e fragile.
3. **I tre anni peggiori sono i primi (2005 0,68, 2006 0,77, 2007 0,78)**, tutti in IS: il filtro orario e la cella sono stati scelti sull'IS 2005-14, quindi le prestazioni IS non sono fuori campione; il fuori campione vero (OOS 2015-22 + HO 2023-26) ha PF per anno 0,59-4,10 con 2021 negativo.
4. Tester BCM con swap e spread di oggi su prezzi storici, 1 minuto (non tick; a tick 2025 PF 1,15); GBPUSD BCM, non il feed FTMO.
5. Un solo mercato forex; operazioni 10-25 l'anno, quindi ogni cella annuale ha poca potenza. I cancelli di round (rango casuale 98 contro 98,6) non cambiano: resta candidato in osservazione (B) per decisione di Claudio.
