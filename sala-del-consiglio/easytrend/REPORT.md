# Sala del Consiglio su ABTG_EasyTrend v1.00 - sintesi (20/12/2026)

Tre agenti (A1 segnale, A2 esecuzione/rischio, A3 verificatore indipendente + piano di test), solo lettura del sorgente (1.620 righe, NON nel repo). Nessun backtest, nessuna compilazione. Rapporti completi in `agents/A1.md`, `A2.md`, `A3.md`. Costo reale: circa 1,3 milioni di token di agenti.

## Accordo dei tre (confermato da almeno due agenti)
- **Nessun look-ahead ne repaint**; pivot confermato con R=5 barre di ritardo; long e short simmetrici nel segnale; lotto su JPY corretto (usa `OrderCalcProfit`, r.1387; il sospetto era sbagliato).
- **FALSA I TEST (alta):** (1) la divergenza non scade mai e il prezzo non la invalida (`InpDivMaxBars=0`, r.192-193/797): il test puo misurare l'incrocio del plot e non la divergenza; (2) il ritardo del pivot nasconde gli incroci fra secondo pivot e conferma (r.834-844): l'ingresso e piu tardi del grafico dei video (che ridipinge).
- **FALSA I TEST (media):** stop troncato a 75 barre (r.974-975); fascia 8-18 in ora server fissa senza ora legale (r.196-197/853); asimmetria LIMIT/mercato (r.1045-1055, A2/A3; confermata la lettura dal sorgente: il long confronta l'ask con la chiusura bid, lo short bid con bid; l'effetto dipende da `StopsMinDist` del broker, non misurato); confronto double senza tolleranza (A2); `ExportTrades` scrive solo i deal OUT (niente R: il triage non e alimentabile, vale il report HTML); `OnTester` ottimizza il Recovery Factor senza minimo di operazioni.
- **BLOCCA per FTMO Standard (uso, non tester):** nessuna chiusura del venerdi nel file; i LIMIT contati in barre possono restare vivi nel weekend (r.1186-1187); i magic 772401/772421/772422 non sono in FestiviGuard.
- **MINORE:** include `ABTG_PausaGuardian.mqh` non dichiarato nell'header; nessun filtro news; spread 300 points = 30 pip; Guardian che blocca lascia il segnale armato (r.1020/1109).
- **Non verificato da nessuno:** equivalenza con gli indicatori Pine originali (UGUR-VU, TISTA), compilazione, qualita dello storico BCM, funnel in ogni modalita.

## Previsioni di Claudio (brief, scritte prima)
P1 (almeno un difetto BLOCCA/FALSA I TEST, 70%): GIUSTA (5 difetti FALSA I TEST). P4 (serve correzione per il venerdi, 85%): GIUSTA (A2: BLOCCA per FTMO Standard). P2, P3: non valutabili senza tester. P5 (< 100 segnali in 20 anni, 35%): non misurato; la stima grezza di A1 (qualche decina all'anno) la rende improbabile. Previsioni 2/2 valutabili giuste.

## Piano di test (A3, scritto prima dei numeri)
EURUSD banco, poi GBPUSD, USDJPY, EURGBP, EURCAD, H1; BCM 1 minuto 2005-2026 con IS 2005-14 / OOS 2015-22 / HO 2023-26 e tick reali 2025-01..2026-11; default piu 3 varianti UNA alla volta sul solo EURUSD (PivotSource=0, DivMaxBars=60, fascia 7-17); cancelli senza abbassarli: n >= 100, PF >= 1,20 in IS e OOS, anni positivi >= 60%, costi x2 PF >= 1,0, tick PF >= 1,15 con >= 15 operazioni e rapporto tick/1 minuto >= 0,75, ingressi casuali al 95 percentile (cancello duro), win rate con intervallo di Wilson contro il 70% dichiarato, DD <= 8%; da leggere a parte long contro short, quota LIMIT/mercato, operazioni a cavallo del weekend. 12 previsioni in `agents/A3.md`.

## Prossimo passo proposto (decide Claudio)
v1.01 SOLO con: (a) correzione dell'asimmetria LIMIT/mercato (confronto sullo stesso prezzo con tolleranza), (b) input per la chiusura del venerdi, DEFAULT SPENTI cosi la v1.01 con i default misura la stessa strategia della v1.00; poi riga di test sul PC. Nessun'altra modifica alla strategia prima dei numeri.
