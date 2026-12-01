# Challenge FTMO 2-step 80.000 con i 3 EA nostri (01/12/2026)
Script `backtest_runner/simulatore/challenge_3ea.py`, tabella completa `CHALLENGE_3EA_80K_2026-12-01.csv` (33 combinazioni di rischio). EA: GoldenZoe (v1.14 chiusura venerdi), GoldenArtu P3, GBPUSD RSI pullback H. Niente set di Wim.
Regole simulate: Fase 1 +10%, Fase 2 +5%, perdita giornaliera 5% (equity contro equity del giorno prima), totale 10% statico, rischio % sul saldo chiuso. **118 partenze mensili, dic 2014 - set 2024**, Fase 2 dal giorno dopo la Fase 1. Tempo = giorni di calendario dalla partenza a fine Fase 2.
**Regola di scelta (scritta prima di guardare la tabella):** 0 fallite sulle 118 partenze, poi mediana dei giorni piu bassa.

| Zoe % | Artu % | GBPUSD % | Fallite | Mediana giorni | 75o perc. | Peggior giorno | DD dal picco max |
|---|---|---|---|---|---|---|---|
| **0,9** | **0,5** | **0,9** | **0/118** | **733 (~24 mesi)** | 1.312 | 2,0% | 11,1% |
| 0,5 | 0,9 | 0,9 | 0/118 | 812 | 1.306 | 2,0% | 10,0% |
| 0,9 | 0,9 | 0,5 | 0/118 | 854 | 1.391 | 2,0% | 11,4% |
| 1,3 | 0,9 | 0,9 | 13/118 | 518 | 919 | 2,4% | 15,2% |
| 1,3 | 1,3 | 0,9 | 18/118 | 483 | 843 | 2,8% | 16,4% |

- **Vincitrice: Zoe 0,9 + Artu 0,5 + GBPUSD_H 0,9: 118/118 completate, nessuna fallita.** Piu veloci esistono (483-518 giorni) ma falliscono il 11-15% delle partenze (DD dal picco 15-16%).
- Senza GBPUSD_H (stesso Zoe/Artu) il tempo sale a 1.350-1.760 giorni: il terzo EA e quello che accorcia di piu.
- **Tempo lungo: la mediana e di circa 2 anni** perche le partenze coprono 2014-2024 (oro piatto o in calo in vari anni). Nelle sim con l'oro in rialzo 2024-26 i tempi erano 8-11 mesi: dipende dal regime, non da una promessa.
- Limiti: GBPUSD_H ha il flottante STIMATO (perdita = R finale per tutti i giorni, vincita = 0); Zoe/Artu minimi flottanti SOMMATI, 1 minuto; Artu 2014-26 solo simulato (a tick solo 2024-26); 30 op di Artu a tick; min giorni (4) e consistency FTMO non modellati; swap forex non modellato; sizing a rischio, non a lotti. Nessun consiglio su taglie: scelta di Claudio.
- **Set** in `forward_demo/CHALLENGE_80K_COMBO/`: `1_GoldenZoe_H4_rischio0.9_Venerdi.set` (magic 972322), `2_GoldenArtu_XAUUSD_rischio0.5.set` (lotto da rischio 0,5%, magic 974311), `3_EAF_RSIPB_GBPUSD_H_rischio0.9.set` (magic 976302).
