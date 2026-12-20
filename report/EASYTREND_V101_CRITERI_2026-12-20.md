# Easy Trend v1.01: criteri e previsioni (scritti prima dei numeri, 20/12/2026)

**Cosa e.** Prima misura nel tester di `ABTG_EasyTrend` (EA nostro, EURUSD H1, mai misurato). Il sorgente e di origine corso: resta FUORI dal repo (zip `ABTG_EasyTrend_v101.zip` sul PC di Claudio). Piano di test e cancelli sono quelli dell'agente A3 della Sala (`sala-del-consiglio/easytrend/agents/A3.md`), soglie come `ea_triage_routine/config/soglie.json`, non abbassate.

## Cosa cambia dalla v1.00 (due soli cambiamenti, strategia identica)
1. `InpSymLimitCmp` (default TRUE): mercato-o-LIMIT decisi sul bid per long e short (nella v1.00 il long confrontava l'ask con la chiusura bid: cadeva sul LIMIT con un movimento piu piccolo di circa uno spread). FALSE = comportamento esatto della v1.00.
2. Chiusura del venerdi `InpFridayClose` (default FALSE = v1.00): blocco ingressi alle 19:30 server BCM, chiusura posizioni e cancellazione pendenti del proprio magic alle 20:30, riprova ogni 5 secondi finche riesce (FTMO: +1 ora). Non provata sul feed FTMO.

Non compilato da me: l'esito della compilazione lo dice la riga (log).

## Passate (EURUSD H1, BCM, deposito 80.000 EUR, rischio 1% default, 20 corse)
- 6 preset x 1 minuto: IS 2005-01-03..2014-12-31, OOS 2015-01-01..2022-12-31, HO 2023-01-01..2026-11-13 (HO solo riportato, mai usato per scegliere).
  - S0 = default v1.01. S1 = come v1.00 (`InpSymLimitCmp=false`). S2 = `InpPivotSource=0`. S3 = `InpDivMaxBars=60`. S4 = fascia 7-17. S5 = S0 + chiusura del venerdi (20:30 / 19:30 BCM).
- S0 a TICK reali 2025-01-01..2026-11-13 e S0 a 1 minuto stessa finestra.
- Le varianti S2-S4 sono diagnosi, non rimedi (una che passa va riconfermata su un altro mercato). Altri mercati (GBPUSD, USDJPY, EURGBP, EURCAD) SOLO se l'EURUSD mostra qualcosa. Contatore prove: 6 configurazioni + eventuali altri mercati.

## Cancelli (S0 salvo dove detto)
- G0: qualita storico >= 90% (altrimenti NON GIUDICABILE) e n >= 100 su IS+OOS.
- G1: PF netto >= 1,20 in IS e in OOS. G2: anni positivi >= 60%.
- G3: costi x2 PF >= 1,0 (ricalcolato da me dai report). 
- G4: tick PF >= 1,15 con >= 15 operazioni e rapporto tick/1 minuto >= 0,75.
- G5: controllo ingressi casuali, cancello DURO al 95 percentile (famiglia a pattern): lo faccio io in Python SOLO se G0-G4 passano (non si misura dal tester).
- G6: win rate con intervallo Wilson 95%: il claim 70% del corso e falsificato se il limite alto < 70% (con RR 1:1 il pareggio e ~50-53%).
- G7 (uso, non test): DD equity <= 8% e peggior giorno <= 4% al rischio 1%.
- Letture a corredo: long contro short separati, quota LIMIT/mercato e LIMIT scaduti, operazioni a cavallo del weekend, funnel (segnali validati in 21 anni), il +198% del corso.
- S1 contro S0: effetto della correzione LIMIT/mercato. S5 contro S0: costo della chiusura del venerdi.

## Previsioni (probabilita, prima dei numeri)
Le 12 di A3 restano valide (`A3.md`, sezione PREVISIONI). Aggiunte per la v1.01:
- P13. S1 (v1.00) e S0 differiscono di >= 5% nel numero di operazioni: 60%. Il PF differisce di >= 0,05: 25%.
- P14. S5 (venerdi) ha operazioni -3% / -15% rispetto a S0: 70%. PF entro +-0,10 da S0: 75%. 0 operazioni a cavallo del weekend salvo festivi: 90%.
- P15. Qualita storico EURUSD IS 2005-2014 >= 90%: 60%.
- P16. Il tester a 1 minuto del default produce in IS+OOS meno di 150 operazioni complessive: 45%.

Esito atteso in una riga: nessun mercato passa i cancelli (6%); la lettura utile e il quadro di long/short, LIMIT e weekend.
