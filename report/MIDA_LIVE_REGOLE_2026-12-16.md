# Midas (Mida) - regole dalla live del 10/12/2026 (trascrizione medium su CPU, 1h49)

Fonte: `LIVE_MIDAS_20261216_1610.zip` (trascrizione + srt + 19 fogli panoramica). Nessun fotogramma letto oltre `pan_005`.
Stato: DETTA = detto a voce; MOSTRATA = visto sul grafico (da confermare coi fotogrammi); MANCANTE = non detto.

## Cosa cambia rispetto alla guida di Antoaneta
1. **Il trigger d'ingresso e il flip del Parabolic SAR a favore** (non l'inversione del Supertrend): l'inversione del Supertrend "apre il ragionamento", poi si entra sul primo SAR a favore (DETTA 00:29-00:34, 00:48). Le "3 candele HA" sono del setup M15/H1 senza cicli; in M1 servono solo a "calibrare la forza" (DETTA 00:32, 00:46).
2. **Il filtro decisivo e il CICLO** (indicatore proprietario, sottofinestra: istogramma verde sopra zero / rosso sotto): ingresso solo con M1 + M5 + M15 allineati nella direzione. M5 contrario = ritracciamento, si aspetta; se M1 e M15 sono a favore e solo M5 contrario "va bene lo stesso ma valuta tu" (DETTA 00:34). "Il ciclo non da il trend, da la fase" (DETTA 00:41). Il ciclo = direzione/colore della linea, non il valore (DETTA 00:25); "se vuoi essere conservativo aspetta che diventi anche rosso" (00:33).
3. **Trend di contesto = massimi/minimi crescenti o decrescenti in M15 e H1**, non il ciclo (DETTA 00:22, 00:41). Si opera SOLO nella direzione ("in direzione non sbagli mai", 00:42).
4. **Supertrend 10 / 3,5** (3,0 troppo nervoso, 4,0 forse come trailing; DETTA 01:41-01:43). **SAR 0,02 / 0,2** default. **Medie 9/21/50 (importanti), 200 "in piu, non determinante" ma se e vicina come ostacolo (o dal lato sbagliato) non si entra** (DETTA 00:17, 01:06-01:08).
5. **Timeframe**: nasce in M1; provata lo stesso giorno in M3 "forse piu solida" (DETTA 00:18).
6. **Orari**: 09:00-12:30 ore italiane (08:30-11:30 Londra, asta alle 11:30 IT) e 14:00-17:30 (apertura Comex 14:00) (DETTA 00:21). Alfio la fa anche alle 06:30 e alle 02:00; a loro basta il pomeriggio.
7. **Uscita**: stop sul SAR; primo target 1:1 oppure "2 punti" (20 EUR a 0,10) -> parziale (50%) + stop in pari; poi trail sull'ULTIMO pallino SAR (si sposta all'apertura della candela successiva); chiusura a 3R (consiglio di Alfio) o quando il SAR si inverte (DETTA 00:35-00:38, 01:03-01:05).
8. **Stop massimo implicito**: esempi accettati 2-3 USD (30 punti), 2,5 USD; scartati 5 USD ("stop infinito"), 9 USD (DETTA 00:49-00:54, 01:07). Nessuna soglia numerica fissa dichiarata (MANCANTE).
9. **Size**: 0,10 su 2.000 EUR, 0,05 su 1.000 EUR; in demo massimo 0,10. Obiettivo del corso: 80% di operazioni vincenti su 50 in demo prima del reale (DETTA 00:19, 00:15, 01:24).
10. Strumenti: oro; indici possibili (stop in punti diversi, meno volatili, senza commissione); valute NO (DETTA 01:38). Meglio sempre lo stesso strumento.
11. **"Super meccanica, automatizzabilissima"** (Paolo 01:44), ma "prima a mano, poi la fa fare a lui" (Emiliano).
12. In arrivo: documento con settaggi/condizioni obbligatorie/filtri di solidita + PowerPoint; un secondo indicatore ("trend in costruzione / dominante / in esaurimento") da testare martedi 15/12 a Milano. NON ancora in mano nostra.

## Ancora MANCANTI (non si possono testare fedelmente)
- Formula/parametri dell'indicatore di CICLO (dall'area riservata) e cosa significa "ciclo partito" (cambio di pendenza? cambio colore? passaggio dello zero?). Dalla panoramica sembra un oscillatore a istogramma verde/rosso.
- Soglie di "medie ordinate/aperte", di "ostacolo" della 200, di "stop troppo alto" (solo esempi in USD).
- Se il parziale e a 1R o a "2 punti" fissi; se la chiusura a 3R e totale o sul residuo; margine oltre il pallino SAR.
- Il documento/PPT promessi.

## Minuti da guardare coi fotogrammi (solo se Claudio vuole; costo: 1 riga + lettura di ~10 fogli)
- 00:23:00-00:28:30 (prima lettura dei cicli M1/M5/M15 su un ingresso scartato)
- 00:35:00-00:38:40 (ingresso, stop su SAR, trail sul pallino) e 00:48:00-00:50:00 (target 1:4)
- 00:53:00-00:56:30 (stop 2,5 USD) e 01:09:00-01:14:30 (esempio long, RR 1:3..1:7)
- 01:20:00-01:23:30 (disegno dei cicli M15/M5/M1 e punti di pullback)

## Impatto sul piano di test (criteri gia scritti il 16/12 in `MIDA_REGOLE_E_CRITERI_2026-12-16.md`, soglie invariate)
Il test pre-registrato definiva l'ingresso come "inversione Supertrend + 3 candele HA". La live dice: **flip SAR a favore, con ST a favore, medie 9/21/50 ordinate, trend M15/H1 HH-HL, cicli M1/M5/M15 allineati (M5 negoziabile)**. Nuova versione V4 da aggiungere (criteri scritti prima di vederne i risultati): ingresso = primo flip SAR a favore dopo il flip ST; ciclo = proxy dichiarato (segno della pendenza di EMA9 su M1/M5/M15), parziale 50% a 1R + BE, trail SAR, uscita a 3R o flip SAR; stop massimo 3 USD scalato col prezzo. Prima di testare servono i dati oro M1 (export FTMO `EXPORT_M1_FTMO_*` dal PC) e il tuo via: il ciclo vero resta mancante.
