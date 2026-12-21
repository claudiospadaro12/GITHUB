# Monte Carlo con slippage oro aggiornato x0,36 e x0,78 (criteri e previsioni PRIMA, 21/12/2026)

Stessi script e finestre dei Monte Carlo del 21/12 (2021-07..2026 a 1 minuto con 6 gambe; 2025-26 a tick con 7 gambe; F1 2021-22 con 7 gambe, slippage oro costante e proporzionale al prezzo; F2 2013-15 con 3 gambe), cambia solo la scala x: **x0,36 = mediana e x0,78 = media dei 8 fill d'oro reali** (`FTMO_SLIPPAGE_RISULTATI_2026-12-21.md`). Altri parametri e slippage degli altri strumenti invariati (x applicato a tutti, come prima). Fase 1 80k, Guardian 4,7%, 5.000 percorsi, K=1.

## Previsioni (interpolando le tabelle precedenti)
- P1 (65%): 2021-26 a x0,78 passate fra 60% e 80%.
- P2 (70%): 2021-26 a x0,36 passate >= 95%.
- P3 (65%): F1 (costante) a x0,78 passate < 60%.
- P4 (60%): F1 (proporzionale) a x0,78 passate >= 85%.
- P5 (55%): F2 (proporzionale) a x0,36 passate >= 50%.
- P6 (70%): tick 2025-26 a x0,78 passate >= 98%.

Limiti invariati: 8 fill, 5 episodi; stesso x anche a indici/JPY/Tesla; set in campione; nessun flottante; nessun consiglio su taglie.
