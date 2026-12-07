# Challenge 80k con NasLory (07/12/2026)

Script `backtest_runner/simulatore/nas_serie.py` (serie giornaliere di NasLory dalle 158 operazioni vere di R33 `W`, flottante con le barre M1 del Nasdaq HistData convertite in ora FTMO = New York + 7 h) e `challenge_nas.py` (stesso simulatore di `challenge_dow.py`), dati `CHALLENGE_NASLORY_DATI_2026-12-07.csv`. Conto 80.000 (limiti 5% giornaliero / 10% totale, obiettivo +10%), saldo di partenza 77.755,5 (dopo i due manuali), base = Zoe 0,5 + Artu 0,9 + ClauBigben 0,5 + GoldichiClau 0,15 (venerdi-safe). **39 partenze settimanali dal 01/10/2024 al 30/06/2025; dati fino al 31/07/2026 (dopo non c'e il Nasdaq M1: le ultime 26 operazioni NasLory, ago-nov 2026, sono escluse e la simulazione si ferma li).** Regola scritta prima come sempre: 0 fallite, giorno peggiore <= 3,5%, poi tempo minimo. Due scenari: senza e con Guardian 4,7% (stop totale 9,5%).

## Risultati (partenze completate / fallite / aperte a fine dati, mediana giorni, giorno peggiore flottante)
| Combinazione | Compl. | Fall. | Aperte | Giorni | Peggior giorno |
|---|---|---|---|---|---|
| base 4 EA | 29/39 | 0 | 10 | 305 | 1,2% |
| base + NasLory PROP | 30/39 | 0 | 9 | 142 | 1,3% |
| base + NasLory MEDIO | 31/39 | 0 | 8 | 84 | 2,4% |
| base + NasLory ALTO | 32/39 | **6** | 1 | 63,5 | 3,7% |
| base + Emily + YenZoe MEDIO (riferimento) | 39/39 | 0 | 0 | 179 | 2,1% |
| ... + NasLory PROP | 39/39 | 0 | 0 | **106** | 2,6% |
| ... + NasLory MEDIO | 39/39 | 0 | 0 | **78** | 3,2% |
| ... + NasLory ALTO | 35/39 | 4 (7 con Guardian) | 0 | 60 | 3,8% |
| base + Emily + YenZoe MEDIO + DowCla MEDIO | 39/39 | 0 | 0 | 115 | 2,1% |
| ... + NasLory PROP | 39/39 | 0 | 0 | 88 | 2,6% |
| ... + NasLory MEDIO | 39/39 | 0 | 0 | **71** | 3,2% |
| YenZoe MEDIO + DowCla MEDIO + NasLory MEDIO (zero oro, zero base) | 39/39 | 0 | 0 | 206 | 2,6% |
| NasLory MEDIO da solo | 15/39 | 0 | 24 | 144 | 2,0% |

(I tempi sono su partenze con ~13 mesi di dati davanti; le "aperte" sono quelle che non finiscono entro il 31/07/2026: confronta le mediane solo fra righe con la stessa quota di completate.) Il Guardian 4,7% non interviene mai (0 chiusure); solo con ALTO trasforma 4 fallite in 7 per lo stop totale 9,5%, e con DowCla + NasLory MEDIO costa 1 partenza su 39 nel solo scenario Guardian (stop 9,5%).

## Lettura
- **Con la regola scritta la combinazione migliore e base + Emily + YenZoe MEDIO + DowCla MEDIO + NasLory MEDIO: 39/39, 0 fallite, 71 giorni (~2,3 mesi), peggior giorno 3,2%.** Senza DowCla: 78 giorni, stesso giorno peggiore. NasLory ALTO fallisce (4-7 su 39 per lo stop totale, giorno peggiore 3,7-3,8%).
- NasLory accorcia molto i tempi (179 -> 106 con PROP, -> 78 con MEDIO), ma **il periodo e di 22 mesi con il Nasdaq in forte rialzo (NasLory MEDIO da solo fa +14.711 in 2024-26) e i numeri non sono estrapolabili**: nel 2020-26 della flotta (oro in calo nel 2021-22) o con indici in ribasso nessuno li ha misurati. NasLory vale 158 operazioni in 22 mesi, un solo edge, set di Wim.
- **Il giorno peggiore insieme a DowCla** (somma dei minimi flottanti dei due set MEDIO, 220 giorni dal 26/09/2024): Nasdaq -2,03%, Dow -2,23%, **insieme -2,41%** (16/07/2026: Nasdaq -362 e Dow -1.569; 17/10/2025: Nasdaq -1.625 e Dow -266). Solo 5 giorni con entrambi sotto -0,5%; correlazione giornaliera dei minimi -0,16. A differenza dei profitti mensili (0,44-0,64), i giorni neri non coincidono qui, ma 220 giorni non bastano a escludere un giorno nero comune (Nasdaq e Dow sono lo stesso mercato USA).
- Il giorno peggiore di 3,2% con NasLory MEDIO viene dal giorno in cui oro/Nasdaq si muovono insieme (base oro + NasLory), non dal Dow: sotto il 3,5% della regola, margine 0,3 punti.

## Limiti
Una sola finestra con indici in rialzo; flottante di NasLory dal M1 HistData (prezzi simili ma non identici al feed BCM/FTMO); lotti fissi sulle serie (il lotto scala col prezzo del Nasdaq); costo di richiusura del Guardian per Zoe/Artu non simulato; simbolo FTMO `US100.cash` e versione `FTMO/` 21:30 non provati; FTMO: strategia unica, EA di terzi sotto il tetto. Nessun consiglio su taglie: decide Claudio.
