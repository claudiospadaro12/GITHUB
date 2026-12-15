# Correlazione dei 5 set Tesla (R66) con la flotta — 15/12/2026

**Cosa:** i 5 set Tesla che passano con chiusura giornaliera (BK_TSLA C, BK_TSLA D, TSV07, TSV09, SR_H4) contro le gambe della flotta di cui esistono le operazioni vere del tester.
**Metodo:** profitti realizzati (netto con commissioni e swap) al giorno di chiusura, sommati per mese e per settimana; Tesla con la selezione S/I per stagione di R66. Script `backtest_runner/simulatore/corr_tesla_flotta.py`, dati `CORR_TESLA_FLOTTA_DATI_2026-12-15.csv`. Nessun criterio scritto prima (misura descrittiva, come le altre correlazioni).

## Gambe incluse e finestre
| Gamba | Fonte | Finestra | Mesi / settimane |
|---|---|---|---|
| DowCla MEDIO | R29 `MEDIOF60` (1 minuto) | 2021-01 .. 2026-11 | 71 / 309 |
| ScalpTommy MEDIO v2 | R63 `MEDIOFW1` + `MEDIOFW2` | 2021-01 .. 2026-11 | 71 / 309 |
| NasLory MEDIO | R33 `MEDIOFW` (1 minuto) | 2024-10 .. 2026-08 | 32 / 140 |

## Risultato (rho; mensile / settimanale)
| Tesla | DowCla | ScalpTommy | NasLory |
|---|---|---|---|
| BK_TSLA C | 0,07 / 0,03 | -0,16 / -0,02 | -0,03 / 0,14 |
| BK_TSLA D | -0,05 / 0,02 | -0,05 / -0,01 | -0,15 / 0,04 |
| TSV07 | 0,04 / 0,08 | -0,07 / 0,01 | 0,04 / 0,07 |
| TSV09 | 0,08 / 0,10 | -0,06 / 0,00 | 0,01 / 0,07 |
| SR_H4 | 0,04 / 0,09 | -0,06 / 0,05 | -0,04 / 0,10 |

Massimo in valore assoluto: 0,16 mensile, 0,14 settimanale. Intervalli al 95% mensili: DowCla circa ±0,23, ScalpTommy ±0,23, NasLory ±0,35 (NasLory ha solo 32 mesi).

## Lettura
- **Scorrelati dalle gambe indici e Dow della flotta**: nessun valore oltre 0,16, nessuna coppia con un intervallo che arrivi a 0,5 (massimo del bordo alto 0,38). Il Tesla, pur essendo un'azione in rialzo con il Nasdaq, non si sovrappone ai profitti di NasLory, DowCla e ScalpTommy.
- Il risultato era prevedibile solo in parte: Tesla e Nasdaq sono correlati nei prezzi, ma le regole (breakout e volatilità intraday a chiusura giornaliera) prendono giorni diversi.

## Limiti
- **Mancano le gambe oro e la coppia GBPUSD**: Zoe, Artu, ClauBigben, GoldichiClau (simulatori su dati FTMO oro M1, non più nel container), GoldenEmily (R25), YenZoe (R27), StefyGold (R37). Vanno rifatte con quegli zip: la correlazione con l'oro non è misurata.
- Profitti a chiusura, senza flottante; giorno peggiore insieme non misurato (DowCla e ScalpTommy sono sullo stesso mercato, le due insieme non cambiano il quadro qui).
- Tesla a 1 minuto, set di terzi probabilmente in campione, un solo titolo.
- Le correlazioni tra i 5 Tesla restano quelle di R66: BK C/D 0,69, TSV07/09 0,90, SR_H4 0,02-0,19.
