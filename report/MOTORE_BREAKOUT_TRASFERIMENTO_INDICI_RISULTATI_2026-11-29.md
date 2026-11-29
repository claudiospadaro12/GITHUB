# Trasferimento del motore di breakout (famiglia 2) su indici senza ritocchi: risultati (29/11/2026)
Criteri: `MOTORE_BREAKOUT_TRASFERIMENTO_INDICI_CRITERI_2026-11-29.md`. Script `backtest_runner/simulatore/motore_breakout_idx.py`, `_run.py`; griglia `MOTORE_BREAKOUT_TRASFERIMENTO_INDICI_GRIGLIA_2026-11-29.csv`. Le 45 celle dell'oro, invariate; costo proporzionale 0,02% (stress 0,05%, zero); controllo casuale 100 ripetizioni sulla cella di riferimento (P3, filtro, SL 1,0, TP 3R, senza BE).

| Mercato | Periodo | Op (rif.) | PF rif. | costo 0 / 0,05% | Rango casuale | 45 celle: PF mediano | celle >= 1,15 | anni+ |
|---|---|---|---|---|---|---|---|---|
| Nasdaq | 2010-26 | 202 | **0,73** | 0,80 / 0,65 | 7 | 0,90 | 0/45 | 44% |
| S&P 500 | 2010-26 | 215 | **1,02** | 1,13 / 0,88 | 79 | 0,95 | 0/45 | 50% |
| Dow (FTMO) | 2019-26 | 121 | **1,00** | 1,10 / 0,86 | 64 | 0,97 | 3/45 | 38% |
| DAX | 2019-01..2020-06 + 2023-12..2024 | 37 | 1,97 | 2,14 / 1,73 | 90 | 1,61 | 40/45 | 67% |
| Euro Stoxx 50 | 2020-06..2023-11 | 54 | **0,70** | 0,76 / 0,62 | 29 | 0,92 | 8/45 | 0% |

## Esito
**Il vantaggio NON si trasferisce.** Nasdaq, S&P, Dow ed Euro Stoxx: PF 0,70-1,02 con costi, al massimo 1,13 a costo zero; i controlli casuali non sono battuti (rango 7-79). Blocchi indipendenti che passano: 0 su 3. Previsioni: P2 (>= 2 blocchi, 12%) NO; P3 (mediana delle 45 celle > 1,0 in >= 3 mercati su 5, 55%) **sbagliata** (solo il DAX); P4 (il costo 0,02% non cambia il verdetto) giusta; P1 (riferimento >= 1,20 su Nasdaq/S&P/Dow) NO, DAX 'non giudicabile' come previsto.
**DAX:** unico segno positivo (40 celle su 45 >= 1,15; long 3,55 su 28 operazioni, short 0,77 su 9) ma 37-70 operazioni in 2,5 anni e rango casuale 90 < 95: **non giudicabile**. Servirebbe un DAX M1 vero 2005-2023 (non sul server).
## Lettura
Il filtro di compressione + pivot funziona sull'oro FTMO (45/45 contro il casuale, 41/45 in hold-out) e non su 4 indici: l'effetto e' specifico dell'oro (o del feed oro). Resta un candidato oro, correlato per natura con GoldenZoe/GoldJack (stesso mercato): non e' un terzo EA scorrelato.
## Dati: correzione importante
`D30EUR_M1_2019..2024` (HistData) NON e' tutto DAX: **15/06/2020-02/12/2023 sono quotazioni Euro Stoxx 50** (livello 2.950-4.470; salti di prezzo del 133% il 15/06/2020 e del 131% il 03/12/2023). Test sul 'DAX 2019-2024' (Evening Coil, gap fade DAX) vanno limitati ai due tratti DAX veri o letti come Euro Stoxx.
