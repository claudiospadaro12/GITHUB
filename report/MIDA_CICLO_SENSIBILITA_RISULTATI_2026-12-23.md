# Midas V6: sensibilita alla definizione del ciclo - risultati (23/12/2026)
Criteri e previsioni: `MIDA_CICLO_SENSIBILITA_CRITERI_2026-12-23.md`; script `backtest_runner/simulatore/mida_ciclo_sens.py`; dati `MIDA_CICLO_SENSIBILITA_RISULTATI_2026-12-23.txt`. Regole V6a della collega, oro FTMO M1 2017.07-2026.11, costo 0,35; cambia SOLO il filtro cicli.

| Definizione del ciclo | n IS/OOS/HO | PF netto IS | OOS | HO | G2 |
|---|---|---|---|---|---|
| ref (mia ricostruzione) | 395/179/48 | 0,81 | 0,55 | 0,86 | no |
| nessun ciclo | 1388/602/179 | 0,71 | 0,67 | 0,89 | no |
| solo stocastico veloce 5,3 | 271/136/36 | 0,78 | 0,74 | 0,69 | no |
| solo stocastico lento 75,20 | 39/11/3 | 0,75 | 1,01 | 0,54 | no (campione troppo piccolo) |
| pendenza invece del segno | 17/4/3 | 0,71 | 0,07 | 33,6 | no (campione troppo piccolo) |
| filtro CASUALE, stessa quota (30 estrazioni) | - | mediana 0,73 (max 0,93) | mediana 0,65 (max 0,98) | - | no |

Nessuna definizione supera G2 (PF IS >= 1,25 e OOS >= 1,15 con >= 200 operazioni). Il ciclo cambia poco: "nessun ciclo" e il filtro casuale danno PF simili a "ref". Il PF e sempre sotto 1 sul 2017-24 qualunque sia il filtro.

Previsioni 3 su 4: P1 giusta (nessuna passa), P2 SBAGLIATA (nessun ciclo contro ref: OOS +0,12), P3 giusta (casuale IS 0,73 contro 0,81), P4 giusta (massimo IS 0,81).

Limiti: 5 definizioni mie, non il suo indicatore; lo "slow" e la "pendenza" hanno troppe poche operazioni per essere giudicati; il suo ciclo potrebbe essere una cosa diversa da uno stocastico composito. Contatore prove Midas 108.
