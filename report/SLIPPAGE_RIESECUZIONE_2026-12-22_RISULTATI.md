# Riesecuzione dei report dei nostri EA con 3 scenari di slippage (22/12/2026)

Criteri e previsioni scritti prima: `SLIPPAGE_RIESECUZIONE_CRITERI_2026-12-22.md`. Script `backtest_runner/simulatore/slippage_riesecuzione.py` e `slippage_riesecuzione_md.py`. **Non e una ri-esecuzione nel tester MT5** (vedi criteri): sono i report gia eseguiti dal tester BCM (stesso periodo, timeframe, spread, commissioni, deposito) rielaborati operazione per operazione con lo slippage misurato sui fill reali. Il tester non ha un parametro per iniettare slippage in prezzo; per il solo ritardo di esecuzione esistono R81/R82/R83 (il ritardo non cambia lo slippage del tester).

## 1. Slippage misurato (fill reali FTMO, 02-21/12/2026, unita di prezzo e punti)

| Classe | simbolo | ingressi n | media | mediana | p90 | SL n | media | mediana | p90 | B ingr/SL (punti) | C ingr/SL (punti) | fonte |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| oro | XAUUSD | 8 | 1.95 | 0.895 | 4.286 | 10 | 0.32 | 0.15 | 0.745 | 195/32 | 429/74 | misurato |
| US30 | US30.cash | 3 | -0.24 | 0.04 | 1.184 | 6 | 1.198 | 1.42 | 1.7 | 0/120 | 118/170 | misurato |
| US100 | US100.cash | 4 | 1.275 | 0.755 | 2.605 | 3 | 0.797 | -0.3 | 2.492 | 128/80 | 261/249 | misurato |
| TSLA | TSLA | 1 | 0.03 | 0.03 | 0.03 | 2 | 0.045 | 0.045 | 0.073 | 3/1 | 6/2 | ASSUNTO |
| JPY | USDJPY | 1 | 0.029 | 0.029 | 0.029 | 1 | 0.002 | 0.002 | 0.002 | 3/0 | 6/0 | ASSUNTO |

Punti = 0,01 dell'unita di prezzo (oro: 195 punti = 1,95 USD/oncia). US30: media d'ingresso negativa (3 fill, favorevole): si usa 0. Tesla e USDJPY: 1-2 fill reali, valori ASSUNTI (C = doppio di B). Simboli senza fill reali (EURUSD, GBPUSD, DAX, S&P, argento, petrolio, Bitcoin, Nikkei): non modellati.

Scenari: **A ottimistico** = risultato del tester; **B realistico** = media dei fill (include in media il ritardo reale ~1,4 s sugli ingressi dell'oro); **C stress** = 90 percentile dei fill. In piu **Bvol** (solo oro): B scalato sulla volatilita dell'anno (proxy), perche lo slippage costante e pessimistico quando l'oro costava meno.

## 2. Verdetto per set (finestre in cui il tester dava PF >= 1,15; verdetto di set: ROBUSTO se >= 80% delle finestre robuste, DEGRADA se >= 50% degradano, altrimenti SENSIBILE)

| EA / set | file .set (forward_demo) | finestre | PF A | PF B | PF C | PF Bvol | dPF B % | dPF C % | peggior PF C | DD% A | DD% C | RF A | RF C | verdetto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ArtùGolden ALTO | ArtuGolden_ALTO.set | 2 | 1.92 | 1.04 | 0.58 | 1.56 | -45 | -70 | 0.37 | 5.1 | 45.6 | 9.5 | -0.8 | **DEGRADA** |
| ArtùGolden PROP | ArtuGolden_PROP.set | 2 | 1.92 | 1.04 | 0.58 | 1.56 | -45 | -70 | 0.37 | 1.5 | 13.6 | 9.5 | -0.8 | **DEGRADA** |
| ClauOro ALTO | ClauOro_ALTO.set | 2 | 1.50 | 0.52 | 0.16 | 1.12 | -65 | -89 | 0.08 | 8.2 | 145.0 | 3.6 | -1.0 | **DEGRADA** |
| ClauOro MEDIO | ClauOro_MEDIO.set | 5 | 1.59 | 0.61 | 0.24 | 1.22 | -57 | -83 | 0.08 | 3.9 | 78.5 | 3.8 | -1.0 | **DEGRADA** |
| ClauOro PROP | ClauOro_PROP.set | 2 | 1.50 | 0.51 | 0.16 | 1.12 | -66 | -89 | 0.08 | 2.3 | 41.3 | 3.5 | -1.0 | **DEGRADA** |
| EmilyXau ALTO | EmilyXau_ALTO.set | 2 | 2.19 | 0.50 | 0.12 | 1.17 | -77 | -94 | 0.09 | 5.2 | 106.2 | 5.1 | -1.0 | **DEGRADA** |
| EmilyXau MEDIO | EmilyXau_MEDIO.set | 5 | 2.71 | 0.58 | 0.16 | 1.26 | -76 | -94 | 0.09 | 2.5 | 47.9 | 7.0 | -1.0 | **DEGRADA** |
| EmilyXau PROP | EmilyXau_PROP.set | 2 | 2.19 | 0.50 | 0.12 | 1.17 | -77 | -94 | 0.09 | 1.5 | 31.2 | 5.1 | -1.0 | **DEGRADA** |
| GoldenCla MEDIO | GoldenCla_MEDIO.set | 2 | 2.21 | 0.25 | 0.03 | 1.14 | -89 | -99 | 0.01 | 3.6 | 126.1 | 7.9 | -1.0 | **DEGRADA** |
| GoldenEmily MEDIO | GoldenEmily_MEDIO.set | 19 | 2.04 | 0.67 | 0.22 | 1.27 | -61 | -86 | 0.04 | 3.7 | 157.9 | 11.2 | -1.0 | **DEGRADA** |
| GoldenLory MEDIO | GoldenLory_MEDIO.set | 2 | 1.60 | 0.41 | 0.14 | 1.02 | -75 | -92 | 0.06 | 4.2 | 139.5 | 7.6 | -1.0 | **DEGRADA** |
| GoldenMax MEDIO | GoldenMax_MEDIO.set | 4 | 2.99 | 0.46 | 0.06 | 1.85 | -85 | -98 | 0.02 | 5.4 | 103.6 | 10.3 | -1.0 | **DEGRADA** |
| GoldenNiky MEDIO | GoldenNiky_MEDIO.set | 2 | 1.61 | 0.44 | 0.14 | 1.08 | -73 | -92 | 0.07 | 3.4 | 143.8 | 11.7 | -1.0 | **DEGRADA** |
| GoldenTommy MEDIO | GoldenTommy_MEDIO.set | 2 | 2.03 | 1.03 | 0.54 | 1.68 | -49 | -73 | 0.38 | 4.0 | 65.4 | 13.2 | -0.8 | **DEGRADA** |
| LoryXau ALTO | LoryXau_ALTO.set | 1 | 1.97 | 0.70 | 0.24 | 1.31 | -64 | -88 | 0.24 | 4.6 | 144.1 | 12.8 | -1.0 | **DEGRADA** |
| LoryXau MEDIO | LoryXau_MEDIO.set | 4 | 1.89 | 0.70 | 0.24 | 1.27 | -64 | -88 | 0.01 | 2.7 | 85.6 | 7.7 | -1.0 | **DEGRADA** |
| LoryXau PROP | LoryXau_PROP.set | 1 | 1.96 | 0.70 | 0.24 | 1.31 | -64 | -88 | 0.24 | 1.4 | 43.2 | 12.5 | -1.0 | **DEGRADA** |
| MaxGold ALTO | MaxGold_ALTO.set | 2 | 1.56 | 0.55 | 0.15 | 1.11 | -66 | -92 | 0.00 | 6.0 | 88.3 | 3.9 | -1.0 | **DEGRADA** |
| MaxGold MEDIO | MaxGold_MEDIO.set | 5 | 1.82 | 0.79 | 0.30 | 1.24 | -57 | -84 | 0.00 | 3.0 | 38.4 | 5.3 | -0.9 | **DEGRADA** |
| MaxGold PROP | MaxGold_PROP.set | 2 | 1.56 | 0.55 | 0.15 | 1.11 | -66 | -92 | 0.00 | 1.8 | 26.8 | 3.9 | -1.0 | **DEGRADA** |
| StefyGold ALTO | StefyGold_ALTO.set | 2 | 1.55 | 0.31 | 0.05 | 0.94 | -81 | -97 | 0.00 | 5.2 | 218.2 | 6.6 | -1.0 | **DEGRADA** |
| StefyGold PROP | StefyGold_PROP.set | 2 | 1.55 | 0.31 | 0.05 | 0.94 | -81 | -97 | 0.00 | 1.6 | 66.9 | 6.6 | -1.0 | **DEGRADA** |
| ArtùTsla ALTO | ArtuTsla_ALTO.set | 8 | 1.42 | 1.39 | 1.35 | 1.39 | -2 | -5 | 1.27 | 5.5 | 5.8 | 3.7 | 3.1 | **ROBUSTO** |
| ArtùTsla MEDIO | ArtuTsla_MEDIO.set | 18 | 1.42 | 1.33 | 1.30 | 1.33 | -2 | -5 | 0.87 | 4.3 | 4.7 | 3.2 | 2.6 | **ROBUSTO** |
| ArtùTsla PROP | ArtuTsla_PROP.set | 6 | 1.42 | 1.39 | 1.35 | 1.39 | -3 | -5 | 1.27 | 1.9 | 2.1 | 3.5 | 2.8 | **ROBUSTO** |
| DowNostro ALTO | DowNostro_ALTO.set | 1 | 2.77 | 2.67 | 2.52 | 2.67 | -4 | -9 | 2.52 | 5.3 | 6.0 | 7.8 | 6.3 | **ROBUSTO** |
| DowNostro CTRL | DowNostro_CTRL.set | 2 | 3.04 | 2.92 | 2.75 | 2.92 | -4 | -9 | 2.16 | 0.1 | 0.1 | 8.3 | 6.9 | **ROBUSTO** |
| DowNostro MEDIO | DowNostro_MEDIO.set | 10 | 2.38 | 2.30 | 2.19 | 2.30 | -3 | -8 | 1.30 | 3.8 | 4.1 | 5.1 | 4.2 | **ROBUSTO** |
| DowNostro PROP | DowNostro_PROP.set | 1 | 2.78 | 2.67 | 2.53 | 2.67 | -4 | -9 | 2.53 | 2.6 | 3.0 | 7.9 | 6.3 | **ROBUSTO** |
| JackTsla ALTO | JackTsla_ALTO.set | 8 | 1.98 | 1.92 | 1.87 | 1.92 | -3 | -5 | 1.44 | 3.7 | 3.9 | 5.1 | 4.5 | **ROBUSTO** |
| JackTsla MEDIO | JackTsla_MEDIO.set | 18 | 1.82 | 1.77 | 1.72 | 1.77 | -3 | -6 | 0.57 | 3.7 | 3.9 | 4.6 | 3.9 | **ROBUSTO** |
| JackTsla PROP | JackTsla_PROP.set | 6 | 1.99 | 1.93 | 1.87 | 1.93 | -3 | -6 | 1.44 | 1.7 | 1.8 | 5.1 | 4.5 | **ROBUSTO** |
| KiraTsla ALTO | KiraTsla_ALTO.set | 8 | 1.38 | 1.34 | 1.30 | 1.34 | -3 | -5 | 1.18 | 4.1 | 4.3 | 3.2 | 2.6 | **ROBUSTO** |
| KiraTsla MEDIO | KiraTsla_MEDIO.set | 17 | 1.30 | 1.25 | 1.22 | 1.25 | -3 | -6 | 0.88 | 3.6 | 4.0 | 2.6 | 1.9 | **ROBUSTO** |
| KiraTsla PROP | KiraTsla_PROP.set | 6 | 1.28 | 1.24 | 1.20 | 1.24 | -3 | -6 | 1.18 | 1.6 | 1.8 | 2.2 | 1.5 | **ROBUSTO** |
| NasLory ALTO | NasLory_ALTO.set | 5 | 1.56 | 1.48 | 1.33 | 1.48 | -8 | -18 | 0.89 | 8.5 | 9.7 | 2.1 | 1.1 | **ROBUSTO** |
| NasLory MEDIO | NasLory_MEDIO.set | 12 | 1.42 | 1.34 | 1.23 | 1.34 | -5 | -11 | 0.89 | 5.4 | 6.0 | 1.7 | 0.9 | **ROBUSTO** |
| NasLory PROP | NasLory_PROP.set | 5 | 1.56 | 1.49 | 1.33 | 1.49 | -8 | -18 | 0.89 | 2.5 | 2.8 | 2.1 | 1.1 | **ROBUSTO** |
| ScalpTommy MEDIO | ScalpTommy_MEDIO.set | 52 | 1.48 | 1.40 | 1.35 | 1.40 | -5 | -12 | 1.11 | 3.7 | 4.7 | 6.2 | 3.7 | **ROBUSTO** |
| ArtùGolden MEDIO | ArtuGolden_MEDIO.set | 5 | 1.99 | 1.23 | 0.79 | 1.61 | -35 | -58 | 0.37 | 4.2 | 23.0 | 7.8 | -0.7 | **SENSIBILE** |
| GinoLeoPro ALTO | GinoLeoPro_ALTO.set | 3 | 2.08 | 1.19 | 0.69 | 1.59 | -43 | -67 | 0.30 | 7.1 | 70.1 | 8.8 | -0.8 | **SENSIBILE** |
| GinoLeoPro MEDIO | GinoLeoPro_MEDIO.set | 11 | 2.08 | 1.19 | 0.69 | 1.59 | -43 | -67 | 0.30 | 4.3 | 42.2 | 8.8 | -0.8 | **SENSIBILE** |
| GinoLeoPro PROP | GinoLeoPro_PROP.set | 3 | 2.08 | 1.19 | 0.69 | 1.59 | -43 | -67 | 0.30 | 2.1 | 21.1 | 8.8 | -0.8 | **SENSIBILE** |
| GinoLeoRush ALTO | GinoLeoRush_ALTO.set | 3 | 1.97 | 1.27 | 0.80 | 1.61 | -36 | -60 | 0.26 | 6.2 | 40.4 | 6.8 | -0.5 | **SENSIBILE** |
| GinoLeoRush MEDIO | GinoLeoRush_MEDIO.set | 3 | 1.97 | 1.27 | 0.80 | 1.61 | -36 | -60 | 0.26 | 3.7 | 24.2 | 6.8 | -0.5 | **SENSIBILE** |
| GinoLeoRush PROP | GinoLeoRush_PROP.set | 3 | 1.97 | 1.27 | 0.80 | 1.61 | -36 | -60 | 0.26 | 1.9 | 12.6 | 6.8 | -0.5 | **SENSIBILE** |
| GoldenArtu | GoldenArtu.set | 6 | 2.24 | 1.94 | 1.63 | 1.98 | -13 | -27 | 1.63 | 2.0 | 2.2 | 1.6 | 0.9 | **SENSIBILE** |
| GoldenZoe_H4 | GoldenZoe_H4.set | 1 | 1.65 | 1.40 | 1.16 | 1.53 | -15 | -30 | 1.16 | 1.8 | 2.9 | 4.6 | 0.9 | **SENSIBILE** |
| HangsanJPY ALTO | HangsanJPY_ALTO.set | 2 | 1.99 | 1.39 | 0.99 | 1.39 | -30 | -51 | 0.88 | 7.4 | 16.0 | 6.1 | 0.1 | **SENSIBILE** |
| HangsanJPY MEDIO | HangsanJPY_MEDIO.set | 11 | 2.16 | 1.69 | 1.31 | 1.69 | -24 | -41 | 0.87 | 2.8 | 4.7 | 2.8 | 0.6 | **SENSIBILE** |
| HangsanJPY PROP | HangsanJPY_PROP.set | 2 | 1.99 | 1.39 | 0.99 | 1.39 | -30 | -51 | 0.88 | 2.0 | 4.3 | 6.1 | 0.1 | **SENSIBILE** |
| ScalpTommy ALTO | ScalpTommy_ALTO.set | 6 | 1.46 | 1.40 | 1.32 | 1.40 | -4 | -10 | 1.17 | 6.9 | 8.3 | 6.2 | 3.7 | **SENSIBILE** |
| ScalpTommy PROP | ScalpTommy_PROP.set | 6 | 1.46 | 1.40 | 1.32 | 1.40 | -4 | -10 | 1.17 | 2.0 | 2.5 | 6.2 | 3.8 | **SENSIBILE** |
| StefyGold MEDIO | StefyGold_MEDIO.set | 10 | 2.35 | 1.31 | 0.58 | 1.42 | -45 | -77 | 0.00 | 2.2 | 17.2 | 12.0 | -1.0 | **SENSIBILE** |
| YenStefy ALTO | YenStefy_ALTO.set | 3 | 1.53 | 1.40 | 1.28 | 1.40 | -10 | -19 | 1.23 | 0.8 | 0.9 | 2.1 | 1.1 | **SENSIBILE** |
| YenStefy MEDIO | YenStefy_MEDIO.set | 6 | 1.52 | 1.39 | 1.25 | 1.39 | -9 | -18 | 1.09 | 0.5 | 0.7 | 1.5 | 0.8 | **SENSIBILE** |
| YenStefy PROP | YenStefy_PROP.set | 3 | 1.53 | 1.40 | 1.28 | 1.40 | -10 | -19 | 1.23 | 0.2 | 0.3 | 2.1 | 1.1 | **SENSIBILE** |

Mediane sulle finestre. Set: {'DEGRADA': 22, 'SENSIBILE': 18, 'ROBUSTO': 17}.

## 3. Previsioni

- P1 (75%) gambe oro con stop su ordine SENSIBILI/DEGRADA nel C > 50%: osservato 100% (72 report): **giusta**.
- P2 (70%) D1 oro (GinoLeo, ClauOro, ArtuGolden) restano ROBUSTI: osservato 0% robusti (44 report): **sbagliata** (il guadagno medio per operazione e piccolo rispetto a 2 USD/oncia di slippage).
- P3 (60%) indici robusti nel B e SENSIBILI nel C < 40%: PF B >= 1,15 nel 93% dei report, SENSIBILE/DEGRADA 19%: **giusta**.
- P4 (65%) nessun set con n < 150 e PF A < 1,3 e ROBUSTO: 9 robusti su 20: **sbagliata**.
- P5 (60%) PF mediano oro -10% nel B: dPF B mediano sui report oro -58%: **giusta**.

## 4. Lettura e limiti
- Con lo slippage MISURATO (oro 1,95 USD/oncia in ingresso) le gambe oro con tanti trade piccoli (Golden*, StefyGold, MaxGold, LoryXau, EmilyXau, ClauOro, GinoLeo, ArtuGolden) perdono il vantaggio nel B e crollano nel C: il loro guadagno medio per operazione e dello stesso ordine dello slippage. Con lo scenario scalato sulla volatilita (Bvol) restano sopra 1,0-1,5, ma e un proxy.
- Indici (DowCla, NasLory, ScalpTommy) e Tesla (Kira, ArtuTsla, Jack) restano ROBUSTI nella maggior parte delle finestre: slippage piccolo rispetto al guadagno per operazione (PF -3/-6% nel B). YenStefy robusto in 2 finestre su 3; HangsanJPY (=YenZoe) SENSIBILE: PF -24% nel B e -41% nel C, ma lo slippage USDJPY e ASSUNTO (1 fill reale): da confermare. Tesla e USDJPY: slippage ASSUNTO.
- GoldenArtu e GoldenZoe H4 (pochi trade grandi) perdono 13-15% (B) e 27-30% (C) del PF ma restano > 1,15.
- Limiti: slippage da 8-10 fill (oro), 3-6 (indici); valuta EUR assunta; DD sulla curva dei chiusi; set di terzi in campione; nessun ritardo simulato oltre quello implicito nelle medie; i set senza report modellabile o con simbolo non misurato non compaiono.

## 5. Copertura dei file .set
Repo: 235 file .set; set con report modellabile nel container: 57 nomi (di cui 48 con file in forward_demo). Il resto (EURUSD/GBPUSD/DAX/S&P/argento/petrolio/Bitcoin/Nikkei, set mai provati nel tester, set di terzi senza report) non e modellabile con i dati attuali.
