# Challenge FTMO 510359516 dallo stato attuale (24/12/2026)

**Dichiarazione:** richiesta di Claudio ("rifai la simulazione dallo stato attuale"). Stessi dati e metodo di `SIM_10GIORNI_RISULTATI_2026-12-23.md`, nessuna previsione scritta prima, esplorativo. Script `backtest_runner/simulatore/sim_10giorni_challenge_24dic.py`, dati `SIM_STATO_ATTUALE_DATI_2026-12-24.csv`.

## Stato di partenza
Saldo 72.827,77 (equity 73.016 con GoldichiClau +188 aperto), floor 72.000 (a 828 dal saldo), Guardian: stop totale a 72.400 (a 428 dal saldo), giornaliero 3.760. Fine giornata, senza flottante; 7 gambe misurate (mancano Zoe, Artu, ClauBigben, GoldichiClau, NasLory), slippage x0,4 / x0,8 / x1,0 della misura reale, 20.000 percorsi a blocchi di 3 giorni.

## Risultati (slippage x0,8)
| Scenario | Giorni | Guardian totale scatta | Sotto 72.000 | Fine > 74.000 | Fine > 76.000 | Mediana |
|---|---|---|---|---|---|---|
| A lotti attuali (K115) | 5 | 45,8% | 16,6% | 26,9% | 6,0% | 72.684 |
| A lotti attuali | 10 | 55,6% | 20,9% | 32,6% | 14,5% | 72.352 |
| B set RIT (x0,575) | 5 | 29,4% | 4,8% | 13,8% | 0,7% | 72.949 |
| B set RIT | 10 | 39,7% | 6,6% | 25,6% | 3,1% | 73.005 |
| C senza Emily e Stefy (K115, esplorativo) | 5 | 46,0% | 14,1% | 24,2% | 4,6% | 72.622 |
| C senza Emily e Stefy | 10 | 57,2% | 18,1% | 28,8% | 11,7% | 72.352 |
| A stress deriva reale (-233/giorno) | 10 | 87,0% | 32,5% | 7,8% | 3,1% | 72.182 |
| B stress deriva (meta) | 10 | 77,7% | 12,8% | 6,1% | 0,6% | 72.317 |

Con x0,4 i valori di A a 10 giorni sono 51,0% Guardian / 19,0% sotto 72.000; con x1,0 58,0% / 23,1%.

## Lettura
- Il rischio e alto perche mancano solo 428 EUR al Guardian totale: bastano pochi giorni sfavorevoli. Anche nello scenario "normale" (i set tornano al comportamento del tester) il Guardian scatta in circa meta dei percorsi a 10 giorni con i lotti attuali, in circa 40% con i set RIT.
- Il Guardian totale a 72.400 chiude tutto e ferma la challenge (nel modello non si riparte): la sfida non e "fallita" ma bloccata sotto 72.400, lontana dall'obiettivo 88.000.
- I set RIT dimezzano circa il rischio sotto 72.000 (4,8% contro 16,6% a 5 giorni) ma rendono quasi impossibile il recupero (> 76.000: 0,7% a 5 giorni). Togliere solo Emily e Stefy non cambia molto (il rischio sta nell'insieme).
- Rispetto alla simulazione del 23/12 (partenza 74.992) le probabilita di Guardian sono salite da 8,3% a 55,6% (A, 10 giorni normale).

## Limiti
Fine giornata (il flottante intragiornaliero puo scattare prima), 7 gambe su 11, finestra 2025-26 con oro in rialzo, blocchi da 3 giorni, deriva stress assunta. Posizione GoldichiClau aperta e ordini pendenti non modellati singolarmente. Nessun consiglio su taglie: la decisione resta di Claudio.
