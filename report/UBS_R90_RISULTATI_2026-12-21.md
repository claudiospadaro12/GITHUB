# UBS R90 - ritardo di esecuzione su ArtuGolden, ClauOro, GinoLeoPro, GinoLeoRush: risultati (21/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR90_20261221_2006`; 12/12 passate valide; criteri e previsioni: `UBS_R90_CRITERI_2026-12-21.md`; dati `UBS_NOTTE/RISULTATI_R90_2026-12-21.csv`; parser `backtest_pipeline/ubs_r81_parse.py` (stesso di R81). XAUUSD D1, tick reali 2025-01..2026-11-13, deposito 80.000, ritardo 0 / 250 / 1000 ms.

| set | ritardo | op | PF | netto | DD equity | slippage ingresso medio / mediana / max (USD/oz) |
|---|---|---|---|---|---|---|
| ArtuGolden | 0 | 73 | 2,18 | +19.292 | 5,23% | 0,59 / 0,12 / 11,2 |
| | 250 | 73 | 2,17 | +19.147 | 5,37% | 0,59 / 0,12 / 11,2 |
| | 1000 | 72 | 2,09 | +18.494 | 5,37% | 0,61 / 0,15 / 11,2 |
| ClauOro | 0 | 118 | 1,92 | +6.522 | 1,97% | 0,46 / 0,05 / 25,8 |
| | 250 | 118 | 1,92 | +6.515 | 1,97% | 0,46 / 0,05 / 25,8 |
| | 1000 | 118 | 1,91 | +6.503 | 1,97% | 0,46 / 0,05 / 25,8 |
| GinoLeoPro | 0 | 82 | 2,43 | +30.227 | 4,50% | 0,66 / 0,08 / 14,9 |
| | 250 | 82 | 2,44 | +30.278 | 3,97% | 0,66 / 0,08 / 14,9 |
| | 1000 | 82 | 2,44 | +30.328 | 3,97% | 0,66 / 0,08 / 14,9 |
| GinoLeoRush | 0 | 103 | 2,13 | +21.847 | 4,47% | 0,61 / 0,07 / 21,4 |
| | 250 | 102 | 2,18 | +22.278 | 4,48% | 0,61 / 0,07 / 21,4 |
| | 1000 | 101 | 2,14 | +21.643 | 4,50% | 0,62 / 0,07 / 21,4 |

## Cancelli
- **C1 controlli riprodotti: 4/4** (operazioni e PF come R37/R38: 73/2,18, 118/1,92 [1,91], 82/2,43, 103/2,13 [2,12]; i netti coincidono a +-0,4%).
- **C2:** calo massimo di PF a 1000 ms = ArtuGolden -4,1% (2,18 -> 2,09): **tutti e 4 'robusti' (< 5%)**; GinoLeoPro e GinoLeoRush a 1000 ms sono leggermente sopra il controllo.
- **C3:** nessun set sotto 1,15 a nessun ritardo (minimo 1,91).
- Misura descrittiva: slippage d'ingresso del tester 0,46-0,66 USD/oz di media (mediana 0,05-0,15), contro il reale 1,95 media / 0,90 mediana (8 fill FTMO): il tester resta a meno di un terzo del reale in media, anche con ritardo 1000 ms; il massimo del tester (11-26 USD/oz) e un gap isolato, non confrontabile.

## Previsioni: 5/7 giuste
P1 giusta (85%). P2 giusta (70%). P3 sbagliata (65%: lo slippage medio cresce di 0,01-0,02 USD/oz a 1000 ms in ArtuGolden e GinoLeoRush). P4 sbagliata (40%: a 250 ms PF entro 0,02 in 3 set su 4 [Rush +0,05]). P5 giusta (90%). P6 giusta (35%: operazioni -1,4% e -1,9% al massimo). P7 giusta (75%).

## Lettura e limiti
- Come per R81/R82 il ritardo del tester non e il meccanismo che produce lo slippage reale: la differenza sta negli spike e nella liquidita non simulati. Il risultato 'nessun effetto' non spiega il divario col reale; l'unico caso con effetto grosso resta il trade di DowCla del 21/01/2025 (R83).
- Il DD di GinoLeoPro scende da 4,50% a 3,97% con il ritardo: un trade che cambia, non un effetto stabile.
- Un'esecuzione per set, 23 mesi con oro in rialzo, 73-118 operazioni, GinoLeo provati con `KillPending=false` (il repo oggi ha `true`), set di terzi. Nessun set vivo toccato. Contatore prove campagna +12.
- Resta non misurato: GoldenArtu e GoldenZoe H4 (tester proprio), Tesla (nessun tick).
