# Riga 4 da saldo 77.456: lotti x1 / x1,25 / x1,5 / x2 (09/12/2026)

Script `backtest_runner/simulatore/challenge_riga4_moltiplicatori.py` (derivato da `challenge_mix_x15_medio.py`), dati `CHALLENGE_RIGA4_MOLTIPLICATORI_DATI_2026-12-09.csv`.
Flotta riga 4 = Zoe 0,5 / Artu 0,9 / ClauBigben 0,5 / GoldichiClau 0,15 + Emily, YenZoe, DowCla MEDIO; i rischi delle 4 gambe nostre e le tre serie UBS sono moltiplicati per k. Saldo di partenza 77.456, obiettivo 88.000 (+10.544), 92 partenze 2020-01..2025-06, serie venerdi-safe, Guardian 4,7% (chiude tutto) + stop totale 9,5%.
**Nota onesta:** criteri e previsioni NON sono stati scritti prima di questa corsa (richiesta urgente); lettura descrittiva, non una prova.

| k | passate /92 | fallite tot 10% | mediana giorni (p25-p75, p90) | giorno peggiore* | scatti Guardian |
|---|---|---|---|---|---|
| x1,0 | 92 | 0 | 178 (120-234, 399) | 4,04% | 0 |
| x1,25 | 86 | 6 | 144 (89-180, 286) | 5,03% | 6 |
| x1,5 | 77 | 15 | 126 (73-162, 217) | 6,05% | 21 |
| x2,0 | 70 | 22 | 85 (52-130, 144) | 8,00% | 45 |

Se il Guardian NON ferma oltre -6% (gap): x1,5 75 passate / 2 fallite per il 5% giornaliero; x2 61 passate / 19 fallite giornaliere + 12 totali. Slittamento fino a 4,9%: nessuna differenza.
*Giorno peggiore = perdita intragiornaliera dalle serie prima dell'intervento del Guardian.

Lettura: salire di k accorcia la mediana ma le fallite arrivano tutte per lo stop TOTALE 10% (il Guardian giornaliero le evita, non evita il logoramento), e il Guardian scatta ripetutamente (21 volte a x1,5, 45 a x2). Una finestra con oro in rialzo, 1 minuto, gap del lunedi non coperto, Zoe/Artu non leggono il Guardian. Nessun consiglio su taglie.
