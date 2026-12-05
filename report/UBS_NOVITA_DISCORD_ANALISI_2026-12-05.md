# Discord ForexEASolutions 30/11 -> 05/12/2026: lettura di Claude in Chrome e nostra analisi

Fonte: `report/FES_DISCORD_20261205/` (report di Claude in Chrome, ~2.650 messaggi, allegati NON aperti, dichiarazioni degli utenti non verificate).

## Cosa cambia per noi
- **UBS 9.95 (02/12)** corregge il bug del Max Daily Drawdown della sezione prop; **9.98 (03/12)** sposta i parametri "group closing" in una sezione separata (erano definiti due volte). Noi usiamo il motore 9.5 e il file 9.93 FES. **I nostri set (V9.0, V2/V3 dei 6 Golden, GoldJack, Dow, Daytrade) NON contengono parametri group/prop/CloseAt/MaxDailyDD** (verificato con grep su GoldenMax V3 e GoldJack MEDIO): le correzioni non li toccano. Il bug riguarda chi attiva le funzioni prop interne di UBS; noi usiamo Guardian e chiusura del venerdi' nostri. Aggiornare a 9.98 solo con la stessa procedura di R8 (affiancata, stessi set, risultati identici al centesimo).
- **Nessun annuncio** su 9.9 e 9.91 (probabile rinumerazione), Indicement, Bitcoin Reaper, setfile editor, Autoloader.
- **Set nuovi:** `UPDATED SETS UBS_V9.8.zip` (Wim, 30/11, 5,73 MB, "more client sets"): da scaricare e confrontare con l'inventario (741 distinti). Pacchetto malek `2026-12-05-TMGM_HalfPercent.zip` (38 set scelti su 293, 22 oro, backtest TMGM/Dukascopy 2020-25, DD 5,35% dichiarato). Portafoglio Sander 64 set (oro 25, BTC 10, US30 9, NAS100 7, S&P 5, TSLA 4, GER40 1, forex 3; novembre +7,8% su 6 broker, dichiarato): indica quali set indici circolano.
- **Prop/ban:** nessun ban o rifiuto trovato nel periodo; nulla su randomizzazione/magic/copy trading. Wim (05/12) sconsiglia il lotto fisso su alcune strategie (`adjustlotsizetovariableValues` = false).
- **Pending:** per Wim il messaggio "max pending order" non e' un limite del broker ma l'EA che sostituisce i pending piu' vecchi.
- **Broker:** TMGM lodato, Vantage slippage, ICM peggiore sull'oro (BCM non citato). Scalp C molto sensibile a slippage e broker; Wim: Scalp C standalone "not this year". App UBS per portafogli non correlati annunciata (02/12), non rilasciata.
- **Testimonianze** (non prove): risultati misti, da -20% in un giorno/mese a +70% in 3 mesi.

## Aperto
- Domanda di malek senza risposta: MaxTrades (BR_Aggr_5 con 5 trade invece di 2).
- Allegati non letti: UBS_V9.8.zip, pacchetto malek, manuale RR 1.95, PDF, video.
