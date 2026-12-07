# Conto finanziato 80k, guadagno ANNO PER ANNO (07/12/2026)

Richiesta di Claudio ('rifai la tabella anno per anno'). Stesso simulatore di `FUNDED_ANNUO_STIMA_2026-12-07.md` (`funded_annuo.py` con `ANNI=1`): 12 mesi di calendario per ogni anno, dal 1 gennaio al 31 dicembre, saldo di partenza 80.000, lotti composti, guardiano 4,7% giornaliero e stop 9,5% totale. Dati `FUNDED_ANNUO_ANNI_DATI_2026-12-07.csv`, `..._FINESTRE.csv`, `FUNDED_ANNUO_ANNI_RIEPILOGO_2026-12-07.csv` (60 combinazioni; 6 hanno almeno un anno violato e sono escluse dalla tabella).

Guadagno lordo del singolo anno, in % di 80.000 (x 800 = EUR). *Giorno peggiore* = massima perdita giornaliera con flottante nei 6 anni prima dell'intervento del guardiano (oltre 5% = ci si affida al guardiano).

| Combinazione | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Media | Peggiore | Giorno peggiore* |
|---|---|---|---|---|---|---|---|---|---|
| base x1,5 + Max + Emily + Yen + Dow (MEDIO) | 39,8% | 15,4% | 40,4% | 55,4% | 26,7% | 66,9% | 40,8% | 15,4% | 4,5% |
| base x1 + Max + Emily + Yen + Dow (ALTO) | 23,8% | 31,0% | 40,4% | 53,5% | 16,4% | 72,8% | 39,6% | 16,4% | 6,8% ⚠️ |
| base x1 + Max + Emily + Yen + Dow (MEDIO) | 32,2% | 18,4% | 37,7% | 49,4% | 22,7% | 55,7% | 36,0% | 18,4% | 4,1% |
| base x1 + Emily + Yen + Dow (ALTO) | 22,4% | 15,7% | 34,7% | 49,9% | 26,0% | 55,2% | 34,0% | 15,7% | 5,9% ⚠️ |
| base x1,5 + Emily + Yen + Dow (MEDIO) | 33,2% | 4,6% | 25,6% | 44,9% | 23,8% | 53,8% | 31,0% | 4,6% | 4,5% |
| base x1 + Emily + Yen + Dow (MEDIO) | 25,7% | 7,3% | 23,2% | 39,2% | 19,9% | 42,9% | 26,4% | 7,3% | 4,1% |
| base x1 + Emily + Yen (MEDIO) | 20,8% | 7,9% | 20,6% | 32,5% | 14,7% | 32,5% | 21,5% | 7,9% | 3,3% |
| base x1 + Emily + Lory + Niky + Yen + Dow (PROP) | 24,4% | 9,3% | 17,5% | 34,6% | 20,3% | 38,1% | 24,0% | 9,3% | 4,2% |
| base x1 + Max + Emily + Yen + Dow (PROP) | 22,9% | 6,1% | 20,6% | 29,4% | 15,6% | 37,3% | 22,0% | 6,1% | 2,4% |
| base x1 + Emily (MEDIO) | 14,6% | 2,5% | 15,2% | 26,0% | 16,3% | 28,1% | 17,1% | 2,5% | 2,9% |
| Emily + Yen + Dow (MEDIO) | 11,7% | 12,8% | 18,3% | 28,3% | 12,2% | 23,2% | 17,8% | 11,7% | 3,6% |
| Yen + Dow (MEDIO) | 10,5% | 5,3% | 7,9% | 12,7% | 3,5% | 13,5% | 8,9% | 3,5% | 2,9% |
| base x1,5 | 20,5% | -7,1% | 6,6% | 14,4% | 11,4% | 27,9% | 12,3% | -7,1% | 2,4% |
| base x1 | 13,4% | -4,7% | 4,4% | 9,5% | 7,5% | 17,9% | 8,0% | -4,7% | 1,6% |

## Limiti
1. 6 anni di calendario, uno solo per cella: nessuna mediana, nessuna sovrapposizione. 2021 (oro piatto/in calo) e 2024 (calo e rimbalzo) sono gli anni piu deboli; 2025 (oro +60%) il migliore.
2. Un solo regime di mercato (oro in rialzo 2022-25); lordo, prima di split, tasse e costi; nessun anno con oro in forte ribasso (2013-15 non ha i dati delle gambe nuove).
3. Il guardiano e i limiti prop sono simulati esatti (nessun gap); Zoe e Artu non leggono il Guardian.
4. Nessun consiglio su taglie: decide Claudio.
