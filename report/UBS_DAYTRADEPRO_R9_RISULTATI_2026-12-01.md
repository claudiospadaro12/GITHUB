# R9: Daytrade Pro a singola coppia (set UBS di Wim), hold-out 2005-12 e tick reali 2025-26 (01/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR9_20261201_1703`, 12 passate, 0,1 lotti, deposito 100.000, Risk=0, UBS 9.5. Criteri/previsioni: `UBS_DAYTRADEPRO_SINGOLA_CRITERI_2026-12-01.md`. Dati: `UBS_NOTTE/RISULTATI_R9_2026-12-01.csv` (la colonna anni positivi non e affidabile: parsing da rivedere, non usata).
| Coppia | Set | Hold-out 2005-12 (1 min) PF / op | Tick 2025-26 PF / op / netto | Esito |
|---|---|---|---|---|
| **EURUSD** | J008 | **2,25** / 378 | **11,74** / 138 / +3.060 | **PASSA** |
| **USDJPY** | J037 | **1,42** / 341 | **1,24** / 78 / +282 | **PASSA** |
| GBPJPY | J018 | 1,63 / 158 | 1,11 / 32 / +160 | no (tick < 1,15) |
| NZDUSD | J022 | 1,93 / 98 | 1,02 / 33 / +4 | no |
| AUDUSD | J001 | 1,66 / 325 | 0,79 / 62 / -146 | no |
| GBPUSD | J019 | 4,74 / 253 | **0,27** / 79 / -1.403 | no (perde a tick) |
Cancello (scritto prima): hold-out PF >= 1,20 con >= 20 op **e** tick PF >= 1,15 con >= 15 op. **Candidati: EURUSD J008 e USDJPY J037.** Qualita storico 99-100%.
**Previsioni:** P1 (>= 4/6 hold-out >= 1,20) CORRETTA (6/6); P2 (>= 3/6 tick >= 1,15) SBAGLIATA (2/6); P3 (>= 2 candidati) CORRETTA; P4 (EURUSD hold-out < 2,0) SBAGLIATA (2,25).
**Avvertenze:** (1) GBPUSD: hold-out 4,74 contro tick 0,27, scarto non spiegato (regime o differenza fra i due modelli). (2) EURUSD PF 11,74 con DD 0,96% e' sospetto: i set usano **stop virtuali** (`useVirtualStops=1`, hard stop di sicurezza = 0, trailing stretto 20-35): nel tester gli stop virtuali scattano esatti, nella realta con slippage il PF sara piu basso; nessun SL sul server. (3) `EnableGrid=false`, niente griglia/martingala nei set J008/J037 (verificato sul file .set). (4) Il PF a tick 2025-26 di J008 (138 op) non si vede nel 2020-26 a 1 minuto (509 op): il confronto fra le due colonne non e diretto. (5) Un solo feed (BCM). Set di Wim: rivalutabile (decisione 01/12) con nome/magic propri.
**Prossimo (R10):** 37 vicini +-20% per J008 e J037 (set DIVERSI e unici), correlazione con GoldenZoe/Artu/GBPUSD_H, DD per lotto; poi decisione di Claudio.
