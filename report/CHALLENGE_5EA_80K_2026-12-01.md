# Challenge FTMO 80.000 con i 3 EA nostri + GoldJack e Dow g di Wim (01/12/2026)
Script `backtest_runner/simulatore/challenge_5ea.py` e `challenge_5ea_dd.py`; tabella completa (216 combinazioni) `CHALLENGE_5EA_80K_2026-12-01.csv`.
**Finestra: 90 partenze settimanali dal 26/09/2024 al 13/11/2026** (i set di Wim hanno operazioni solo da li: Dow g 127 op, GoldJack 31 op). Fase 1 +10%, Fase 2 +5%, giornaliero 5%, totale 10% statico. Tempo = giorni dalla partenza alla fine della Fase 2; "completate" = partenze che finiscono entro i dati (le ultime ~35 non hanno tempo).
**Regola scritta prima:** 0 fallite, peggior giorno <= 3,5% (margine sul 5%), poi mediana minima.

| Combinazione | Completate | Fallite | Mediana giorni | Peggior giorno | DD dal picco |
|---|---|---|---|---|---|
| **Zoe 1,3% + Artu 0,9% + GBPUSD_H 0,9% + Dow g 1,55 lotti + GoldJack 1,3 lotti** | 55 | 0 | **189 (~6 mesi)** | 2,4% | 7,4% |
| Zoe 1,3 + Artu 0,9 + GBPUSD_H 0,9 + GoldJack 1,3 (senza Dow) | 56 | 0 | 218 | 2,3% | 8,9% |
| Solo i 3 nostri, stessa finestra: Zoe 1,3 + Artu 0,9 + GBPUSD_H 0,9 | 55 | 0 | 287 | 1,9% | 8,2% |
| Piu veloce ma rischiosa: stessi 5 con Dow 3,1 lotti e GoldJack 0,9-1,3 | 55-57 | 0 | 188-190 | **4,5%** | 7,3% |

- **Con Wim: 189 giorni contro 287 dei soli nostri (-34%).** Il Dow a 3,1 lotti non accorcia ma porta il peggior giorno a 4,5% (vicino al 5%): scartato dalla regola.
- Zoe e il rischio ALTO 1,3%: su 2014-24 (sim a 3 EA del 01/12) Zoe 1,3 falliva 11-15% delle partenze; qui 0 fallite ma la finestra e l'oro in rialzo.
- **Limiti:** una sola finestra (oro in rialzo 2024-26, 25 mesi); Dow g (127 op) e GoldJack (31 op) a 0,1 lotti scalati linearmente (DD per lotto di GoldJack instabile 3,7x fra periodi); flottante Dow/GoldJack solo dalle perdite chiuse del giorno; set di Wim FUORI flotta per decisione 21/11 (usarli e una decisione di Claudio) e FTMO chiede strategia unica/EA di terzi con tetto di capitale. Nessun consiglio su taglie.
- **Set** in `forward_demo/CHALLENGE_80K_COMBO_CON_WIM/` (magic 972323 / 974311 / 976302 / 790001 / 973313, tutti diversi).
