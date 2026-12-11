# DD delle combinazioni per la challenge 80k (11/12/2026)
Stesse simulazioni dei report del 08-09/12 (script `backtest_runner/simulatore/challenge_3nuovi.py`, `challenge_sottoinsiemi*.py`, `challenge_mix_6gambe.py`, `challenge_riga4_moltiplicatori.py`, rieseguiti con la raccolta del DD; Guardian 4,7% che chiude tutto, stop totale 9,5%). 92 partenze 2020-25 (39 nella finestra NAS 2024-25). **Giorno peggiore** = perdita intragiornaliera massima prima del Guardian (% di 80.000); **DD totale** = massimo drawdown dal picco di equity (minimo intragiornaliero, % di 80.000) dentro un tentativo, massimo fra le partenze / mediana. Limiti FTMO: 5% giornaliero, 10% totale statico. Una finestra (oro in rialzo), nessun consiglio su taglie.

| # | Combinazione | Giorni | Fallite | Giorno peggiore | DD totale max / med |
|---|---|---|---|---|---|
| 1 | Riga 4 + StefyGold MEDIO | 109 | 0 | 4,73% | 9,50% / 4,72% |
| 2 | Riga 4 + StefyGold PROP + ClauOro PROP | 124,5 | 0 | 4,62% | 8,12% / 4,55% |
| 3 | Riga 4 + ClauOro MEDIO | 134,5 | 0 | 5,27% | 10,37% / 4,89% |
| 4 | Riga 4 | 142 | 0 | 4,04% | 7,78% / 4,05% |
| 5 | 4 EA + Emily, Lory, Niky, Yen, Dow PROP | 200 | 0 | 4,18% | 6,99% / 3,77% |
| 6 | 4 EA + Emily, Lory, Yen, Dow PROP | 220 | 0 | 3,36% | 6,46% / 3,49% |
| 7 | Zoe, Artu, Goldichi + Emily, Yen, Dow PROP | 243 | 0 | 2,38% | 6,14% / 3,20% |
| 8 | Zoe, Artu + Emily, Dow PROP | 292 | 0 | 2,37% | 4,65% / 2,37% |
| 9 | 4 EA nostri soli (stesso simulatore) | 424 | 4 su 92 | 1,63% | 9,54% / 3,58% |
| - | Riga 4 + Stefy + ClauOro MEDIO | 104,5 | 4 | 5,39% | 14,31% / 5,44% |
| - | Riga 4 x1,25 | 141 | 6 | 5,04% | 10,09% / 5,02% |
| - | Riga 4 x1,5 | 126 | 13 | 6,05% | 11,64% / 5,90% |
| - | Riga 4 x2 | 81,5 | 22 | 8,00% | 14,84% / 6,61% |
| N1 | [NAS] Riga 4 | 95 | 0 | 2,16% | 4,06% / 2,99% |
| N2 | [NAS] + NasLory MEDIO | 59 | 0 | 3,16% | 7,35% / 4,14% |
| N3 | [NAS] + NasLory + Stefy + ClauOro MEDIO | 57 | 0 | 3,86% | 5,54% / 4,46% |
| N4 | [NAS] + NasLory + Stefy + ClauOro PROP | 71 | 0 | 2,91% | 4,54% / 3,91% |

Note: la riga 4 x1,0 da 77.600 e 173,5 giorni (stesso DD 4,04% / 7,87%); x1,5 qui 13 fallite (il 08/12 15: partenze e saldo di partenza diversi). La riga 9 e la base nel simulatore con Guardian (424 giorni, 76/92 passate), non il 507 giorni del simulatore di recupero.
