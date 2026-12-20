# UBS R80 - ScalpTommy MEDIO, plateau del break-even: risultati (20/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR80_20261219_2306`, 18/18 passate valide. Parser `backtest_pipeline/ubs_r80_parse.py` (corretto un mio errore di formato nella stampa), uscita completa in `report/UBS_NOTTE/RISULTATI_R80_2026-12-20.txt`. Criteri e previsioni scritti prima: `UBS_R80_CRITERI_2026-12-19.md`.

**G0 PASSA:** il 2000 di R80 = il 2000 di R78 al centesimo nelle 3 finestre (639 / 441 / 276 op, PF 1,51 / 1,67 / 1,55).

| Exit_BE_start | W1 PF, netto % C0, netto/DD | W2 PF, netto %, netto/DD | T PF, netto %, netto/DD | Gate A | anni migliorati |
|---|---|---|---|---|---|
| C0 (nessuno) | 1,34 / 100% / 5,67 | 1,46 / 100% / 6,09 | 1,48 / 100% / 4,34 | - | - |
| 1750 | 1,50 / 89% / 5,59 | 1,70 / 98% / 8,43 | 1,59 / 84% / 5,37 | NO (W1 netto/DD sotto 6,24) | 5/7 |
| 2000 | 1,51 / 94% / 7,19 | 1,67 / 98% / 8,18 | 1,55 / 82% / 4,96 | SI | 5/7 |
| 2250 | 1,47 / 91% / 6,41 | 1,62 / 95% / 8,08 | 1,54 / 82% / 4,95 | SI | 5/7 |
| 2500 | 1,43 / 88% / 5,96 | 1,61 / 99% / 7,52 | 1,52 / 82% / 4,95 | NO (W1) | 4/7 |
| 3000 | 1,38 / 82% / 5,53 | 1,59 / 101% / 8,70 | 1,46 / 79% / 4,28 | NO (W1, T) | 5/7 |
| 4000 | 1,35 / 84% / 6,15 | 1,58 / 105% / 8,35 | 1,42 / 77% / 3,79 | NO (W1, T) | 5/7 |

**Verdetto pre-registrato: plateau 1 su 5 (solo 2250 passa il gate A, oltre al controllo 2000) = "il 2000 era un picco isolato" (<= 1).** Gate B stretto (R78): 0 valori. Nessuna ipotesi di adozione (serviva plateau >= 4/5).

Letture:
- Il vantaggio e **stretto**: 2000-2250 reggono, 1750 non migliora il netto/DD in W1 e da 2500 in su il beneficio si spegne in W1 e nel tick. Il break-even migliora PF e DD ma costa il 6-18% di netto: e un cambio di profilo (meno rischio, meno guadagno), non un edge nuovo.
- Per anno (W1+W2 uniti, netto/DD chiuso): il 2021 e il 2022 peggiorano con TUTTI i valori; migliorano 2020, 2023, 2024, 2025, 2026 (per 2000 e 2250 5/7, per 2500 4/7).
- W2 (2024-26) migliora al crescere del valore (netto fino a 105%); T (tick 2025-26) peggiora: le due finestre si sovrappongono quasi del tutto ma non concordano sul valore migliore, un altro segno di instabilita.
- Il DD in W1 dei valori >= 2500 (3.658-3.938) e sopra quello del 2000 (3.484).

Previsioni: P1 si (92%), P2 no (35%, giusta), P3 no (12%, giusta), P4 si (55%, giusta), P5 no (10%, giusta), P6 no (40%, giusta), P7 si (60%, giusta), P8 si (40%, **sbagliata**), P9 si (55%, giusta) = **8/9**.

Limiti: stesse finestre di R78 (non indipendenti), 1 minuto in W1/W2, nessuno slippage/richieste/giorno (ogni spostamento del break-even e una modifica che conta nelle 2.000 richieste FTMO), set di terzi. Contatore prove ScalpTommy 33. **Set vivo 994012 invariato; nessun cambio al break-even.** Nessun consiglio su taglie.
