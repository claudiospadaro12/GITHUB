# UBS R86 - RISULTATO: le 11 passate mancanti dell'allineamento per regime (21/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR86_20261221_1307` (11/11 passate eseguite, 1 minuto, deposito 80.000). Parser `backtest_pipeline/ubs_r86_parse.py`. Criteri e previsioni scritti prima: `ALLINEA_R86_CRITERI_2026-12-21.md`. Tabella aggiornata: `ALLINEA_TABELLA_UNICA_PER_REGIME_2026-12-21.md` (e sezione 11 del PDF di Emiliano).

| Cella | Regime | Op | PF | Note |
|---|---|---|---|---|
| YenZoe USDJPY 2008 | ribasso | 24 | 2,52 | netto +4.396, DD 2,1% |
| YenZoe USDJPY 2010 | ribasso | 25 | **0,78** | netto -2.293, DD 8,2% |
| **YenZoe 2008+2010** | **ribasso** | **49** | **1,16** | copre il ribasso: **regge i tre regimi** (rialzo 2,29, laterale 1,73), ma solo grazie al 2008; 2010 in perdita |
| NasLory NASUSD_F_T 2016 | laterale | 107 | 1,06 | sotto 1,10; con 2015 e 2018 (1,00 su 194) il laterale resta ~1,0 |
| ZoeNikkey 225JPY_EXT 2021 | laterale | 64 | 2,62 | storico 2%, spread 0: solo relativo |
| ZoeNikkey 225JPY_EXT 2022 | ribasso | 88 | 2,46 | storico 0%, spread 0: solo relativo |
| KiraTsla / ArtuTsla 2018 | laterale | **0** | n/g | tutti gli ordini rifiutati `[Invalid stops]` |
| JackTsla 2018 | laterale | 3 (S) + 18 (I) | n/g | 21 operazioni totali (< 30) |

- **Tesla 2018 non giudicabile per un limite del test, non del set:** a ~20 USD di prezzo (TSLA dopo gli split) stop e TP dei set stanno a 0,8 USD dal prezzo, meno del livello minimo del simbolo personalizzato (clone di NASUSD_T): il broker simulato rifiuta gli ordini a mercato (136 azioni, SL 20,40 / TP 19,58). Qualita storico 79%. Per misurare il laterale dei Tesla serve un altro anno (2019-2020 con prezzo piu alto?) o un simbolo con livello stop piu basso: nessuna riga preparata.
- NasLory 2016: set in punti non scalato al prezzo (Nasdaq ~4.500), spread fisso 1,80: il laterale resta al limite basso.
- ZoeNikkey: PF 2,5 su 152 operazioni ma su storico di qualita 0-3% e spread 0 (estremamente ottimistico); non si cambia il verdetto (n/g, informativo).

## Previsioni (8 valutabili su 9: 5 giuste)
P1 giusta (11/11 eseguite, nessun KO), P2 giusta (YenZoe 49 op), P3 giusta (1,16 >= 1,10), P4 sbagliata (Tesla 2018: 0 operazioni per Kira e Art, Jack 21), P5 non valutabile (Kira 0 operazioni), P6 giusta (NasLory 1,06 < 1,10, previsto 40%: non avvenuto), P7 sbagliata (ZoeNikkey PF 2,53, previsto >= 1,10 al 40%: avvenuto), P8 sbagliata (le celle non coperte scendono di 3, non di 8), P9 giusta.

## Limiti
1 minuto; una passata per cella; YenZoe ribasso su soli 2 anni (2008 vince, 2010 perde); Tesla 2018 non giudicabile; storici importati per NasLory e ZoeNikkey; DowCla, ScalpTommy (ribasso) e Tesla (laterale) restano non coperti. Contatore prove campagna +11.
