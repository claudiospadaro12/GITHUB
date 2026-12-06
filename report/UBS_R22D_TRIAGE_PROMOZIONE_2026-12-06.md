# hangsan_JPYc: STEP 4 della triage con il plateau di R22d, e come si arriva a una promozione pulita (06/12/2026)

## Esito STEP 4 (`ea_triage_routine/src/verdetto.py`, soglie `config/soglie.json` invariate)
Prima (05/12) STEP 4 dava SCARTATO solo perche il plateau mancava. Con le 6 varianti di R22d (PF netto 2013-26 a 1 minuto, stessa base dei 262 trade del controllo: `ea_triage_routine/IN_ANALISI/R22_20261205/S04_plateau_R22d.csv`): **SALVATO, tutti i criteri OK**: PF IS 1,99 / OOS 1,85, 262 operazioni, anni positivi 12/14, PF con costi x2 1,80, **plateau 6/6 (PF 1,79-2,22, mediana 1,88)**, DD totale al profilo PROP 6,0%, peggior giorno 1,3%. NON archiviato in `SALVATI/` (vedi sotto).

## Perche non e' una promozione
- Sono DUE giudizi diversi. R22d (scritto prima) chiedeva >= 4 varianti su 6 utilizzabili come SET DIVERSI, con tick >= 0,75 del controllo: 3/6. STEP 4 giudica la strategia con plateau "PF netto > 1" (soglia piu' larga). Nessuno dei due e' stato abbassato; il secondo non cancella il primo.
- Per un sistema a PATTERN (breakout su pivot) la routine prevede il controllo con ingressi casuali come cancello duro (rango >= 95): NON calcolato (il motore del set e' un .ex5 chiuso: serve una replica approssimata dell'uscita).
- Limiti dichiarati: periodo di costruzione del set (community 9637059) non noto, quindi 2013-26 puo' essere in campione; 2025-26 a tick = 32-41 operazioni; costi non provati su tick prima del 2025; D1 con weekend (non Friday-safe).

## Strade oneste verso la promozione (decide Claudio)
1. **Controllo con ingressi casuali (approssimato)**: stesso SL/TP/trailing del set su ingressi casuali con la stessa frequenza, USDJPY 2005-26. Chiude il cancello mancante della routine. Costo: uno script, nessun PC.
2. **R22e = replica del plateau con 6 varianti NUOVE** (altro seed), stessi 4 cancelli di R22d, soglie invariate, V5H di R22d rifatta: 34 passate, 3-5 ore sul PC. Se >= 4/6 passano, la famiglia e' promossa con una prova indipendente dalla prima.
3. **Tick piu' lungo (2022-24)** per gli stessi 7 set: piu' operazioni al tick (oggi 32-41), riduce il peso del cancello relativo. Gate scritto prima; 7 passate a tick, 3-6 ore.
4. Per FTMO Standard: guardia del venerdi' / hard SL (D1 tiene i weekend). In challenge/verification il weekend e' ammesso (FAQ FTMO 05/12).
Nessun consiglio su taglie. Soglie non abbassate.
