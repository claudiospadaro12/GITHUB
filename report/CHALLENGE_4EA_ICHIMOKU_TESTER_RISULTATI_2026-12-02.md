# Challenge 80.000 con Ichimoku v3.10 (cifre del tester BCM): risultati (02/12/2026)
Criteri e previsioni scritti prima: `CHALLENGE_4EA_ICHIMOKU_TESTER_CRITERI_2026-12-02.md`. Script `backtest_runner/simulatore/ichimoku_tester_trades.py` (1.778 operazioni vere del tester -> R, swap 5,5%, flottante H1) e `challenge_4ea_ichimoku_tester.py`; dati `CHALLENGE_4EA_ICHIMOKU_TESTER_DATI_2026-12-02.csv`. Ichimoku dal tester, in R (con swap 5,5% e commissioni): 2004-14 PF 1,53, 2015-22 PF 1,09, 2023-26 PF 1,39, finestra tick PF 1,53; DD chiuso 37,4R.

**Regola scritta prima (0 fallite su A, giorno peggiore <= 3,5%, poi mediana minima): 11 combinazioni su 48 valide, come nella replica.**
| Combinazione | Complete A | Mediana A | Giorno peggiore | DD dal picco | Gruppo C (2025) |
|---|---|---|---|---|---|
| **Zoe 0,5 + Artu 0,9 + GBPUSD_H 0,9 + Ichimoku 0,15 (tester)** | 118/118 | **615,5 g (~20 mesi)** | 1,99% | 10,7% | 15/26, 324 g |
| stessa combinazione, replica Python venerdi | 118/118 | 584,5 g | 1,95% | 9,9% | 15/26, 326 g |
| Miglior mix senza Ichimoku (Zoe 0,9 + Artu 0,5 + GBPUSD_H 0,9) | 118/118 | 732,5 g (~24 mesi) | 1,99% | 11,1% | 14/26, 343 g |
- **Con le cifre vere del tester la combinazione vincente non cambia** (Zoe 0,5 + Artu 0,9 + GBPUSD_H 0,9 + Ichimoku PROP 0,15) ma la mediana sale da 584,5 a **615,5 giorni (+5%)**: il vantaggio su 732,5 senza Ichimoku scende dal 20% al **16%**. DD 10,7% contro 9,9% della replica.
- Ichimoku 0,30 e 0,50: **ancora nessuna combinazione senza fallite**; giorno peggiore sopra 3,5% in 12 combinazioni su 24; a Zoe 1,3 le fallite sulla storia lunga sono 53 senza Ichimoku, 67 con 0,15, 146 con 0,30, 155 con 0,50 (replica: 59 / 116 / 187).
- **Gruppo 2025:** le piu veloci (tutte complete) restano Zoe 1,3 + Ichimoku 0,50: 220 giorni (replica 171-227) ma con 35-42 fallite su 118 sulla storia lunga.
**Previsioni:** P1 (combinazione migliore invariata) giusta; P2 (mediana entro +-15% di 584,5) giusta (+5%); P3 (0,30 e 0,50 senza combinazioni a 0 fallite) giusta; P4 (vantaggio >= 10%) giusta (16%); P5 (gruppo C >= 15/26) giusta (15, al limite). 5/5.
**Limiti:** Ichimoku dal tester a 1 minuto fino al 2024-07 (il 2015-22 e debole: PF 1,09), una sola finestra recente con oro in rialzo, R medio non compounding, flottante H1 FTMO con orario convertito; Ichimoku e oro come Zoe e Artu (correlazione 0,44-0,49: vantaggio di tempo, non diversificazione). Nessun consiglio su taglie.
