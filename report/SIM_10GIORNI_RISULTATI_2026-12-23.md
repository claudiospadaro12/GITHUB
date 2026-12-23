# Challenge FTMO 510359516: EA come ora contro set RIT, 5 e 10 giorni di borsa (23/12/2026)

**Dichiarazione:** richiesta di Claudio ("simula i due scenari"). Criteri scritti nello stesso documento, DOPO aver visto che i dati lunghi (serie dell'intera flotta) non sono piu nel container: nessuna previsione scritta prima, esplorativo.

## Metodo
- Partenza 74.992,81 (21/12), floor 72.000 (10% statico), Guardian: perdita giornaliera limitata a 3.760 (4,7%), stop totale a 72.400 (9,5%).
- Giorni di borsa 2025-01..2026-11 a tick delle 7 gambe misurate (Emily, Stefy PROP, YenZoe, DowCla, ScalpTommy, JackTsla, ArtuTsla), slippage oro/indici a x0,36 / x0,78 / x1,0 della misura reale (slippage del tester gia sottratto). Bootstrap a blocchi di 3 giorni, 20.000 percorsi.
- A = EA come ora (lotti K115 = x1,15 della base); B = set RIT (meta di K115 = x0,575).
- Variante "stress deriva reale": al profitto di ogni giorno si somma una deriva negativa pari a quella osservata sulla challenge dal 03/12 (-3.031 in 13 giorni di borsa = -233/giorno per A, meta per B). E' un'assunzione, non una misura.

## Risultati (slippage x0,78, valori centrali; x0,36 e x1,0 in CSV)
| Scenario | Giorni | Guardiano totale scatta | Sotto 72.000 | Fine > 76.000 | Fine > 77.452 | Mediana |
|---|---|---|---|---|---|---|
| A normale | 5 | 3,1% | 0,8% | 35,7% | 12,6% | 75.390 |
| A normale | 10 | 8,3% | 2,8% | 49,0% | 27,3% | 75.944 |
| B RIT normale | 5 | 0,0% | 0,0% | 18,1% | 2,0% | 75.197 |
| B RIT normale | 10 | 0,3% | 0,0% | 33,5% | 7,5% | 75.472 |
| A stress deriva | 5 | 11,9% | 4,6% | 15,8% | 5,1% | 74.241 |
| A stress deriva | 10 | 37,9% | 14,1% | 17,3% | 8,0% | 73.398 |
| B RIT stress | 5 | 0,2% | 0,0% | 7,4% | 0,9% | 74.611 |
| B RIT stress | 10 | 4,8% | 0,7% | 10,2% | 1,8% | 74.328 |

## Lettura
- Con i set RIT il rischio di toccare il floor in 5-10 giorni e quasi nullo nel caso normale e ~1% anche con la deriva reale; il prezzo e il recupero piu lento (a 10 giorni 7,5% di tornare sopra 77.452 contro 27%).
- Con i lotti attuali, se il mix continua come nelle ultime due settimane, in 10 giorni il rischio di scattare il Guardian totale e circa 38% e di scendere sotto 72.000 circa 14%.
- Se il mix torna al comportamento del tester, i lotti attuali recuperano di piu ma con una coda di rischio non trascurabile (8% Guardian totale a 10 giorni).

## Limiti
- Fine giornata, senza flottante intragiornaliero; 7 gambe su 11 (mancano Zoe, Artu, ClauBigben, GoldichiClau, NasLory); finestra 2025-26 con oro in rialzo; stress derivato da 13 giorni.
- Il trade manuale NON e simulato: non ha un vantaggio misurato (la fase manuale 02-03/12 ha perso 1.976 in 18 operazioni); l'esito dipende solo da taglia e fortuna.
- Nessun consiglio su taglie.

Script: `backtest_runner/simulatore/sim_10giorni_challenge.py`; dati `report/SIM_10GIORNI_DATI_2026-12-23.csv`.
