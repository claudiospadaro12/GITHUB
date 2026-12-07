# UBS R34 - pacchetto TMGM di malek (38 set): TUTTI i set misurati sul nostro feed (criteri e previsioni scritti PRIMA dei numeri, 07/12/2026)

Richiesta di Claudio (07/12): "voglio testare tutti i set, non voglio lasciare nulla"; "se troviamo dei candidati facciamo i nostri set come al solito". Pacchetto `2026-12-05-TMGM.zip` (38 set, rischio 0,5%, scelti da malek su TMGM 2026): in `UBS_R34_SET.zip` (stessi 38 file, di Wim/malek, NON nel repo). Lettura: `UBS_TMGM_PACK_20261205_LETTURA_2026-12-07.md`.

## Protocollo (uguale a R20/R26/R30: soglie non abbassate)
EA `Ultimate_Breakout_EA_WSC_V9.5.ex5`, set cosi come consegnati, `Risk=0`, `StartLots=0,1`, deposito 100.000, solo `ForceSymbol` cambiato per i cloni (NAS100 -> `NASUSD_T`, US30 -> `U30USD_T`, US500 -> `SPXUSD_T`). Tre righe, un tester alla volta (principale BCM chiuso):
- **R34A (52 passate, 10-18 h):** 13 set oro MAI misurati da noi, 4 finestre: T tick reali 2025-01..2026-11; 1 minuto A 2004-2011, B 2012-2019, C 2020-2026.10.
- **R34B (24 passate, 4-8 h):** non-oro mai misurati: Daytrade Pro EURUSD e USDJPY D1 (4 finestre), `nas100ea_g` e `US100_4` (1 minuto 2024-26 + tick 2025-26), 3 petrolio XTIUSD e 3 Bitcoin (tick 2025-26 + 1 minuto 2020-26). **Se BCM non ha XTIUSD/BTCUSD le passate falliscono in secondi ('cannot select symbol'): e un esito (non misurabile qui), non un errore.**
- **R34C (30 passate, 6-10 h):** i 17 set GIA misurati altrove (G50455, G50561, G80388, G80482, longterm_O, Till H1E04/H2A10/H3V113, Gold_Scalp_C, EURUSD_a, hangsan_1, BTC_H1_H, Dow g, Scalp_B, VolUS500_a) col preset del pacchetto TMGM, cosi nessun set resta fuori: tick 2025-26 + 1 minuto 2020-26 (indici 1 minuto 2024-26 + tick). Servono a verificare che il file del pacchetto = quello gia misurato.

## Limiti dichiarati PRIMA (leggere i numeri con questi)
1. **Fuori campione vero:** i set di Wim sono ottimizzati su 2012-2023 (D1 oro 2004-23): solo il blocco A (2004-2011) e il blocco T (2025-26) sono fuori campione per Wim. **Ma T e CONTAMINATO dalla scelta di malek (ha scelto i set sul TMGM 2026 con PF >= 1,5): T non e un test indipendente per i 38 set del pacchetto.** Per i G* della community (IS 2023-24) sono puliti A, B, C.
2. **Fusi orari:** i set hanno finestre in ora del broker (`Time_Source=2`: oro G* lun 01:05 - ven 22:00, goldnew/goldreaper ven 22:50, petrolio 01:10-22:00, BTC ven 18:00) pensate per TMGM (server con ora legale USA/Europa) e BCM e GMT+1 fisso: l'orario puo scivolare di 1-2 ore; non corretto (come R3/R19/R20 sui G*, che passavano comunque).
3. **1 minuto gonfia i set veloci H1/H4 (1,8-2,7x, calibrazione 26/11); i D1 no (0,92).** Per gli H1 il blocco T a tick e il giudice, A/B/C sono solo storia.
4. Nessuna chiusura del venerdi, stop virtuali, hard SL 0 in quasi tutti: la versione per la prop si costruisce dopo (R35).
5. Oro = una sola famiglia di mercato: i candidati oro non si sommano alla cieca (correlazione con GoldenZoe/GoldenArtu/Golden*).

## Cancelli (stessi di R20/R26)
- **Set UTILIZZABILE:** PF >= 1,15 in OGNI blocco A, B, C (>= 30 operazioni per blocco) E T tick PF >= 1,15 (>= 15 operazioni se D1, >= 30 se intraday); anni positivi >= 70% in A+B+C; DD equity <= 10% del deposito a 0,1 lotti.
- Indici/petrolio/Bitcoin (storico corto): T tick PF >= 1,15 con >= 50 operazioni e 1 minuto PF >= 1,20 con >= 50 operazioni (come R30); PF 1,15 in C se esiste.
- **Famiglia/pacchetto:** nessun cancello di famiglia: giudizio per set; massimo 2 set per famiglia nel catalogo (come R20).
- Correlazione NON e un cancello (Claudio 03/12); si misura dopo per la flotta e il giorno peggiore insieme.

## Previsioni (probabilita)
- P1: >= 5 dei 13 set oro di R34A utilizzabili - 40%.
- P2: PF mediano del blocco A (2004-2011, mai in IS di Wim) sotto il PF mediano del blocco C (2020-26) - 75%.
- P3: i set H1 di R34A con T tick < 1,15: almeno 3 su 7 - 45%.
- P4: BCM non ha XTIUSD - 55%; BCM non ha BTCUSD - 90%.
- P5: se XTIUSD esiste, almeno 1 dei 3 petrolio utilizzabile - 20%.
- P6: Daytrade Pro EURUSD/USDJPY D1 del pacchetto = comportamento di R9-R11 (PF tick >= 1,15) - 60%.
- P7: nas100ea_g e US100_4 con T tick < 1,15 - 65% (indici 2025-26: R30 aveva 1 su 8).
- P8: R34C: preset del pacchetto = misure gia fatte (operazioni entro +-10%, PF entro +-0,15 dove il blocco coincide) per >= 14 dei 17 set - 70%.

## Se escono candidati (richiesta di Claudio, 07/12): R35 'i nostri set come al solito'
Per ogni set UTILIZZABILE (max 2 per famiglia): controllo + 6 varianti congiunte +-20% (famiglia promossa se >= 4/6, cancelli relativi come R19/R31), poi set PROP/MEDIO/ALTO (DD obiettivo 3/6/10% su 80.000, lotto che scala col prezzo da misurare), magic/commento propri, hard SL > 0 se serve, chiusura del venerdi 20:30 BCM (21:30 nella cartella `FTMO/`), controllo festivi, correlazione con la flotta, challenge 80k; nome definitivo scelto da Claudio PRIMA dell'uso.
