# hangsan_JPYc (USDJPY D1): controllo con ingressi casuali, approssimato (06/12/2026, "riga 1")

Script `backtest_runner/simulatore/hangsan_null.py`, null `ea_triage_routine/IN_ANALISI/R22_20261205/S04_null_hangsan.csv`. Dati: USDJPY H1 BCM 2013-26 (non c'e' l'M1 USDJPY sul server). Uscite del set replicate a mano: SL 1,2 yen, TP 1,8 yen (Exit_stop 1200, Exit_limit 1800 punti da 0,001), costo 0,02 yen, nessun trailing (il trailing, letto cosi, sovrastima: vedi sotto).

## Passo 1, fedelta' (le 262 entrate reali del tester simulate con le mie uscite su H1)
Entrata all'apertura dell'ora della vera entrata. **PF 2,03** senza trailing contro **PF 1,99 del tester** (con trailing 2,78: interpretazione del trailing sbagliata, scartata). Lato opposto sulle stesse ore: PF 0,55. La fedelta' sul PF e' buona ma solo come ordine di grandezza (operazioni di minuti su barre da un'ora, ordine SL/TP dentro la barra pessimistico).

## Passo 2, null (2.000 estrazioni da 262 ingressi)
Orari dalla distribuzione reale (ora del giorno), giorni feriali casuali 2013-26, lato casuale con la stessa quota long (63%), stesse uscite.
| | PF |
|---|---|
| ingressi casuali, mediana | 1,02 |
| p5 / p95 / p99 | 0,82 / 1,27 / 1,37 |
| massimo su 2.000 | 1,64 |
| entrate reali simulate | 2,03 |
| tester reale | 1,99 |
Lato 50/50 (senza il drift long): mediana 0,97, p95 1,21, massimo 1,53. **Rango del reale 100% (nessuna estrazione casuale lo raggiunge): cancello del 95 percentile superato con ampio margine.** Anche con il trailing (piu generoso): casuali mediana 1,06, p95 1,35, max 1,79.

## STEP 4 della routine con il controllo casuale
`verdetto.py ... --plateau --null --tipo pattern`: **SALVATO, tutti i criteri OK** (rango casuale 100% contro >= 95%, plateau 6/6, PF IS 1,99 / OOS 1,85, 12/14 anni, costi x2 1,80, DD PROP 6,0%). NON archiviato in `SALVATI/`.

## Limiti dichiarati
- Approssimato: H1 e non M1, uscite del set replicate a mano, entrata all'apertura dell'ora (la vera e' al livello di breakout, piu' tardi nell'ora). Il margine (reale 2,0 contro massimo casuale 1,64) e' ampio ma non e' una prova a prova di fedelta' minuto per minuto.
- Il null dice che le entrate del set valgono piu' di ingressi casuali con le stesse uscite; NON dice che il vantaggio sia fuori campione (periodo di costruzione del set ignoto) ne' che regga nel 2025-26 (tick: 32-41 operazioni).
- Il verdetto di R22d scritto prima (3 varianti su 6 utilizzabili, famiglia non promossa) resta; questo chiude solo il cancello mancante della routine.

## Prossimo (decide Claudio)
R22e = 6 varianti nuove con gli stessi cancelli di R22d (e V5H rifatta): e' l'unica strada per cambiare il verdetto di famiglia con una prova indipendente. Alternativa: tick 2022-24 per gli stessi 7 set.
