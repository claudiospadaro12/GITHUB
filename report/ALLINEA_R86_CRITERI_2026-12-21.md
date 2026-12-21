# R86: le 11 passate mancanti dell'allineamento per regime, criteri e previsioni (21/12/2026)

Scritto PRIMA di lanciare. Fonte dei buchi: `ALLINEA_TEST_RISULTATI_2026-12-21.md` ("Test mancanti"). Cancelli di `ALLINEA_TEST_CRITERI_2026-12-21.md`, **non cambiati**. Nessuna promozione: e' una tabella di confronto.

## Passate (11, 1 minuto, deposito 80.000, set MEDIO con venerdi cosi come consegnati; override solo Risk=0 e ForceSymbol)
- YenZoe MEDIO_F (`HangsanJPY_MEDIO_F.set`, R27) su USDJPY D1: 2008 (ribasso -18,7%) e 2010 (ribasso -12,7%).
- KiraTsla, ArtuTsla (H1), JackTsla (H4) MEDIO, versioni S e I (R67), su `TSLAS83_T` (spread PROPORZIONALE 0,0825%, perche il prezzo 2018 e ~20 USD diviso per gli split e 13 punti fissi sarebbero ~0,6%): 2018 (laterale +7,0%). 6 passate; in analisi si usa la versione giusta per stagione (data USA ora legale).
- NasLory MEDIO (R33) su `NASUSD_F_T` 2016 (laterale +5,8%): set in punti non scalato al prezzo (Nasdaq 2016 ~4.500 contro 17-26k del 2024-26), spread fisso 1,80.
- ZoeNikkey MEDIO (R49) su `225JPY_EXT` (ForceSymbol cambiato) 2021 (laterale +4,8%) e 2022 (ribasso -10,75%, a 0,75 dalla soglia): qualita storico 3%, spread 0: SOLO relativo, l'orologio EXT non e verificato per questi anni.

## Cancelli (per cella EA x regime, dopo le passate)
- Coperta: >= 1 anno completo del regime e >= 30 operazioni nel regime. Meno di 30 = non giudicabile (non si aggiungono anni).
- Regge il regime ostile: PF aggregato ribasso+laterale >= 1,10 con >= 30 operazioni.
- Per i Tesla il PF 2018 non e confrontabile alla lettera con R68 (spread proporzionale invece di 13 fissi) e il DD in dollari e minuscolo (prezzo ~20): si giudica solo il PF.
- ZoeNikkey: informativo (qualita 3%, spread 0).

## Previsioni (probabilita che l'evento avvenga)
- P1: tutte le 11 passate valide (nessun KO per simbolo/storico mancante): 75%.
- P2: YenZoe 2008+2010 ha >= 30 operazioni (campione): 55%.
- P3: YenZoe 2008+2010 ha PF >= 1,10: 60%.
- P4: almeno 2 dei 3 Tesla hanno PF 2018 >= 1,10 (versione giusta per stagione): 55%.
- P5: KiraTsla (il piu debole) ha PF 2018 < 1,10: 50%.
- P6: NasLory 2016 ha PF >= 1,10: 40%.
- P7: ZoeNikkey 2021+2022 ha PF >= 1,10 (informativo): 40%.
- P8: dopo R86 il numero di celle "non coperte" scende di almeno 8: 70%.
- P9: nessuna cella nuova cambia il verdetto di un EA da DIPENDE DAL RIALZO a REGGE I TRE REGIMI senza una cella ancora non coperta: 75%.

## Limiti
1 minuto non tick; set di terzi in campione; una passata per cella; NasLory/ZoeNikkey su storici importati (relativi); Tesla 2018 con spread proporzionale e prezzo molto basso; DowCla e ScalpTommy ribasso restano non coperti (nessun dato).
