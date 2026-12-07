# Conto finanziato 80k: guadagno annuo stimato per combinazione (07/12/2026)

Richiesta di Claudio: 'stima delle combinazioni migliori, avendo superato la challenge a due step, guadagno annuo dal piu alto al piu basso, rispettando i DD giornalieri'; conto 80k. Script `backtest_runner/simulatore/funded_annuo.py` (stesse serie giornaliere con minimi flottanti del challenge: base 4 EA, 6 Golden, YenZoe, DowCla; Friday-safe), dati `FUNDED_ANNUO_DATI_2026-12-07.csv`, `..._FINESTRE.csv`, `FUNDED_ANNUO_RIEPILOGO_2026-12-07.csv`.

**Metodo:** 67 finestre di 12 mesi, una per mese di partenza da 01/2020 a 07/2025 (dati fino a 31/07/2026), dal saldo 80.000, lotti proporzionali al saldo (composto), **guardiano a 4,7% giornaliero** (chiude tutto e blocca il giorno) **e stop definitivo a -9,5% totale statico** (limiti FTMO 5% / 10%). Una finestra e 'violata' se il conto perde il 9,5% (fuori) o il giornaliero sfonda il 5% per gap. 'Base' = Zoe 0,5 / Artu 0,9 / ClauBigben 0,5 / GoldichiClau 0,15 (x1 = i set attuali; x0,5 e x1,5 scalano tutti i rischi). 'Gambe' = profilo PROP/MEDIO/ALTO dei set nostri aggiunti (Emily, Max, Lory, Niky, YenZoe, DowCla). Mostrate le combinazioni con <= 2% di finestre violate (45 su 60); le altre (ALTO con Max/Lory/Niky: 3-61% violate) sono nel CSV.

Colonne: mediano = mediana del guadagno lordo sui 12 mesi (% di 80.000; EUR = % x 800); prudente = mediana delle partenze 2020-21 (oro piatto/in calo); ottimista = partenze 2024-25 (oro in forte rialzo); peggior 10% = decimo percentile; 'giorno peggiore senza guardiano' = massima perdita giornaliera con flottante prima che il guardiano intervenga (> 5% = ci si affida al guardiano); 'guardiano scatta' = quota di finestre in cui ha chiuso almeno una volta.

| # | Combinazione | Gambe | Base | Mediano/anno | Prudente (2020-21) | Ottimista (2024-25) | Peggior 10% | Giorno peggiore senza guardiano | Guardiano scatta |
|---|---|---|---|---|---|---|---|---|---|
| 1 | base+Max+Emily+Yen+Dow | MEDIO | x1.5 | 40.8% (32.654 EUR) | 22.2% | 48.9% | 18.7% | 6.1% ⚠️ | 6% |
| 2 | base+Max+Emily+Yen+Dow | MEDIO | x1 | 36.6% (29.243 EUR) | 22.6% | 42.5% | 21.6% | 6.0% ⚠️ | 6% |
| 3 | base+Emily+Yen+Dow | MEDIO | x1.5 | 32.0% (25.604 EUR) | 10.5% | 44.0% | 7.6% | 4.5% | 0% |
| 4 | base+Max+Emily+Yen+Dow | MEDIO | x0.5 | 31.4% (25.127 EUR) | 22.8% | 35.0% | 21.1% | 5.9% ⚠️ | 6% |
| 5 | base+Emily | ALTO | x1.5 | 30.3% (24.226 EUR) | 10.1% | 37.1% | 8.1% | 4.8% | 7% |
| 6 | base+Emily+Yen | ALTO | x1.5 | 30.2% (24.145 EUR) | 19.2% | 43.4% | 17.2% | 5.7% ⚠️ | 27% |
| 7 | base+Emily+Yen | ALTO | x1 | 28.5% (22.819 EUR) | 19.7% | 36.5% | 18.6% | 5.5% ⚠️ | 18% |
| 8 | base+Emily+Yen+Dow | MEDIO | x1 | 27.7% (22.161 EUR) | 12.0% | 35.8% | 9.6% | 4.1% | 0% |
| 9 | Max+Emily+Yen+Dow | MEDIO | x0 | 27.7% (22.156 EUR) | 24.5% | 27.8% | 17.8% | 5.8% ⚠️ | 6% |
| 10 | base+Emily+Lory+Niky+Yen+Dow | PROP | x1.5 | 27.3% (21.855 EUR) | 10.7% | 40.5% | 8.1% | 4.6% | 0% |
| 11 | base+Max+Emily+Yen+Dow | PROP | x1.5 | 27.1% (21.651 EUR) | 8.9% | 36.4% | 5.6% | 3.1% | 0% |
| 12 | base+Emily | ALTO | x1 | 25.5% (20.424 EUR) | 11.0% | 29.1% | 8.6% | 4.5% | 0% |
| 13 | base+Emily+Yen | MEDIO | x1.5 | 25.1% (20.075 EUR) | 12.3% | 33.0% | 8.2% | 3.5% | 0% |
| 14 | base+Emily+Yen | ALTO | x0.5 | 25.0% (20.002 EUR) | 20.7% | 29.1% | 17.9% | 5.4% ⚠️ | 18% |
| 15 | base+Emily+Lory+Niky+Yen+Dow | PROP | x1 | 24.1% (19.306 EUR) | 12.0% | 32.4% | 10.3% | 4.2% | 0% |
| 16 | base+Emily+Yen+Dow | PROP | x1.5 | 22.8% (18.245 EUR) | 3.6% | 33.6% | 0.2% | 2.8% | 0% |
| 17 | base+Emily | MEDIO | x1.5 | 22.5% (17.998 EUR) | 6.6% | 30.0% | 2.7% | 3.4% | 0% |
| 18 | base+Max+Emily+Yen+Dow | PROP | x1 | 22.0% (17.592 EUR) | 9.8% | 28.4% | 7.8% | 3.0% | 0% |
| 19 | base+Emily+Yen+Dow | MEDIO | x0.5 | 21.7% (17.387 EUR) | 12.7% | 28.3% | 11.4% | 3.8% | 0% |
| 20 | Emily+Yen | ALTO | x0 | 21.4% (17.106 EUR) | 22.7% | 21.0% | 13.4% | 5.2% ⚠️ | 18% |
| 21 | base+Emily | ALTO | x0.5 | 21.2% (16.921 EUR) | 9.7% | 22.6% | 8.1% | 4.2% | 0% |
| 22 | base+Emily+Yen | MEDIO | x1 | 20.8% (16.675 EUR) | 12.4% | 26.5% | 10.3% | 3.4% | 0% |
| 23 | base+Emily+Lory+Niky+Yen+Dow | PROP | x0.5 | 19.5% (15.623 EUR) | 12.9% | 24.9% | 12.2% | 3.9% | 0% |
| 24 | base+Emily | MEDIO | x1 | 18.7% (14.924 EUR) | 6.6% | 23.0% | 4.6% | 2.9% | 0% |
| 25 | base+Emily+Yen | PROP | x1.5 | 18.2% (14.585 EUR) | 3.5% | 26.5% | 0.7% | 2.7% | 0% |
| 26 | base+Max+Emily+Yen+Dow | PROP | x0.5 | 18.2% (14.561 EUR) | 10.9% | 21.5% | 10.1% | 2.9% | 0% |
| 27 | base+Emily+Yen+Dow | PROP | x1 | 18.1% (14.488 EUR) | 4.5% | 25.6% | 2.3% | 2.4% | 0% |
| 28 | Emily+Yen+Dow | MEDIO | x0 | 17.9% (14.325 EUR) | 13.0% | 21.4% | 11.7% | 3.6% | 0% |
| 29 | base+Emily+Yen | MEDIO | x0.5 | 17.3% (13.805 EUR) | 12.2% | 20.4% | 10.9% | 3.2% | 0% |
| 30 | base+Emily | PROP | x1.5 | 16.5% (13.164 EUR) | 0.7% | 25.2% | -1.4% | 2.6% | 0% |
| 31 | base+Emily | MEDIO | x0.5 | 14.3% (11.413 EUR) | 6.1% | 16.5% | 5.1% | 2.6% | 0% |
| 32 | base+Emily+Yen | PROP | x1 | 14.1% (11.259 EUR) | 4.6% | 18.8% | 2.8% | 2.0% | 0% |
| 33 | base+Emily+Yen+Dow | PROP | x0.5 | 13.7% (10.986 EUR) | 5.5% | 18.1% | 4.3% | 2.1% | 0% |
| 34 | Emily+Yen | MEDIO | x0 | 13.4% (10.741 EUR) | 13.6% | 12.6% | 8.0% | 3.1% | 0% |
| 35 | Max+Emily+Yen+Dow | PROP | x0 | 13.3% (10.632 EUR) | 11.5% | 14.4% | 8.6% | 2.8% | 0% |
| 36 | base+Emily | PROP | x1 | 12.9% (10.357 EUR) | 2.4% | 17.6% | 0.6% | 1.8% | 0% |
| 37 | Yen+Dow | ALTO | x0 | 10.5% (8.373 EUR) | 9.6% | 16.0% | 5.7% | 4.9% | 18% |
| 38 | base+Emily+Yen | PROP | x0.5 | 10.0% (8.014 EUR) | 5.7% | 12.6% | 4.8% | 1.5% | 0% |
| 39 | Emily+Yen+Dow | PROP | x0 | 9.0% (7.237 EUR) | 6.1% | 11.5% | 5.5% | 1.9% | 0% |
| 40 | base+Emily | PROP | x0.5 | 9.0% (7.231 EUR) | 3.2% | 11.0% | 2.2% | 1.4% | 0% |
| 41 | Yen+Dow | MEDIO | x0 | 7.9% (6.322 EUR) | 5.5% | 11.8% | 3.6% | 2.9% | 0% |
| 42 | base | - | x1 | 7.5% (6.006 EUR) | -1.8% | 13.7% | -4.2% | 1.6% | 0% |
| 43 | Emily+Yen | PROP | x0 | 6.4% (5.123 EUR) | 6.3% | 5.9% | 3.8% | 1.4% | 0% |
| 44 | Yen+Dow | PROP | x0 | 4.2% (3.338 EUR) | 2.4% | 6.7% | 1.8% | 1.7% | 0% |
| 45 | base | - | x0.5 | 3.7% (2.976 EUR) | -0.9% | 6.7% | -2.1% | 0.8% | 0% |

## Limiti
1. **Un solo regime:** 2020-26 con oro in rialzo (2024-25 oro +80%); le partenze 2020-21 sono la lettura prudente, non un caso peggiore (2013-15 oro in calo non e nei dati delle gambe nuove).
2. Lordo: nessuna divisione dei profitti con la prop, nessuna tassa, nessun costo di VPS; guadagni composti sul saldo.
3. Le combinazioni con 'giorno peggiore senza guardiano' > 5% dipendono dal guardiano: Zoe e Artu non lo leggono, serve il Guardian v1.18 attivo sul conto (nessun fail-safe se si ferma); a gap superiori la chiusura non e esatta (simulata esatta).
4. Max, Emily, Lory, Niky, base sono tutti oro: un solo mercato; FTMO: strategia unica e tetto per EA di terzi (Golden/YenZoe/DowCla sono set di terzi con i nostri magic).
5. Una sola fase, nessun payout intermedio, nessun fermo se si e +10%. NasLory escluso (dati solo 2024-26, 22 mesi). Nessun consiglio su taglie: decide Claudio.
