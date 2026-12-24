# UBS R100, indici USA mai misurati: risultati (24/12/2026)

**Cosa e:** 25 versioni di set di terzi (10 Nasdaq, 10 S&P 500, 5 Dow) cosi come consegnati, 0,1 lotti, deposito 100.000, motore UBS 9.5, 1 minuto (M, 2024-26) e tick reali 2025-01..2026-11-13 (T). Zip `ANNO_ORO_GRADINI_UBSR100_20261224_0018`, parser `backtest_pipeline/ubs_r100_parse.py` (50/50 report letti, operazioni e PF coincidono con l'intestazione dei report), dati `report/UBS_NOTTE/RISULTATI_R100_2026-12-24.csv`, `TRADES_R100_2026-12-24.csv`. Criteri e previsioni: `UBS_R100_CRITERI_2026-12-23.md` (cancelli: T PF >= 1,15 con >= 50 op [D1 >= 15], T/M >= 0,75, M PF >= 1,20).

## Esito: 4 set su 23 passano i tre cancelli
| set | mercato/TF | M PF (op) | T PF (op) | T/M | netto T su 100k | DD T | T 2025 / 2026 | T senza top3 |
|---|---|---|---|---|---|---|---|---|
| **B27** ustec h1 basa-2-7702 | Nasdaq H1 | 1,88 (261) | **1,58** (234) | 0,84 | +302 | 127 | 1,59 / 1,57 | 1,48 |
| **I3** IND_US30_3 | Dow D1 | 1,30 (165) | **1,21** (165) | 0,93 | +256 | 168 | 0,98 / 1,40 | 1,14 |
| **V3d** US30_VOL_M15_d | Dow M15 | 1,49 (142) | **1,43** (123) | 0,96 | +163 | 114 | 3,97 / 0,77 | 1,37 |
| **V3h** US30_VOL_M15_h | Dow M15 | 1,77 (130) | **1,43** (116) | 0,81 | +246 | 111 | 1,27 / 1,67 | 1,15 |

Gli altri 19 non passano: la causa piu comune e il PF a tick sotto 1,15 (N1A 1,09, N1E 1,11, U13 1,08, B10 0,96, NQ 1,06 con T/M 0,59, V3f 1,06 con T/M 0,76, tutti i volatility M15 Nasdaq/S&P lettera 0,69-1,06, U5a 0,78 con T/M 0,66). Tabella completa nel csv.

## Letture e limiti (da non cancellare con il "passa")
- **Netti minuscoli:** +163..+302 su 100.000 a 0,1 lotti in 23 mesi; sono edge piccoli, non rendimenti.
- **V3d decade:** PF tick 3,97 nel 2025 e 0,77 nel 2026 (netto 2026 -68). **I3** nel 2025 e a 0,98 e il suo PF viene dal 2026. **B27** e l'unico regolare (1,59 / 1,57) e con senza-top3 1,48; **V3h** 1,27 / 1,67 ma senza top3 1,15.
- **Fuori dal passaggio ma da tenere d'occhio:** quote di operazioni a cavallo del sabato (stima per ingresso/uscita): B27 2%, I3 9% (D1), V3d 2%, V3h 4%; nessun hard SL ne chiusura del venerdi nei set cosi come consegnati; 26 mesi con indici USA in rialzo; set di Wim/community con IS probabile 2020-23 (09/2024-11/2026 e fuori campione, ma una finestra sola).
- **Famiglia gia coperta:** tre dei quattro sono sul Dow (stesso mercato di DowCla, ScalpTommy, DowMax); B27 e il solo Nasdaq (stesso mercato di NasLory). Correlazione con la flotta NON misurata (servono i report di R29, R33, R63, R95).
- **US500b/c versione per stagione:** pooled la versione giusta batte la sbagliata (U5b 0,90 contro 0,70; U5c 1,14 contro 0,81) ma entrambi restano sotto il cancello M (1,20) e a tick (0,74 / 0,99): fuori.
- TF dei set "lettera" e dei basa/NQ = ipotesi mia dichiarata nei criteri (TF 0 nel file).

## Previsioni (scritte prima) contro il risultato
P1 tutte partono con >= 1 operazione: giusta. P2 almeno 1 passa: giusta. P3 almeno 4 passano (20%): giusta, esattamente 4. P4 versione giusta migliore in almeno uno dei due set (65%): giusta (pooled). P5 almeno 8 set con T/M < 0,75 (55%): **sbagliata** (solo 2: NQ 0,59, U5a 0,66; il 1 minuto non gonfia i M15 come temevo). P6 almeno 4 dei 6 volatility Nasdaq/S&P con T < 1,15: giusta (6 su 6). P7 almeno 1 dei 3 Dow VOL passa: giusta (V3d, V3h). P8 N1A/C/E entro 0,20 l'uno dall'altro: giusta (0,97-1,11). P9 la maggior parte dei passati con >= 60% del netto tick nel 2025: **sbagliata** (B27 47%, I3 negativo, V3h 39%; solo V3d oltre il 100%). P10 almeno 1 set con > 10% di operazioni a cavallo del sabato: giusta. **8 su 10.**

## Cosa ne segue (decide Claudio)
Passare = candidato, non promozione. Se vuoi proseguire, nell'ordine che consiglierei dai dati: **B27** (unico regolare nei due anni, Nasdaq) e **V3h**, poi correlazione con la flotta, varianti nostre +-20% stile R31/R61, poi set PROP/MEDIO/ALTO con venerdi + hard SL e un nome tuo PRIMA dell'uso. I3 e V3d sono piu deboli (2025 a 0,98 e 2026 a 0,77). Nessun consiglio su taglie.
