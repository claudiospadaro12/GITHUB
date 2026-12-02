# Ichimoku TK: set PROP / MEDIO / ALTO e previsioni challenge 80.000 (02/12/2026)
Criteri e previsioni scritti prima: `ICHIMOKU_SET_PROFILI_CRITERI_2026-12-02.md`. Script `backtest_runner/simulatore/ichimoku_challenge_profili.py`, dati `ICHIMOKU_SET_PROFILI_DATI_2026-12-02.csv`. Set: `forward_demo/Ichimoku_set/Ichimoku_set_{PROP,MEDIO,ALTO}.set` (solo `InpRiskPercent` 0,15 / 0,30 / 0,50, `InpMagic` 979101 / 979102 / 979103, `InpUsaGuardian=true`; il resto e' il default dell'EA; l'EA non ha input per il commento). I set non sono stati provati nel tester.

| Profilo | Rischio/op | DD 2022-26 | DD 2004-26 |
|---|---|---|---|
| PROP | 0,15% | 2,9% | 7,1% |
| MEDIO | 0,30% | 5,8% | 14,2% |
| ALTO | 0,50% | 9,7% | 23,6% |

**Challenge FTMO 2-Step 80.000 (Fase 1 +10%, Fase 2 +5%, giornaliero 5%, totale 10% statico).** Tempi = mediana in giorni solo delle partenze che completano; "completate" = quota su tutte.
| Profilo | Gruppo di partenze | Completate | Fallite (giornaliero / totale) | Non finite entro i dati | Mediana giorni | Giorno peggiore | DD dal picco max |
|---|---|---|---|---|---|---|---|
| PROP | A mensili 2005-24 (237) | 40 (17%) | 0 / 0 | 197 | 962 | 1,75% | 7,6% |
| PROP | B mensili 2021-24 (45) | 1 | 0 / 0 | 44 | 1.097 | 0,91% | 3,4% |
| PROP | C settimanali gen-giu 2025 (26) | 0 | 0 / 0 | 26 | n.d. | 0,85% | 3,4% |
| MEDIO | A | 126 (53%) | 0 / 45 | 66 | 637 | 3,47% | 14,8% |
| MEDIO | B | 35 (78%) | 0 / 0 | 10 | 857 | 1,87% | 6,8% |
| MEDIO | C | 14 (54%) | 0 / 0 | 12 | 310 | 1,69% | 6,8% |
| ALTO | A | 163 (69%) | 5 / 48 | 21 | 490 | 5,66% | 20,2% |
| ALTO | B | 44 (98%) | 0 / 0 | 1 | 784 | 3,02% | 11,1% |
| ALTO | C | 26 (100%) | 0 / 0 | 0 | 237 | 2,66% | 11,0% |

**Lettura onesta**
- **PROP e troppo lento** per una challenge: ~2,5% annuo, praticamente nessuna partenza finisce in 2-3 anni. Mai fallisce, ma non conclude.
- **MEDIO** completa 53% su tutta la storia, 45 fallite per il 10% totale (19%); nel 2025 14/26 con mediana 310 giorni, il resto non finisce entro i dati.
- **ALTO** completa 69% su tutta la storia, 22% fallite (5 giornaliero, 48 totale); sulle partenze di gen-giu 2025 (oro in rialzo) 26/26 in mediana 237 giorni (~8 mesi), ma il giorno peggiore sulla storia lunga arriva al 5,66% (sopra il limite del 5%) e il DD dal picco al 20%.
- Il rendimento del 2025-26 e un terzo di tutto il vantaggio dell'EA (PF 1,53 solo 2025): le mediane brevi vengono dalla finestra con oro in rialzo, non dalla media.
- Correlazione 0,44-0,49 con GoldenZoe: aggiungerli insieme raddoppia il rischio oro, non diversifica.
- 17% delle operazioni attraversa il weekend (funded Standard FTMO: non compatibile senza chiusura del venerdi). Costi 0,35 USD + swap 5,5% annuo; flottante dall'H1 (minimi barra); replica Python, non tick.
**Previsioni:** P1 (PROP completa < 40%) giusta (17%); P2 (MEDIO fallisce >= 15%) giusta (19%); P3 (ALTO fallisce >= 40%) SBAGLIATA (22%); P4 (ALTO su 2025 >= 80% con 0 fallite in < 400 giorni) giusta (100%, 237 giorni); P5 (giorno peggiore ALTO > 3%) giusta (5,66%).
Nessun consiglio su taglie: decide Claudio.
