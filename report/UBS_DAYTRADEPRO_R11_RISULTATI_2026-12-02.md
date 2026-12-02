# R11: varianti Daytrade Pro a tick reali 2025-26, risultati (02/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR11_20261201_2207`, 11 passate, 100% tick reali BCM 2025-01..2026-11, 0,1 lotti, deposito 100.000. Dati: `UBS_NOTTE/RISULTATI_R11_2026-12-02.csv`. Criteri scritti prima: `UBS_DAYTRADEPRO_R11_CRITERI_2026-12-01.md`.

| Variante (job) | PF | Op | Netto EUR | DD equity | Cancello (PF>=1,15, op>=15) |
|---|---|---|---|---|---|
| EURUSD V1 (QEJ1B) | 9,08 | 123 | +2.625 | 1,32% | passa |
| EURUSD V2 | 12,67 | 141 | +3.327 | 1,28% | passa |
| EURUSD V3 | 38,89 | 183 | +4.443 | 1,28% | passa |
| EURUSD V4 | 14,90 | 134 | +3.269 | 0,80% | passa |
| EURUSD V5 | 9,16 | 113 | +2.311 | 1,18% | passa |
| EURUSD V6 | 13,51 | 149 | +2.907 | 0,86% | passa |
| USDJPY V1 (QUJ1B) | 0,71 | 84 | -324 | 1,43% | NO |
| USDJPY V2 | 1,16 | 92 | +197 | 1,15% | passa di 0,01 |
| USDJPY V3 | 1,34 | 80 | +377 | 0,87% | passa |
| USDJPY V4 | 0,92 | 77 | -81 | 0,93% | NO |
| USDJPY V5 | 1,38 | 64 | +414 | 0,80% | passa |

**Famiglie:** EURUSD 6/6 (soglia 4/6) e USDJPY 3/5 (soglia 3/5): entrambe passano. **Previsioni:** P1 giusta (6/6), P2 giusta di misura (3/5, V2 per 0,01), P3 SBAGLIATA (PF mediano EURUSD 13,09 contro 11,74 del base: non e' sceso), P4 giusta (2 USDJPY sotto 1,0).

**Limiti (da dire):** (1) EURUSD PF 9-39 con DD 1,3% e vincenti 75%: valori da stop VIRTUALI senza hard stop, che il tester esegue al prezzo esatto; dal vivo servono EA acceso, connessione, gap e slippage: NON misurato. Un PF di 38,89 non e' un'aspettativa. (2) USDJPY: calo reale dal 2024 (R7), solo 3/5 passano e V2 e' al limite. (3) 22 mesi, un solo feed (BCM). (4) Tutte le varianti derivano dallo stesso set: un solo edge, non 11 strategie (correlazione fra varianti da misurare). Utilizzabili, NON in flotta.
