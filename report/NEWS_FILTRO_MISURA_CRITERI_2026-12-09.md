# Misura del filtro news sulle operazioni degli EA: criteri e previsioni scritti PRIMA, 09/12/2026

**Domanda (Claudio):** aggiungere un filtro news migliora o peggiora PF, netto, drawdown e giorno peggiore? Si misura sulle operazioni VERE del tester BCM (report R25/R27/R29/R33, tutte versioni venerdi-safe MEDIO) con il calendario storico MT5 `report/BB_V4_FILTRI_dati/abtg_news_hist_G8.csv.gz` (64.802 notizie 2013-2026, ora server BCM = GMT+1 fisso come i report; titoli in italiano).

## Gambe
Oro: GoldenCla, Max, Tommy, Lory, Niky, Emily (R25 `_F`, A 2013-15 e B 2020-26, 1 minuto); YenZoe (R27 W1 2013-19 e W2 2020-26); DowCla (R29 MEDIO_F60, 2020-26); NasLory (R33 MEDIO_FW, 2024-26). Valute: oro e indici USA -> USD; YenZoe -> USD e JPY. Solo notizie High (V4 aggiunge Moderate).

## Filtri (7), ognuno in due modi
- **V1** finestra 30' prima / 15' dopo, tutte le High della valuta.
- **V2** come V1 ma le 'maggiori' 60' / 30' (maggiori = Libri Paga Non Agricoli, IPC (tutte le varianti), Decisione del Tasso di Interesse della Fed, Conferenza Stampa del FOMC, Decisione di Tasso di Interesse BoJ, Discorso/Testimonianza del Presidente della Fed).
- **V3** 'come UBS': solo NFP (Libri Paga Non Agricoli) 50' prima / 30' dopo e IPC 60' prima / 120' dopo.
- **V4** V1 con anche le Moderate.
- Modo **E** (entrate): si tolgono le operazioni APERTE dentro la finestra. Modo **O** (sovrapposizione, limite superiore dell'effetto di chiudere le posizioni): si tolgono le operazioni il cui intervallo apertura-chiusura tocca la finestra. V4 solo modo E. Totale 7 filtri.

## Misure
Per gambe e per gruppo (oro = 6 set insieme; Yen, Dow, Nas): operazioni tolte (%), PF, netto (variazione %), DD massimo del netto cumulato alle chiusure, giorno peggiore, PF in prima e seconda meta del periodo.

## Controllo del caso (cancello)
Togliere operazioni cambia il PF anche a caso. Per ogni cella si tolgono a caso lo STESSO numero di operazioni 2.000 volte (seme 20261209): si riporta il percentile del PF filtrato.

## Verdetto della cella (soglie fissate ora)
- **MIGLIORATIVO REALE:** PF filtrato - PF base >= +0,10 E netto non peggiore di -15% E percentile del PF >= 95 E stesso segno in entrambe le meta.
- **PEGGIORATIVO REALE:** PF filtrato - PF base <= -0,10 (o netto < -15%) E percentile <= 5 E stesso segno in entrambe le meta.
- Altrimenti NEUTRO (rumore). Contatore prove: 7 filtri x (6 gambe oro + 3 gruppi di mercato + gruppo oro) = ~70 celle: con tante celle ci si aspetta qualche 'reale' per caso (~5%): lo dichiaro nel referto.

## Limiti dichiarati prima
Il tester riempie al prezzo ideale: slippage e gap delle news NON ci sono, quindi il beneficio principale del filtro non e misurabile in PF. Si legge solo cosa cambia nelle operazioni che toglie. Per YenZoe/Dow/Nas i report hanno i soli orari al secondo ma il calendario e il tester condividono l'orologio BCM; per l'oro il 2013-15 e il 2020-26 sono due finestre separate.

## Previsioni (prima dei numeri)
P1 la maggior parte delle celle e NEUTRA (>= 80%): 70%. P2 nessun filtro e MIGLIORATIVO REALE sul gruppo oro: 65%. P3 almeno una cella PEGGIORATIVA REALE (le news sono dove i breakout guadagnano): 40%. P4 il modo O toglie piu operazioni e cambia il netto piu del modo E in tutte le gambe: 85%. P5 V3 (NFP+IPC come UBS) toglie meno del 4% delle operazioni delle gambe oro: 80%. P6 il giorno peggiore migliora in meno della meta delle celle: 60%.
