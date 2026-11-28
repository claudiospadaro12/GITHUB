# Challenge FTMO da 80.000 con i 3 EA (GoldenZoe + DowRaptor `g` + GoldJack): tempistiche (28/11/2026)
Script `backtest_runner/simulatore/gz_dow_jack_portafoglio.py` (estende `gz_dow_portafoglio.py`; uscita completa `GOLDENZOE_DOWRAPTOR_GOLDJACK_dati.txt`). Regole FTMO 2-Step lette dai termini: perdita giornaliera 5%, perdita totale 10% statica, Fase 1 +10%, Fase 2 +5%, 4 giorni minimi (sempre rispettati).
**Verifica del simulatore:** le righe "senza GoldJack" riproducono esattamente la tabella del 22/11 (es. PROP+PROP 30% / 629 giorni, MEDIO+MEDIO 67% / 267, ALTO+ALTO 51% / 154 con 42 fallite).
**Dati:** 90 partenze settimanali dal 26/09/2024 (limite: l'ultima 150 giorni prima del 13/11/2026). Oro = GoldenZoe sul simulatore FTMO a minuti (rischio % sull'equity); Dow `g` = 127 operazioni vere del tester a tick; **GoldJack = 31 operazioni vere (hold-out 2023-24 per set-dic 2024 a 1 minuto + tick 2025-26 fino al 30/10/2026)**, a StartLots 0,1 moltiplicate per profilo. Combinazioni = i tre EA allo stesso profilo: PROP (oro 0,5% + Dow ~1,5 lotti + GoldJack 0,4), MEDIO (0,9% + Dow ~3,1 + 0,9), ALTO (1,3% + Dow ~5,2 + 1,3).

## Fase 1 (+10%): % passate | giorni (mediana, 10%-90%) | fallite per perdita giornaliera | non concluse
| Combinazione | con i 3 EA | senza GoldJack (oro+Dow) |
|---|---|---|
| **PROP** | 32% (29/90) \| **420** (341-502) \| 0 \| 61 | 30% \| 629 \| 0 \| 63 |
| **MEDIO** | 66% (59/90) \| **210** (145-336) \| 0 \| 31 | 67% \| 267 \| 0 \| 30 |
| **ALTO** | 43% (39/90) \| **141** (66-189) \| **42** \| 9 | 51% \| 154 \| 42 \| 2 |
| mix oro ALTO + Dow MEDIO + GoldJack ALTO | 71% (64/90) \| **139** (75-262) \| 0 \| 26 | (oro ALTO + Dow MEDIO: 72% \| 218) |
| mix oro ALTO + Dow MEDIO + GoldJack MEDIO | 71% \| 179 (79-321) \| 0 \| 26 | |
| oro MEDIO + GoldJack MEDIO (senza Dow) | 54% \| 267 (182-392) \| 0 \| 41 | |

## Fase 2 (+5%)
| Combinazione | con i 3 EA | senza GoldJack |
|---|---|---|
| **PROP** | 67% \| **210** (125-322) \| 0 \| 30 | 67% \| 256 \| 0 \| 30 |
| **MEDIO** | 97% (87/90) \| **112** (40-241) \| 0 \| 3 | 100% \| 146 \| 0 \| 0 |
| **ALTO** | 88% (79/90) \| **67** (20-158) \| **11** \| 0 | 60% \| 77 \| 36 \| 0 |
| mix oro ALTO + Dow MEDIO + GoldJack ALTO | 91% \| 81 (28-146) \| 0 \| 8 | |
| mix oro ALTO + Dow MEDIO + GoldJack MEDIO | 94% \| 91 (27-168) \| 0 \| 5 | |

**Tempo totale stimato (mediana Fase 1 + mediana Fase 2, non misurato in sequenza):** PROP circa 630 giorni (21 mesi), MEDIO circa 320 giorni (10-11 mesi), ALTO circa 210 giorni (7 mesi), mix oro ALTO + Dow MEDIO + GoldJack ALTO circa 220 giorni.

## Lettura
1. **GoldJack accorcia i tempi ma non e' decisivo:** PROP 629 -> 420 giorni (Fase 1), MEDIO 267 -> 210, Fase 2 MEDIO 146 -> 112; la percentuale di passate resta simile (in MEDIO Fase 2 scende dal 100% al 97%: 3 partenze non concluse). Ha solo 31 operazioni in 25 mesi (circa 15 all'anno): pesa poco sul P&L.
2. **Il profilo ALTO con il Dow ALTO e' il problema, non GoldJack:** 42 partenze su 90 falliscono per perdita giornaliera (11/12/2025: -7% del conto con il Dow ALTO) in Fase 1, 11 in Fase 2 (36 senza GoldJack: GoldJack aiuta a guadagnare prima del giorno nero). Con il Dow a MEDIO le fallite sono 0.
3. **Miglior compromesso nei dati (non e' un consiglio):** oro ALTO + Dow MEDIO + GoldJack ALTO: 71% / 139 giorni in Fase 1 e 91% / 81 giorni in Fase 2, 0 fallite per perdita giornaliera o totale.
4. **Limiti:** una sola finestra storica (26/09/2024-13/11/2026) con oro in rialzo; partenze settimanali sovrapposte (non indipendenti: le percentuali non sono probabilita'); 127 operazioni del Dow e 31 di GoldJack; GoldJack e Dow contati al saldo chiuso (niente flottante, GoldJack chiude in minuti); il Dow e di Wim e non verificato sull'FTMO reale (e bloccato da "Invalid stops" su U30USD); lotti di GoldJack scalati linearmente da 0,1 StartLots; le "non concluse" sono partenze che non hanno raggiunto l'obiettivo entro il 13/11/2026 (partenze piu' tarde = meno tempo disponibile: i tempi delle PROP sono tagliati dal limite dei dati); costi FTMO del Dow e di GoldJack dai tester BCM, non da FTMO; set di Wim (fuori flotta fino a decisione di Claudio).
