# Replay dell'oro di dicembre sui trade della challenge: criteri e previsioni (scritti PRIMA, 19/12/2026)

Dati: `ABTG_M1_XAUUSD_2026.csv` esportato dal terminale FTMO_P4 (33.857 barre M1, 16/11 01:05 - 18/12 23:49, 0 errori), unito al mio M1 2026 (01/01-18/11). Controllo orologio/prezzi sulla sovrapposizione 16-18/11: 4.092 barre in comune, identiche nel 99,8% dei casi, massima differenza 0,07 USD = stesso feed, stesso orologio.

Cosa si rigioca (solo EA con codice/simulatore nostro): GoldenZoe (replica `fastsim` GoldenZoeF: donchian 55 H4, long, stop 3 ATR, trail 3 ATR, chiusura venerdi 20:00, rientro solo su nuovo breakout) e GoldichiClau (`gold_ichimoku_tk.py`: oro H1 long, cross opposto, SL 1,5 ATR, chiusura venerdi). Emily/Stefy (motore UBS chiuso) NON si rigiocano: per loro solo percorso del prezzo (MFE/MAE, slippage di ingresso, ultimo SL).

Cosa si confronta con ReportHistory (02-18/12): stessi ingressi (data/ora entro 1 barra), ingressi mancati o in piu, prezzo di ingresso (slippage = reale - open barra), uscita (stesso evento SL/trail), differenza in USD/oz.

Previsioni (probabilita che si verifichi):
- P1 Zoe: i 2 ingressi reali (03/12 16:00 e 07/12 01:05) compaiono nel replay entro 1 barra H4: 80%.
- P2 Zoe: il replay non produce ingressi aggiuntivi che il reale non ha: 60%.
- P3 Goldichi: >= 4 dei 5 ingressi reali compaiono nel replay (stessa ora +-1 h): 55%.
- P4 Goldichi: il replay produce ingressi che il reale non ha: 50%.
- P5 le uscite replay coincidono con quelle reali (stesso SL/ora +-1 barra) in >= 70% dei casi: 55%.
- P6 il P/L rigiocato (in USD/oz, senza lotto) e entro +-20% del reale per Zoe e Goldichi insieme: 45%.
- P7 nessuna uscita 'migliore' di uno SL gia fissato nelle regole: non si cercano uscite ottimizzate (non e' un test di ottimizzazione).

Limiti: M1 OHLC, non tick; 2 + 5 trade = campione minuscolo; il replay NON prova che l'EA sia buono o cattivo, solo se ha fatto cio' che il codice prevede. Nessuna soglia di promozione e' toccata; nessun parametro viene ottimizzato su dicembre.
