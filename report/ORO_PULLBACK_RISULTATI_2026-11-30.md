# Pullback nel trend dell'oro: risultati (30/11/2026)

Criteri scritti prima: `ORO_PULLBACK_CRITERI_2026-11-30.md`. Script `backtest_runner/simulatore/oro_pullback.py`, griglia `ORO_PULLBACK_GRIGLIA_2026-11-30.csv`. Oro M1 FTMO 2004-26, barre H4, 64 celle (4 segnali x 2 regimi x 2 stop x 2 TP x 2 lati).

**Verdetto: 0 celle su 64 e 0 cluster passano.**

| Lato | Segnale | PF IS mediano | PF OOS mediano | PF 2023-26 mediano | Operazioni IS (mediana) |
|---|---|---|---|---|---|
| long | tocco EMA21 | 1,25 | 0,83 | 1,46 | 207 |
| long | tocco EMA50 | 1,10 | 1,06 | 2,11 | 130 |
| long | profondita 2 ATR | 0,99 | 1,03 | 1,28 | 311 |
| long | profondita 3 ATR | 0,93 | 1,08 | 1,39 | 207 |
| short | tocco EMA21 | 0,85 | 1,06 | 1,24 | 98 |
| short | tocco EMA50 | 1,11 | 0,90 | 1,65 | 68 |
| short | profondita 2 ATR | 0,90 | 0,96 | 1,11 | 173 |
| short | profondita 3 ATR | 0,85 | 0,89 | 1,08 | 127 |

PF mediano per lato (IS / OOS / 2023-26): long 1,04 / 1,03 / 1,41; short 0,93 / 0,93 / 1,31.

**Letture:** il pullback nell'oro sale di PF solo nel 2023-26 (rialzo forte: 1,3-2,1), ma nel 2004-14 e nel 2015-22 sta intorno a 1,0: nessun vantaggio stabile oltre il trend. Il 2023-26 non e un criterio (e il periodo in cui anche un acquisto casuale guadagna).

**Previsioni:** P1 (long IS 1,1-1,5, OOS 1,0-1,3; short < 1,0) parzialmente giusta: long IS 0,93-1,25, OOS 0,83-1,08, short quasi tutti sotto 1. P2 (20% che un cluster long passi) e P3 (nessun cluster short) giuste: nessun cluster. Non serve misurare la correlazione con GoldenZoe.

**Conclusione:** pullback CHIUSO (64 prove, 0 candidati). **Bilancio famiglie nuove sull'oro del 30/11: short 84 + gap 72 + compressione 32 + pullback 64 = 252 prove, 0 candidati.** Sull'oro i vantaggi che regolano i controlli restano GoldenZoe (trend H4), GoldenArtu (compressione D1 + pivot, intraday) e il set GoldJack di Wim (D1).
