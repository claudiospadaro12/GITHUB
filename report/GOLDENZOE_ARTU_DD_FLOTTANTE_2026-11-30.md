# DD flottante insieme GoldenZoe (v1.14 V2, chiusura venerdi) + GoldenArtu (30/11/2026)

Script `backtest_runner/simulatore/gz_artu_dd_flottante.py`. Oro M1 FTMO, conto 80.000, rischio % sul saldo corrente. GoldenArtu = cella di riferimento (pivot, filtro compressione, SL 1 ATR, TP 3R, gap realistico, costo 0,35). I minimi flottanti dei due EA nello stesso giorno sono SOMMATI (stima prudente: nella realta possono non coincidere). DD "totale" = dal capitale iniziale (statico, come FTMO); DD "dal picco" = dal massimo di equity. Giorni >= 4% / >= 5%: perdita giornaliera (equity minima contro equity di chiusura del giorno prima) in % del capitale iniziale.

| Finestra | Zoe % | Artu % | Peggior giorno | Giorni >= 4% | Giorni >= 5% | DD totale max | DD dal picco max | Rendimento %/anno |
|---|---|---|---|---|---|---|---|---|
| 2014-12 -> 2026-11 | 0.5 | 0.0 | 0.56% | 0 | 0 | 0.5% | 5.8% | 1.5 |
| 2014-12 -> 2026-11 | 0.5 | 0.25 | 0.80% | 0 | 0 | 0.5% | 5.4% | 2.2 |
| 2014-12 -> 2026-11 | 0.5 | 0.5 | 1.09% | 0 | 0 | 0.5% | 6.4% | 2.9 |
| 2014-12 -> 2026-11 | 0.5 | 0.9 | 1.90% | 0 | 0 | 0.5% | 8.8% | 4.0 |
| 2014-12 -> 2026-11 | 0.9 | 0.0 | 1.08% | 0 | 0 | 1.0% | 10.9% | 2.9 |
| 2014-12 -> 2026-11 | 0.9 | 0.25 | 1.25% | 0 | 0 | 0.9% | 10.5% | 3.6 |
| 2014-12 -> 2026-11 | 0.9 | 0.5 | 1.56% | 0 | 0 | 0.9% | 10.5% | 4.4 |
| 2014-12 -> 2026-11 | 0.9 | 0.9 | 2.08% | 0 | 0 | 0.9% | 12.6% | 5.7 |
| 2014-12 -> 2026-11 | 1.3 | 0.0 | 1.74% | 0 | 0 | 1.4% | 16.3% | 4.4 |
| 2014-12 -> 2026-11 | 1.3 | 0.25 | 1.85% | 0 | 0 | 1.4% | 16.1% | 5.2 |
| 2014-12 -> 2026-11 | 1.3 | 0.5 | 2.03% | 0 | 0 | 1.4% | 15.9% | 6.1 |
| 2014-12 -> 2026-11 | 1.3 | 0.9 | 2.58% | 0 | 0 | 1.4% | 16.8% | 7.6 |
| 2024-09 -> 2026-11 | 0.5 | 0.0 | 0.46% | 0 | 0 | 0.5% | 2.0% | 3.2 |
| 2024-09 -> 2026-11 | 0.5 | 0.25 | 0.47% | 0 | 0 | 0.5% | 2.3% | 4.1 |
| 2024-09 -> 2026-11 | 0.5 | 0.5 | 0.59% | 0 | 0 | 0.5% | 2.7% | 5.0 |
| 2024-09 -> 2026-11 | 0.5 | 0.9 | 0.97% | 0 | 0 | 0.5% | 3.2% | 6.4 |
| 2024-09 -> 2026-11 | 0.9 | 0.0 | 0.88% | 0 | 0 | 1.0% | 3.8% | 5.9 |
| 2024-09 -> 2026-11 | 0.9 | 0.25 | 0.90% | 0 | 0 | 1.0% | 4.2% | 6.8 |
| 2024-09 -> 2026-11 | 0.9 | 0.5 | 0.91% | 0 | 0 | 0.9% | 4.6% | 7.7 |
| 2024-09 -> 2026-11 | 0.9 | 0.9 | 1.08% | 0 | 0 | 0.9% | 5.2% | 9.2 |
| 2024-09 -> 2026-11 | 1.3 | 0.0 | 1.36% | 0 | 0 | 1.4% | 5.9% | 8.7 |
| 2024-09 -> 2026-11 | 1.3 | 0.25 | 1.37% | 0 | 0 | 1.4% | 6.3% | 9.7 |
| 2024-09 -> 2026-11 | 1.3 | 0.5 | 1.39% | 0 | 0 | 1.4% | 6.7% | 10.6 |
| 2024-09 -> 2026-11 | 1.3 | 0.9 | 1.42% | 0 | 0 | 1.3% | 7.4% | 12.2 |

Correlazione profitti chiusi Zoe-Artu (rischio 0,9 / 0,5): mensile 0.09, settimanale 0.14.
Nota: nel 2014-26 le due curve condividono il mercato (oro) ma i giorni di perdita grossa non coincidono quasi mai (vedi 'peggior giorno' contro la riga con Artu 0).
## Lettura (30/11)
- **Nessun giorno supera il 4% (limite interno) ne il 5% (limite prop) in nessuna combinazione.** Peggior giorno con i due EA insieme: 0,6-1,9% nel 2024-26 (zoe 0,5-1,3 + artu fino a 0,9), fino a 2,6% su 12 anni nel caso piu aggressivo (Zoe 1,3 + Artu 0,9).
- Aggiungere GoldenArtu a GoldenZoe alza il DD dal picco di poco (esempio Zoe 0,9 + Artu 0,5: 10,9% -> 10,5% su 12 anni, 3,8% -> 4,6% nel 2024-26) e il rendimento annuo da 2,9% a 4,4% (12 anni): il flottante non si somma quanto temuto, i giorni brutti non coincidono. Correlazione dei profitti chiusi: mensile 0,09, settimanale 0,14.
- La colonna "DD totale" e dal capitale iniziale e resta bassa perche i profitti accumulati alzano il saldo: per la regola prop contano soprattutto l'inizio di una challenge e il "DD dal picco". Il limite totale prop 10% va confrontato con il "DD dal picco" a inizio sfida: a Zoe 1,3% il picco 16% supererebbe 10% se arrivasse subito dopo l'inizio.
- Limiti: simulatore a 1 minuto, nessun tick (GoldenArtu non ha ancora una corsa a tick valida); minimi flottanti sommati nello stesso giorno (prudente); un solo mercato, quindi il rischio comune resta il crollo/rialzo improvviso dell'oro; nessun consiglio su taglie.
