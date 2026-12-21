# Slippage dell'oro a prezzi bassi: cosa si puo e non si puo misurare (21/12/2026)

**Misura diretta impossibile:** i fill reali FTMO esistono solo da dicembre 2026 (oro ~3.650-3.880, 8 fill). Non c'e nessun fill a prezzi bassi. Quello che si puo misurare dai M1 FTMO 2004-2026 e un PROXY: quanto e grande il movimento di un minuto negli orari di lavoro (10-21 server), per anno, in USD e in punti base del prezzo. Lo slippage d'ingresso sugli stop dipende dalla velocita del prezzo nel secondo del trigger, quindi dal range del minuto (ipotesi, non provata).

Dati: `SLIPPAGE_ORO_PREZZI_BASSI_PROXY_2026-12-21.csv` (anno "2027" = 19/11-18/12/2026, il periodo dei fill misurati).

| Periodo | prezzo | range M1 p90 (USD) | rapporto con dic. 2026 | range p90 (punti base) | rapporto bps |
|---|---|---|---|---|---|
| 2013 | 1.373 | 1,11 | 0,27 | 8,1 | 0,73 |
| 2015 | 1.167 | 0,73 | 0,18 | 6,3 | 0,56 |
| 2018 | 1.263 | 0,54 | 0,13 | 4,3 | 0,38 |
| 2021 | 1.794 | 1,22 | 0,30 | 6,8 | 0,61 |
| 2022 | 1.804 | 1,23 | 0,30 | 6,8 | 0,61 |
| 2025 | 3.344 | 2,76 | 0,68 | 8,3 | 0,74 |
| 2026 (gen-nov) | 4.433 | 4,95 | 1,21 | 11,2 | 1,00 |
| dic. 2026 | 3.666 | 4,08 | 1,00 | 11,1 | 1,00 |

## Lettura
- Il movimento di un minuto in USD NON e costante: nel 2021-22 e circa 0,3 volte quello di dicembre 2026, nel 2013-15 circa 0,2-0,3. In punti base e piu stabile (0,4-1,0 volte): quindi l'ipotesi "costante in USD" (x0,36 / x0,78 su tutti gli anni) e la piu pessimistica; la "proporzionale al prezzo" (scala 0,48 nel 2021-22, 0,31-0,37 nel 2013-15) e intermedia; il proxy di volatilita (0,13-0,30) e piu ottimistico ancora.
- **Se lo slippage segue la volatilita, nel 2021-22 il x0,78 equivarrebbe a circa x0,25-0,45 e il Monte Carlo F1 andrebbe letto vicino alle righe "proporzionale" (89-99% passate) o meglio.** Per il 2013-15 il quadro resta debole per un altro motivo (poche gambe e Emily/Stefy in perdita anche a costo basso).
- Limiti: il proxy e una misura di volatilita, non di slippage; dicembre 2026 e un mese molto volatile (puo gonfiare la media di 1,95 USD/oz); latenza e liquidita degli stop non si vedono nei M1; 8 fill, 5 episodi. Non e una misura reale: serve piu fill (dopo qualche mese di trading sulla challenge o sul reale).
