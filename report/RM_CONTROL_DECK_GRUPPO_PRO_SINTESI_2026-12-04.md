# RM Control Deck — gruppo WhatsApp dei Pro: sintesi tecnica (04/12/2026)

Fonte: esportazione senza media del gruppo 'Pro' (25/11-03/12/2026, 645 righe). Nomi e numeri degli altri partecipanti NON riportati (privati); la chat grezza non e nel repo. Media (immagini, video, documenti) omessi dall'esportazione.

## Versioni
- Manuale che abbiamo = versione 1.84 (18/11). Nel gruppo: 2.29 (29/11: Target Ciclo, pulsantiere nitide, grafici nuovi puliti), **2.33 (01/12: Ichimoku Kinko Hyo con nuvola, Parabolic SAR, tipi grafico Heikin Ashi/Linea/Barre anche negli scenari, batch rinumerati da 1)**. Aggiornamento non automatico: Strumenti > Market > Acquistati > Aggiorna in OGNI terminale; poi aggiornare il Navigatore e cambiare timeframe su ogni grafico.
- In lista: risoluzioni Windows, simboli cripto, riconoscimento simboli di qualsiasi broker, scorciatoie a 2 tasti. Sondaggio 30/11: vince il Position Manager (nuovo 'Trading Deck': versione gratuita con un solo ordine + versione a pagamento); prima arriveranno le dashboard. L'autore chiede quali strategie/indicatori vorremmo.

## Licenza (importante)
- 5 attivazioni; legata al COMPUTER, non al terminale: piu terminali sullo stesso PC consumano UNA attivazione, a patto di essere collegati con lo stesso account MQL5 (Strumenti > Opzioni > Community), stesso utente Windows, non avviati come amministratore se gli altri no.
- NON copiare il file del Deck da un terminale all'altro (errore 538 'licenza non valida'): passare dal Market > Acquistati.
- I terminali dello stesso PC CONDIVIDONO catalogo, scenari, tema e colori (confermato dal file `Common\Files\RMDK_Catalog.dat`): un terminale con versione vecchia e uno nuovo scrivono sullo stesso stato e possono interferire -> aggiornarli tutti insieme.
- Il Deck e un indicatore, non un expert: non interferisce sugli ordini (parole dell'autore). Si possono caricare a mano altri indicatori sullo stesso grafico senza problemi.

## Suggerimenti d'uso dall'autore
- Qualsiasi indicatore puo stare in piu pulsanti con parametri diversi (RSI 14 e RSI 4). Parametri personalizzati solo per uno scenario: dalle impostazioni dello scenario, Ctrl + clic sull'indicatore acceso, poi Applica.
- Open Week: indicatore Livelli, accendere solo 'Apertura' sulla riga Settimana.
- Night: le linee di breakout (distanza e visibilita) si impostano nelle impostazioni; il box di Emiliano chiude un'ora prima di quello di default (per far tornare massimi/minimi della notte).
- Heikin Ashi: nuovo pulsante con tipo 'Tipo grafico', Heikin Ashi acceso e Candele spento; tasto scorciatoia H passa da candele a HA. Con 'PATT' evidenzia la terza candela HA senza stoppino. NON cliccare i pulsanti linea/barre/candele di MT5.
- Rallentamenti all'apertura di un nuovo simbolo = MT5 che carica lo storico (RAM): attendere 1-2 minuti, chiudere browser/Zoom.
- Pannelli troppo grandi su Windows: indicatore di test RM_ScalaTest.ex5 (regolazione scala), correzione in arrivo.

## Regole del gruppo
Si parla solo di Control Deck, indicatori, impostazioni, piattaforma. Niente segnali operativi, niente pubblicita di altri servizi, niente promesse di risultati, niente anticipazioni di sviluppo, MAI passare il file del Deck.

## Per Claudio
Preview gratuita del Trading Deck: l'autore chiede numeri di conto demo e reale, broker e tipo, in privato, per creare un file protetto. Decide Claudio se e cosa dare (solo numeri di conto, mai password); per le prop va verificato prima se un gestore ordini e ammesso (Upcomers cl. 5.2.5).
