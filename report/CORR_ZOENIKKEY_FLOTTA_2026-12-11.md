# Correlazione di ZoeNikkey (JP225 C15) con la flotta (11/12/2026)

Script `backtest_runner/simulatore/corr_zoenikkey.py`, dati `CORR_ZOENIKKEY_FLOTTA_DATI_2026-12-11.csv`. Serie ZoeNikkey MEDIO con venerdi dalle operazioni vere del tester BCM R49: A = 1 minuto (211 giorni con chiusure), T = tick 2025-26 (187). PROP e ALTO sono la stessa serie scalata sui lotti: la correlazione non cambia. Flotta: stessi dati di `CORR_3NUOVI_FLOTTA` (R realizzato per Zoe, Artu, ClauBigben, GoldichiClau; euro realizzati per le gambe UBS MEDIO venerdi-safe). Profitti a chiusura per mese e settimana, soglia di riferimento |rho| <= 0,5. Finestre: A 10/2024-11/2026 (26 mesi), T 01/2025-11/2026 (23 mesi).

| flotta | A mensile | A settim. | T mensile | T settim. | IC 95% A mensile |
|---|---|---|---|---|---|
| Zoe | **-0,56** | -0,17 | **-0,62** | -0,19 | -0,78..-0,22 |
| GoldichiClau | -0,49 | -0,31 | -0,50 | -0,27 | -0,73..-0,12 |
| NasLory | -0,35 | 0,02 | -0,48 | -0,06 | -0,65..0,05 |
| GoldenNiky | -0,32 | 0,09 | -0,44 | 0,04 | -0,63..0,08 |
| Artu | -0,29 | -0,03 | -0,31 | -0,04 | -0,61..0,11 |
| GoldenLory | -0,20 | 0,04 | -0,30 | 0,01 | -0,55..0,20 |
| GoldenEmily | -0,14 | 0,03 | -0,25 | 0,01 | -0,50..0,26 |
| DowCla | -0,02 | -0,02 | -0,19 | -0,04 | -0,41..0,37 |
| ClauBigben | -0,02 | -0,12 | -0,12 | -0,10 | -0,40..0,37 |
| StefyGold | 0,19 | 0,09 | 0,12 | 0,09 | -0,21..0,54 |
| YenZoe | 0,30 | 0,00 | 0,32 | -0,02 | -0,10..0,62 |
| GoldenCla | 0,36 | 0,13 | 0,19 | 0,12 | -0,03..0,66 |
| ClauOro | 0,39 | 0,09 | 0,20 | 0,05 | 0,00..0,67 |
| GoldenMax | **0,46** | 0,19 | 0,38 | 0,17 | 0,09..0,72 |

(Altre gambe in csv: ArtuGolden, ZoeGoldie, GoldHarbor, MaxGold, GoldenTommy: |rho| <= 0,24 mensile.)

## Lettura
- Nessuna correlazione positiva sopra 0,5: il massimo e GoldenMax 0,46 (A) / 0,38 (T), con intervalli larghi. **ZoeNikkey e scorrelato dalla flotta**, in particolare dal Dow e dal Nasdaq (DowCla -0,02/-0,19, NasLory -0,35/-0,48): il Nikkei non ha seguito gli indici USA in questi mesi.
- Settimanale: tutto entro +-0,31.
- **Le uniche cifre oltre |0,5| sono NEGATIVE** (Zoe -0,56/-0,62, GoldichiClau -0,49/-0,50): nei mesi in cui l'oro trend-long guadagna, ZoeNikkey perde. Con 23-26 mesi e un regime (oro in forte rialzo) e probabile una coincidenza, non una copertura stabile; settimanale -0,17/-0,31.
- Limiti: 23-26 punti mensili (IC ampi), un solo regime, set con IS dichiarato 2021-25 (in gran parte in campione), serie del tester a 0,1-lotti scalate, nessun flottante (solo profitti a chiusura), le correlazioni di Zoe/Artu/ClauBigben/GoldichiClau sono su R e le altre su euro. Nessun consiglio su taglie.
