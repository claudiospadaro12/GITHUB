# Petrolio: controllo con ingressi casuali (criteri e previsioni scritti PRIMA, 26/12/2026)

**Domanda:** il PF dei 6 set del petrolio (P19, P20, P21, P24, P35, XT207) viene dagli ingressi (breakout dei livelli) o basta un ingresso casuale con le stesse uscite per ottenere lo stesso risultato?

## Dati e modello delle uscite (approssimato, dichiarato)
Prezzi: `OIL_M1_<anno>.csv` Dukascopy (bid) 2012-2026, orologio BCM = UTC+1, spread fisso 0,049 USD per barile come in `USOILD_T`, 10 barili (0,1 lotti). Verificato dalle perdite reali: **`Exit_stop` e `Exit_limit` sono percentuali dell'ATR giornaliero** (periodo `ATR_Period` del set: P19 190, P20 139, P21 160, P24 30, P35 30, XT207 30; la perdita massima reale e 0,99 volte l'ATR190 in P19 contro `Exit_stop` 100, 1,73 in P35 contro 180). Modello: stop = Exit_stop% x ATR, target = Exit_limit% x ATR, trailing dello stop (parte quando il profitto supera `TrailSL_Start`% ATR, segue il prezzo a `TrailSL_size`% ATR di distanza); ATR = media semplice di (massimo-minimo) dei D1 server precedenti; nella stessa barra lo stop vince sul target (pessimista); posizione chiusa a fine dati o dopo 30 giorni. **NON modellati:** `TrailTP` (significato non verificato), conferme, filtri notizie (NFP/IR/CPI chiudono i pendenti), stop virtuali con ritardo, MaxTrades (ogni operazione e indipendente).

## Cancello di fedelta (FD) - PRIMA di leggere il controllo casuale
Il modello viene rigiocato sugli ingressi REALI (orario, verso, prezzo dai report di R111, tutti i blocchi). Un set e giudicabile solo se: PF del modello entro +-0,30 dal PF del tester (aggregato) e correlazione per-operazione dei profitti >= 0,50. I set che non passano FD si riportano senza verdetto.

## Controlli casuali (300 estrazioni ciascuno, una per ogni operazione reale)
- **N1 (giorno e verso casuali):** stesso anno e stesso minuto del giorno dell'ingresso reale, giorno di borsa a caso fra quelli con dati, verso 50/50, ingresso a mercato all'apertura del minuto.
- **N2 (solo verso casuale):** stesso giorno e stesso minuto dell'ingresso reale, verso 50/50 (misura quanto vale la direzione scelta dal set).
Ingresso: sul modello dei buy a ask (apertura + spread) e dei sell a bid; uscita sui prezzi bid con lo spread su sell. Confronto: PF del modello sugli ingressi reali contro la distribuzione dei PF casuali (stesso numero di operazioni, stessa uscita).

## Cancelli
- **C3:** PF reale (modello) >= 95 percentile di N1 **e** >= 95 percentile di N2 (sistemi a pattern: cancello duro al 95, come da regola fissa).
- Un set e "oltre il caso" solo se FD e C3 passano. Non e promozione ne categoria B.

## Previsioni (probabilita che si verifichino)
| # | Previsione | Prob. |
|---|---|---|
| P1 | FD passa per almeno 4 set su 6 | 50% |
| P2 | P24 supera il 95 percentile di N1 | 50% |
| P3 | P35 supera il 95 percentile di N1 | 45% |
| P4 | almeno 4 set su 6 superano C3 (N1 e N2) | 30% |
| P5 | la media dei PF casuali N1 e < 1,00 per tutti i giudicabili | 65% |
| P6 | il rango in N2 e piu basso che in N1 per almeno 4 set su 6 | 65% |
| P7 | P20 ha il rango piu basso fra i set giudicabili | 40% |
