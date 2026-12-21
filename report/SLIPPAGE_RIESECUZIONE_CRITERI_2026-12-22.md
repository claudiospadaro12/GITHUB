# Riesecuzione dei report dei nostri EA con tre scenari di slippage (criteri scritti PRIMA, 22/12/2026)

Richiesta di Claudio. **Cosa si puo fare e cosa no:** il tester MT5 sul PC di Claudio non e pilotabile dal cloud e NON ha un parametro per iniettare slippage in prezzo (solo `ExecutionMode` = ritardo, gia misurato in R81/R82/R83: non cambia lo slippage del tester). Quindi gli scenari sono applicati ai report GIA' eseguiti nel container (stesso periodo, timeframe, spread/commissioni, deposito) operazione per operazione, con slippage misurato sui fill reali FTMO (`FTMO_SLIPPAGE_DATI_2026-12-21.csv`). Una vera ri-esecuzione nel tester resta possibile solo per il ritardo (riga R-style su richiesta).

## Scenari (per classe di simbolo, in unita di prezzo; ingresso su ordine stop e uscita su stop loss)
- **A Ottimistico:** nessuno slippage aggiuntivo = risultato del tester (confronto di riferimento).
- **B Realistico:** media dei fill misurati (include in media il ritardo reale ~1,4 s sugli ingressi dell'oro). Per i report a tick si sottrae lo slippage gia presente nel tester, operazione per operazione.
- **C Stress:** 90 percentile dei fill misurati (alta volatilita, news).
- Classi misurate: oro (8 ingressi, 10 SL), US30 (3, 6), US100 (4, 3). Per Tesla e USDJPY i fill reali sono 1-2: si usano valori ASSUNTI (gia usati nei Monte Carlo) dichiarati come tali. Simboli senza fill reali (EURUSD, GBPUSD, DAX, S&P, argento, petrolio, Bitcoin, Nikkei): NON modellati (n/d).

## Metriche
PF, netto, DD% massimo sulla curva dei soli trade chiusi (stesso metodo per tutti gli scenari, quindi diverso dal DD equity del tester), win rate, numero trade, recovery factor = netto / DD assoluto. Delta % del PF e del netto rispetto allo scenario A.

## Verdetto per ogni (EA, set, finestra) (soglie fissate prima di vedere i risultati)
- **ROBUSTO:** PF(B) >= 1,15 e PF(C) >= 1,10 e PF(C) >= 0,80 x PF(A) e DD(C) <= 1,5 x DD(A) e netto(C) > 0.
- **SENSIBILE:** PF(B) >= 1,10 ma non soddisfa ROBUSTO.
- **DEGRADA:** PF(B) < 1,10 oppure netto(B) <= 0.
Un set e giudicato sulla finestra peggiore fra quelle disponibili (da report diversi).

## Previsioni (prima di eseguire)
- P1 (75%): i set oro H1/H4 con stop su ordine (Emily, Stefy, Max, Cla...) risultano SENSIBILI o DEGRADA nello scenario C in piu del 50% dei casi.
- P2 (70%): i D1 oro (GinoLeo, ClauOro, ArtuGolden) restano ROBUSTI (guadagno medio per operazione grande rispetto allo slippage).
- P3 (60%): i set sugli indici (DowCla, NasLory, ScalpTommy) restano ROBUSTI nel B e sono SENSIBILI nel C per meno del 40%.
- P4 (65%): nessun set con meno di 150 operazioni e PF(A) < 1,3 e ROBUSTO.
- P5 (60%): il PF mediano dei set oro scende nel B di almeno il 10% rispetto ad A.

## Limiti dichiarati
Slippage da 8-10 fill reali per l'oro (5 episodi); in periodi con oro a prezzi bassi lo slippage costante e pessimistico (vedi proxy di volatilita); nessun ritardo di esecuzione simulato oltre quello implicito nelle medie misurate; DD sulla curva dei chiusi; valuta del conto assunta EUR (cambio 0,93); set di terzi in campione. Non e una ri-esecuzione nel tester.
