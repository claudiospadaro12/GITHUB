# Monte Carlo a tick, 7 gambe UBS, finestra 2025-01..2026-11 (21/12/2026)

Criteri e previsioni scritti prima: `MONTECARLO_TICK_CRITERI_2026-12-21.md`. Script `backtest_runner/simulatore/montecarlo_tick.py`, dati `MONTECARLO_TICK_DATI_2026-12-21.csv`. Fase 1 80k, Guardian 4,7% / 9,5%, 5.000 percorsi, blocchi di 4 settimane (~98 settimane = ~5 blocchi indipendenti), K=1.

## Passate / fallite / mediana giorni (x = multiplo dello slippage reale misurato)
| x | TICK passate / fallite / gg | 1 MINUTO passate / fallite / gg |
|---|---|---|
| 0 | 99,9% / 0,1% / 70 | 100% / 0% / 64 |
| 0,55 | 99,5% / 0,5% / 85 | 100% / 0% / 83 |
| 0,75 | 98,9% / 1,0% / 93 | 99,9% / 0,1% / 93 |
| 1,0 | **96,6% / 3,1% / 108** | 99,6% / 0,4% / 107 |
| 2,0 | 57,0% / 38,7% / 161 | 61,6% / 31,0% / 183 |

Netto per gamba a x1 (tick): Emily +3.913, Stefy PROP +2.447, YenZoe +4.265, DowCla +5.928, ScalpTommy +15.301, JackTsla +7.692 (1 minuto), ArtuTsla +1.218 (1 minuto); a x2 Emily -10.904, Stefy -8.984, Artu -1.696, le altre restano positive. Slippage d'ingresso gia' nel tester a tick: Emily 0,54 e Stefy 0,50 USD/oz (sottratto), ScalpTommy 4,58 punti (> 1,3 reale: non si applica nulla in piu' fino a x3,5), DowCla e YenZoe ~0.

## Letture
1. **Il tick cambia poco rispetto al 1 minuto** (a x1: 96,6% contro 99,6% di passate; il tick e' leggermente peggiore perche' il netto a tick di Stefy, DowCla e ScalpTommy e' piu' basso del 1 minuto: 11.716 contro 13.225, 6.525 contro 11.976, 16.491 contro 21.365 a x0).
2. **Il grosso della differenza col Monte Carlo del 21/12 (x1: 39% passate) e' la FINESTRA, non il tick:** qui 2025-26 con oro in forte rialzo (netto a x0 70.946 in 22 mesi), li' 2021-26 con anni di oro fermo/in calo (2021-23) in cui Emily e Stefy perdevano. Con lo stesso slippage reale x1 le due gambe oro restano positive solo perche' l'oro sale.
3. **Il risultato dipende dal regime piu' che dallo slippage:** l'intervallo onesto di passate a x0,55-1,0 e' 97-99% con oro in rialzo e 90-39% su 2021-26. Nessuna delle due finestre e' il caso peggiore (oro in calo 2013-15, dove i Golden guadagnano poco).
4. **ScalpTommy aggiunto** e' la gamba piu' robusta (netto +14.111 anche a x2).
5. Nessun flottante; blocchi poco indipendenti (~5); 22 mesi; Zoe/Artu/ClauBigben/Goldichi/NasLory mancano; Jack/Artu a 1 minuto.

## Previsioni (verificate)
P1 (>= 95% a x0) GIUSTA 99,9%; P2 (tick > 1 minuto di 5 punti a x1, 55%) SBAGLIATA (tick -3 punti); P3 (passate < 60% a x1, 55%) SBAGLIATA 96,6%; P4 (ScalpTommy netto > 0 a x2, 80%) GIUSTA; P5 (>= 85% a x0,55, 60%) GIUSTA 99,5%; P6 (mediana x0 <= 150 gg, 65%) GIUSTA 70. **4/6.**

Nessun consiglio su taglie.
