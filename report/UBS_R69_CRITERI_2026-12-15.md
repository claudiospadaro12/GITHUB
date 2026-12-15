# UBS R69: 8 set ARGENTO (XAGUSD) di terzi, cosi come consegnati - criteri e previsioni (scritti PRIMA, 15/12/2026)
Set (`report/UBS_R69_SET.zip`, file di Wim/Till/hangsan, originali): S1 AGA04, S2 AGA06, S3 AGA09, S4 AGA12 (Till, motore UBS, H2), S5 AGX09 (Till, H8), S6 DS e S7 Kg (hangsan, D1), S8 SILVERR3 (hangsan, H4). Dai 19 set argento dell'inventario sono gli unici 8 di cui il file e disponibile in questa sessione: altri 11 (4h4xag, 5h4xag, 8h4xag, 10h4xag, 4h1xag, 4d1xag, XAG(2), storyG D1 G467/D464/H468/C463) quando arrivano i file. Nessun set modificato salvo `Risk=0`, `StartLots=0,1`, `ForceSymbol=XAGUSD` (come le altre righe R).
Terminale PRINCIPALE BCM, `XAGUSD` nativo (1 minuto dal 2009, tick dal 07/2024, point 0,001, contratto 5.000 oz). Deposito 100.000, lotto 0,1. 40 passate = 8 set x 5 finestre: A 1 minuto 2010-2015, B 1 minuto 2016-2019, C 1 minuto 2020-2026.11.13, T tick reali 2025-01..2026-10-30, U 1 minuto stessa finestra di T.
**Il periodo del grafico dei set H2/H8 e H1** (il tester ammette solo M1..H4, D1): il set legge il proprio TF da `ST1_Timeframe`; non verificato che coincida con un grafico H2/H8 (controllo: numero di operazioni contro il dichiarato, vedi G0).

## Cancelli (per set; soglie non modificabili dopo i risultati)
- **G0 validita:** qualita storico >= 90% in A/B/C/U e >= 95% in T (tick); operazioni nel blocco C >= 25 (D1: >= 15); nessuna passata KO. Un blocco con meno operazioni e NON giudicabile (NG), non negativo. Controllo dichiarato: operazioni totali 2010-2026 a ordine di grandezza del dichiarato Excel (AGA04 1.226, AGA06 1.159, AGA09 1.462, DS 127, Kg 156, SILVERR3 456, su ~17 anni; il periodo del loro backtest non e noto).
- **G1 PF storico:** PF >= 1,15 in OGNI blocco giudicabile fra A, B, C (almeno 2 giudicabili) e >= 100 operazioni in A+B+C.
- **G2 tick:** T con PF >= 1,15 e >= 30 operazioni (D1 >= 15), e rapporto PF(T)/PF(U) >= 0,75.
- **G3 drawdown:** DD equity <= 10% di 100.000 in ogni blocco.
- **G4 anni:** almeno il 70% degli anni solari 2010-2026 con profitto netto positivo (dal parser delle operazioni).
- Un set PASSA se supera G0-G4. Informativi (non cancelli): quota di posizioni a cavallo del weekend, durata mediana, PF senza swap e con swap ricalcolato in proporzione al prezzo (lo swap BCM di oggi su prezzi 2010-2016 molto piu bassi e sovrapesato), distanza media dello stop in USD (verifica dell'unita dei punti: point 0,001; es. AGA04 Exit_stop 64,5 = 0,0645 USD? se l'unita e sbagliata lo stop e implausibilmente piccolo), correlazione con GoldenZoe e i set oro.

## Previsioni (probabilita che si verifichino)
- **P1** Almeno 3 set su 8 passano tutti i cancelli: **40%**.
- **P2** I 4 set Till H2 producono operazioni in C (>= 100 ciascuno) con grafico H1: **75%**.
- **P3** DS e Kg sono NG (< 15 operazioni) in almeno 2 blocchi su 3 (A/B/C): **70%**.
- **P4** Il blocco A (2010-2015, argento in forte discesa dopo il 2011) e il piu debole (PF mediano A < mediano B e < mediano C): **60%**.
- **P5** Il rapporto PF(T)/PF(U) e < 0,9 nei 4 set Till H2/H4 (veloci): **65%**.
- **P6** Il PF senza swap supera il PF con swap BCM di almeno 0,10 in almeno 3 set multi-giorno nel blocco C: **55%**.
- **P7** Nessun set ha 3 blocchi su 3 positivi con PF >= 1,15 E tick >= 1,15: **50%**.
- **P8** La distanza media dello stop di AGA04/06/09/12 e < 0,25 USD (stop molto piu piccolo dello spread tipico dell'argento intraday): **55%** (segnale che l'unita dei punti non e quella dell'autore).

## Limiti dichiarati
Set di terzi con IS non noto (probabile 2020-2025: l'argento ha avuto il rialzo del 2025); argento e oro molto correlati: un set che passa non e automaticamente scorrelato dalla flotta oro (correlazione da misurare); quasi tutti i set sono multi-giorno (D1/H4/H2/H8): non Friday-safe, FTMO funded Standard chiede la chiusura del venerdi; spread/swap argento FTMO non misurati (FTMO ha solo il 2026 di storico argento nel terminale di prova). Nessun consiglio su taglie.
