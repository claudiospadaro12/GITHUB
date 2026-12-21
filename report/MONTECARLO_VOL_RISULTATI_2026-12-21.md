# Monte Carlo con slippage oro scalato sulla volatilita (21/12/2026)

Richiesta di Claudio ("Si, rifallo con lo slippage scalato"). **Nessuna previsione scritta prima: sensibilita eseguita direttamente, dichiarato.** Stessi script e dati dei Monte Carlo del 21/12 (Fase 1 80k, Guardian 4,7%/9,5%, 5.000 percorsi, K=1), con `VOL=1`: lo slippage dell'oro (ingresso e uscita SL) di ogni operazione e moltiplicato per il fattore dell'anno = range M1 p90 (ore 10-21 server) dell'anno / range M1 p90 di dicembre 2026 (`SLIPPAGE_ORO_PREZZI_BASSI_PROXY_2026-12-21.csv`): 2013 0,27, 2014 0,17, 2015 0,18, 2021-22 0,30, 2025 0,68, 2026 (gen-nov) 1,21. Scala x0,36 (mediana dei 8 fill reali) e x0,78 (media). Indici/JPY/Tesla invariati. Per i report a tick si sottrae lo slippage gia' presente nel tester dopo la scalatura. Dati: `MONTECARLO_VOL_{TICK,F1,F2,2021_26}_DATI_2026-12-21.csv`.

| Finestra | costante x0,36 / x0,78 | prop. al prezzo x0,36 / x0,78 | **scalato sulla volatilita x0,36 / x0,78** |
|---|---|---|---|
| 2025-26 tick, 7 gambe | 99,9% / 98,8% | n/d | **99,9% / 98,9%** (76 / 92 gg) |
| 2021-07..2026, 6 gambe | 98,6% / 67,4% | n/d | **99,7% / 98,1%** (121 / 158 gg, fallite 0,2 / 1,1%) |
| F1 2021-22, 7 gambe | 95,6% / 35,6% | 99,4% / 88,8% | **99,7% / 96,4%** (123 / 162 gg, fallite 0,3 / 2,2%) |
| F2 2013-15, 3 gambe | 1,9% / 0% | 56,6% / 7,4% | **75,6% / 35,0%** (344 / 395 gg; non finite 24 / 61%) |

## Lettura
- Se lo slippage segue la volatilita (fattore 0,2-0,3 nei periodi con oro basso), la chiusura della Fase 1 resta alta anche a x0,78: 2021-22 passa da 36% (costante) a 96%. Il rischio non e lo slippage in se: e quanto vale nei periodi a prezzi bassi, mai misurato.
- Nel 2013-15 (3 gambe, oro in calo) il percorso e lento anche a x0,36: 24% non finisce entro 600 giorni; a x0,78 il 61% non finisce (poche gambe, nessun fallimento di massa ma non si arriva a +10%).
- L'effetto sul 2021-26 e forte (67% -> 98% a x0,78) perche nel 2021-24 il fattore e 0,17-0,37: la media dei fill di dicembre 2026 (volatilita alta) viene rapportata ai prezzi bassi.

## Limiti
Il proxy misura la volatilita del minuto, non lo slippage (latenza, liquidita e spike non sono nei M1); 2026 gen-nov a 1,21 e dic 2026 a 1,0 sono entrambi regimi molto volatili; 8 fill, 5 episodi; stesso x applicato a indici/JPY/Tesla; set in campione; nessun flottante; Zoe/Artu/ClauBigben/Goldichi/NasLory assenti. Fra "costante" (pessimistico) e "scalato sulla volatilita" (ottimistico) sta il vero: intervallo 2021-26 a x0,78 67-98%. Nessun consiglio su taglie.
