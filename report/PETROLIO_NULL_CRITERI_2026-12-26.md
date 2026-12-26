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

## ADDENDUM del 26/12/2026 (dopo il primo controllo, PRIMA del secondo): ricavare TrailTP e le unita del trailing
**Motivo:** nel primo giro FD e passato solo per P35 (correlazione 0,12-0,52): il modello tiene le posizioni troppo a lungo (mediana modello P21 1.093 minuti contro 51 reali, P19 232 contro 84; mae reale al 95 percentile 0,94 ATR contro uno stop di 1,9). Nessun manuale UBS e nel repo: il significato esatto di `TrailTP` e delle unita del trailing si ricava dai dati.
**Protocollo scritto ora, prima di eseguire:**
1. Griglia di modelli sulle uscite (stessi ingressi reali): unita di `TrailSL_Start/size` U1 = % ATR, U2 = valore x 0,01 USD, U3 = valore x 0,001 USD, U4 = % della distanza dello stop; `TrailTP` T0 = non modellato, T1 = trailing TP "in perdita" (appena l'escursione contraria dal prezzo d'ingresso supera `Start`, si mette un target a `size` dal punto piu sfavorevole e lo si segue; ipotesi dal caso Emily del 16/12 [tp 3662.42]) con le stesse unita del trailing SL, T2 = idem con valore x 0,01 USD. 12 combinazioni.
2. **Calibrazione solo sui blocchi a, b, c** (2012-2020): criterio = correlazione per operazione media sui 6 set fra profitto del modello e profitto reale; scelta della combinazione con il valore piu alto (a parita, la mediana di durata piu vicina alla reale).
3. **Validazione sui blocchi d e k** (2021-2026), mai usati nella calibrazione: il cancello FD (PF entro +-0,30 dal tester e correlazione >= 0,50) si giudica SOLO li. I controlli casuali N1 e N2 si rifanno con lo STESSO modello, stesse regole e cancello C3 (rango >= 95 in N1 e N2), pero solo sui blocchi d e k per tutti i set.
4. Se nessuna combinazione porta almeno 3 set su 6 a FD in validazione, il controllo e dichiarato non eseguibile con i dati attuali (serve il manuale UBS). Soglie invariate.
**Previsioni nuove:** P8 la combinazione scelta ha T1 o T2 (TrailTP modellato) 60%; P9 con il modello scelto FD passa per almeno 4 set su 6 in validazione 40%; P10 il numero di set oltre il 95 percentile in N1 e N2 (con FD) e >= 1 40%; P11 P35 resta sotto il 95 percentile 55%.

## ADDENDUM 2 del 26/12/2026 (dopo aver letto il manuale UBS V9.8, PRIMA di ricalcolare): il significato di TrailTP e delle unita
Dal manuale (`ultimate-breakout-manual_3.pdf`, sezioni 8, 16-22):
- **Tutte le distanze sono in PIP e sono moltiplicate per un fattore di "Variable values":** se `ATRDefault` > 0 il fattore e ATR(`ATR_Period`, `ATR_Timeframe`) corrente / `ATRDefault`; se `ATRDefault` = 0 e `DefaultValue` > 0 il fattore e prezzo corrente / `DefaultValue` ("prezzo di default"); 0 e 0 = nessuna scala. Quindi la mia ipotesi "percentuale dell'ATR" era SBAGLIATA (coincideva per caso con la scala).
- **TrailSL:** `size` = distanza dietro il prezzo, `Start` = profitto richiesto per iniziare, `step` = miglioramento minimo (non modellato).
- **TrailTP:** "non fa correre i vincenti: sposta il take profit VERSO il prezzo quando il trade va contro": quando il prezzo e `Start` oltre l'ingresso in perdita il target comincia a scendere fino a `size` sopra il prezzo corrente e continua a seguirlo; esce per un piccolo rimbalzo. E il modello T1/T2 del primo addendum, con unita in pip scalati.
- **Pip del petrolio:** per un simbolo a 3 cifre assumo 1 pip = 0,01 USD (assunzione, da verificare con la perdita massima reale contro la distanza dello stop).
**Modello M3 (nessun parametro adattato ai risultati):** stop = Exit_stop x 0,01 x f, target = Exit_limit x 0,01 x f, TrailSL start/size = valore x 0,01 x f, TrailTP start/size = valore x 0,01 x f, con f calcolato all'ingresso come sopra e tenuto fisso. Set: P19 f = prezzo/60 (ATRDefault 0, DefaultValue 60); P20 f = ATR139/2,9; P21 f = ATR160/5; P24 e P35 f = prezzo/60; XT207 f = ATR30/4. ATR = media semplice di (massimo-minimo) dei D1 precedenti.
**Controllo di coerenza S1 (prima di leggere il resto):** per i set con perdite da stop, perdita massima reale / distanza di stop del modello fra 0,85 e 1,15 (P19, P35); altrimenti l'ipotesi del pip e sbagliata.
**Cancelli:** FD invariato (PF entro +-0,30 e correlazione >= 0,50) su TUTTI i blocchi (nessuna calibrazione); controlli N1 e N2 con 300 estrazioni e C3 (rango >= 95 in entrambi) solo per i set con FD; se FD passa per meno di 3 set su 6, il controllo e non eseguibile (come prima).
**Previsioni nuove:** P12 FD passa per almeno 4 set su 6 65%; P13 almeno un set passa C3 45%; P14 P35 passa C3 35%; P15 correlazione media sui 6 set >= 0,60 55%.
