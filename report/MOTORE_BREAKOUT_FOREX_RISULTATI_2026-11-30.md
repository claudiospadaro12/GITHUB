# Motore di GoldenArtu sul forex: risultati (30/11/2026)

Criteri scritti prima: `MOTORE_BREAKOUT_FOREX_CRITERI_2026-11-30.md`. Script `backtest_runner/simulatore/motore_breakout_fx.py`, griglia `MOTORE_BREAKOUT_FOREX_GRIGLIA_2026-11-30.csv`.

**Calibrazione (oro, motore H1 pessimista):** cella di riferimento PF 1,89 (IS 2,08 / OOS 1,66 / 2023-26 2,39; 322 operazioni, anni positivi 83%, rango casuale 100) contro il simulatore M1: 2,04 / 1,70 / 2,39. Il motore H1 pessimista riproduce l'M1 (cancello >= 1,3 superato): **il verdetto sul forex e pieno**, non serve l'M1 forex.

**Forex, 10 coppie H1 BCM 2005-26, 45 celle invariate, costo = spread x 1,5:**

| Coppia | n | PF rif. | IS / OOS / 23-26 | costo 0 | costo x2 | mediana 45 celle | rango casuale | Passa |
|---|---|---|---|---|---|---|---|---|
| EURUSD | 324 | 1,03 | 1,24 / 0,84 / 1,22 | 1,11 | 0,97 | 0,95 | 94 | no |
| GBPUSD | 334 | 1,11 | 1,20 / 1,28 / 0,75 | 1,19 | 1,03 | 0,94 | 100 | no |
| USDJPY | 348 | 1,33 | 1,62 / 0,84 / 1,82 | 1,46 | 1,22 | 1,06 | 100 | no |
| AUDUSD | 311 | 0,81 | 0,89 / 0,87 / 0,56 | 0,91 | 0,72 | 0,80 | 10 | no |
| USDCAD | 334 | 0,69 | 0,73 / 0,52 / 0,94 | 0,80 | 0,59 | 0,69 | 0 | no |
| USDCHF | 348 | 0,79 | 0,61 / 0,98 / 0,99 | 0,90 | 0,70 | 0,75 | 12 | no |
| NZDUSD | 336 | 0,71 | 0,64 / 0,90 / 0,57 | 0,83 | 0,61 | 0,65 | 2 | no |
| EURGBP | 329 | 0,77 | 0,63 / 1,04 / 0,69 | 0,93 | 0,64 | 0,68 | 27 | no |
| EURJPY | 328 | 1,04 | 1,33 / 0,83 / 0,99 | 1,16 | 0,94 | 0,93 | 98 | no |
| GBPJPY | 385 | 1,09 | 1,11 / 0,94 / 1,43 | 1,24 | 0,96 | 1,01 | 100 | no |

**Verdetto: 0 coppie su 10 passano (servivano >= 3). Il motore non si trasferisce al forex.** Nessuna coppia ha PF >= 1,20 insieme a IS e OOS coerenti: USDJPY (la migliore, PF 1,33) ha IS 1,62 ma OOS 0,84, mediana delle 45 celle 1,06 (< 1,10): instabile. Anche a costo zero solo USDJPY e GBPJPY superano 1,2.

**Previsioni:** P1 (mediana celle 0,85-1,00) giusta per 8 coppie su 10 (range 0,65-1,06). P2 (0-2 coppie passano) giusta: 0. P3 (lordo vicino a 1,0) giusta per 7 coppie, sbagliata per le coppie JPY (1,16-1,46 lordo). **P4 SBAGLIATA:** il rango casuale e >= 94 per 5 coppie; spiegazione: gli ingressi casuali con SL 1 ATR e spread perdono (mediana casuale 0,79-0,93), quindi superarli non e un vantaggio se il PF resta ~1,0.

**Limiti:** barre H1 pessimiste (calibrate sull'oro, non M1 forex); giornata 17:00 New York; costi stimati (spread tipico x 1,5), non misurati sul feed; gli USD sono correlati fra loro.

**Conclusione:** la famiglia resta specifica dell'oro (non si trasferisce a indici ne forex). Candidati nuovi vanno cercati sull'oro con famiglie diverse (richiesta di Claudio 30/11). Non si apre nessun hold-out e non si ritocca nulla.
