# Castagna Capital (Giuseppe Castagna, YouTube): analisi e confronto con il nostro sistema (28/12/2026)

Fonti: sottotitoli di 8 video (cartella `YT_CASTAGNA_dati/`, trascrizioni ripulite; i `.vtt` c'erano, il mio script cercava solo `.srt`). Letti per intero: 5zJIWf5EzPI (trading con 10.000 EUR veri) e EG4yKGT7DEc (versione 1.0 paper); sfogliati: LwHYIyPx_2Y, sNe7hv5ln-4; NON letti: yt4jPGafmeY, 44zHZkALel0, 3-_3qPDdifA, 7A9O15nq5Yw (contenuto "guadagnare con l'AI"). Due fotogrammi visti (dashboard, schema).

## Cosa costruisce
- "Contratto" = un file .md con obiettivo, vincoli (prima solo paper), strumenti, orari; Claude Code costruisce tutto (circa 30 minuti) senza codice scritto a mano.
- Dopo la costruzione: stress test "avvocato del diavolo" (rompere il sistema in almeno 6 modi, trovati 2-3 buchi veri), 46 test, replay della settimana precedente a 1 minuto.
- Ruoli 2.0: analista (AI: legge notizie all'apertura, spiega i gap, cita le fonti), tecnico (codice: prezzi al minuto, 3 strategie e radar), gestore (AI: si/no con motivo in una frase), risk manager (codice: limiti, spread, max 20% per titolo, chiusura di tutto a fine giornata). Regola: AI per il giudizio, codice per le regole.
- "Gabbia": limite di perdita giornaliero (300 EUR) e settimanale (600 EUR) visibile in dashboard.
- Memoria: Claude si sveglia senza ricordi e scrive una nota al se stesso di domani.
- Telegram: proposte d'ordine e approvazione; ordini non approvati entro 10 minuti scadono; tasto "riproponi".
- Dati: Yahoo gratuito ha dato problemi, passato ad Alpaca (IEX); broker Scalable Capital via MCP/CLI.

## Risultati dichiarati
- 1.0 (paper, 8 ETF, compra e tieni): -0,12% contro +0,76% dell'indice in una settimana.
- 2.0 (10.000 EUR veri, day trading, 4 giorni): 22 operazioni, -89,36 EUR; lui stesso dice che e stata una settimana pessima e che resta scettico sul day trading.
- L'ipotesi operativa (crolli oltre il 4% all'apertura rimbalzano di circa +0,4%) viene da una ricerca fatta fare a Claude su 3 anni, non da un test con controlli. Cita come decaduti: prima/ultima mezz'ora (che da noi e chiusa il 27/11) e breakout di apertura.

## Limiti da tenere presenti
Campione minuscolo; video a scopo divulgativo (broker che "ha contribuito a rendere possibile il video", link affiliati, community/newsletter a pagamento); i prompt sono in descrizione, non nei video; i trade perduti per l'approvazione manuale ammessi da lui.

## Confronto
Gia nostro: contratto = criteri e previsioni scritti prima; avvocato del diavolo = revisori della Sala; limiti in codice = Guardian, FestiviGuard, Shield; memoria = note in CLAUDE.md; replay = backtest.
Nostro in piu: IS/OOS/hold-out, controllo con ingressi casuali, costi e slippage misurati, contatore prove.
Suo in piu / spunti: (1) briefing mattutino automatico (notizie, livelli, regime) con fonti; (2) diario e revisione serale automatica; (3) pannello "gabbia" con limiti giornaliero/settimanale; (4) replay veloce della giornata per allenarsi; (5) tasto "riproponi" e scadenza dei segnali; (6) divisione netta AI = contesto, codice = regole.
