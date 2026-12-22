# UBS R94 — DowMax PROP/MEDIO/ALTO nel tester: risultati (zip `ANNO_ORO_GRADINI_UBSR94_20261222_1815`)

15/15 passate valide (qualita 98-100%), deposito 80.000, lotti dei set. Parser `backtest_pipeline/ubs_r94_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R94_2026-12-23.csv`. Criteri e previsioni scritti prima: `UBS_R94_CRITERI_2026-12-23.md`.

| set | W1 2020-23 (PF / op / DD80k / peggior giorno) | W2 2024-26 | T tick 2025-26 |
|---|---|---|---|
| PROP_F (2,81) | 1,67 / 80 / 2,54% / -1,27% | 1,74 / 53 / 2,02% / -0,81% | 2,25 / 29 / 1,07% / -0,48% |
| MEDIO_F (5,62) | 1,68 / 80 / 5,10% / -2,54% | 1,74 / 53 / 4,08% / -1,61% | 2,26 / 29 / 2,20% / -0,96% |
| ALTO_F (9,36) | 1,68 / 80 / 8,51% / -4,26% | 1,74 / 53 / 6,82% / -2,66% | 2,26 / 29 / 3,70% / -1,59% |
| MEDIO_H (solo hard SL) | 1,60 / 83 / 4,93% | 1,85 / 57 / 4,24% | 2,72 / 31 / 2,30% |
| MEDIO_N (nessuno) | identico a MEDIO_H | identico | identico |

Lotto reale mediano / StartLots (MEDIO): W1 4,9 (0,87x), W2 3,7 (0,66x), T 3,5 (0,62x): **il lotto scala col prezzo** (a prezzo piu alto lotto piu piccolo), come ScalpTommy e NasLory.

## Cancelli
1. **Riproduzione R93 V1: NON passa.** Operazioni identiche (83 / 57 / 31), PF 1,60 / 1,85 / 2,72 contro 1,54 / 1,93 / 2,87 (differenze +0,06 / -0,08 / -0,15, tolleranza 0,05; W1 manca per 0,01). Cambiano lotti e deposito, il campione e piccolo.
2. **Lotto 0,6-1,1x StartLots: passa** (0,60-0,88x in tutti i set), ma al limite nel T (0,60-0,63x).
3. **Hard SL neutro: passa** (MEDIO_H = MEDIO_N al centesimo: ordini e SL veri gia sul broker, come R29/R62).
4. **Venerdi: NON passa.** Operazioni MEDIO_F/MEDIO_H 96% / 93% / 94% (W1 ok, W2 e T sotto 95%); PF 1,05x / 0,94x / 0,83x (T sotto 0,90); netto 105% / 84,98% / 72% (W2 per un soffio, T no). **Posizioni a cavallo del sabato: 0 in tutte le 15 passate, anche senza chiusura del venerdi (H e N): DowMax chiude in giornata, la chiusura del venerdi qui non protegge da nulla e costa operazioni.**
5. **DD su 80.000: passa solo in W1, cade in W2.** W1 0,85x l'obiettivo (2,54 / 5,10 / 8,51%), W2 0,67-0,68x (2,02 / 4,08 / 6,82%, sotto la banda 0,7-1,3). Ordine PROP<MEDIO<ALTO ok; linearita del netto ok (MEDIO/PROP 2,02-2,03, ALTO/MEDIO 1,67-1,68). T riportato: 1,07 / 2,20 / 3,70%.
6. **Peggior giorno chiuso: passa** (PROP -1,27%, MEDIO -2,54%, ALTO -4,26% in W1; sotto il 4,7% del Guardian).
7. **Tick: passa** (MEDIO_F e ALTO_F PF 2,26 su 29 operazioni).

## Previsioni (8 su 12)
P1 giusta; P2 sbagliata (80%: PF fuori tolleranza); P3 sbagliata (40%: lotto nella banda); P4 giusta; P5 sbagliata (60%); P6 giusta (0 weekend ovunque); P7 giusta (45%: DD fuori banda in W2); P8 giusta; P9 giusta; P10 giusta; P11 sbagliata (45%: PF W1 1,68); P12 giusta (15%: non passa tutto).

## Lettura
- Rischio di fondo: il lotto scala col prezzo, quindi i DD e i peggiori giorni cambiano di 1,25x fra il 2020-23 e il 2024-26. Indicativo (non applicato, serve una riga nuova): lotti x1,10 = 3,09 / 6,18 / 10,30 porterebbero W2 a 0,75x e W1 a 0,94x con ALTO peggior giorno W1 -4,69% (al limite del 4,7%); x1,47 (centrato su W2) farebbe ALTO -6,3% in W1: i due cancelli (DD W2 e peggior giorno) tirano in direzioni opposte.
- La chiusura del venerdi costa (T: PF -17%, netto -28%) e qui non serve: nessuna posizione attraversa il sabato. Per FTMO Standard resta richiesta dalla regola (pausa > 2 h), ma per DowMax e di fatto inattiva; la versione senza venerdi non e stata provata come set consegnato (MEDIO_H ha il venerdi spento ma non e il set).
- 19-25% delle operazioni dura meno di 2 minuti (Upcomers).
- Limiti invariati: set di terzi, V1 scelta dopo R93, edge piccolo e quasi tutto 2026, tester senza slippage ne richieste/giorno, simbolo con punto 0,01 (U30USD nativo = 10x), versione FTMO non provata sul feed FTMO. Contatore prove Dow: R92 32 + R93 24 + R94 15.
- FestiviGuard non copre ancora 996011-13.
