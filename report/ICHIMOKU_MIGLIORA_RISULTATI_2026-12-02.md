# Ichimoku TK: si puo migliorare? Risultati (02/12/2026)
Criteri e previsioni scritti prima: `ICHIMOKU_MIGLIORA_CRITERI_2026-12-02.md`. Script `backtest_runner/simulatore/ichimoku_migliora.py`, dati `ICHIMOKU_MIGLIORA_DATI_2026-12-02.csv`. Oro H1 FTMO 2004-26, replica Python, una leva alla volta (contatore prove +8).

| Leva | Operazioni | PF IS | PF OOS | PF HO | DD chiuso (R) | Anni + |
|---|---|---|---|---|---|---|
| B0 base | 2.008 (100%) | 1,32 | 1,20 | 1,33 | 47,2 | 70% |
| L1 ADX>22 | 868 (43%) | 0,88 | 1,29 | 1,18 | 40,6 | 48% |
| L2 Kijun | 2.008 (100%) | 1,32 | 1,20 | 1,33 | 47,2 | 70% (filtro inerte: gia' implicato dalla nuvola) |
| L3 espansione BB | 1.017 (51%) | 1,16 | 1,04 | 1,21 | 41,5 | 61% |
| L4 uscita Kijun | 2.046 (102%) | 1,23 | 1,27 | 1,17 | 41,2 | 70% |
| L5 chandelier 3 | 2.064 (103%) | 1,15 | 1,19 | 1,42 | 38,4 | 78% |
| L6 TP 2R | 2.063 (103%) | 1,13 | 1,02 | 1,01 | 50,6 | 57% |
| **L7 regime D1 (SMA200)** | **1.352 (67,3%)** | **1,47** | **1,29** | 1,26 | **35,0** | 62% |
| **L8 no ore 18-23 (post hoc)** | **1.398 (69,6%)** | **1,39** | **1,33** | 1,42 | **31,0** | 74% |

**Verdetto con la regola scritta (IS e OOS +0,05, >= 70% operazioni, DD non peggiore): 0 leve adottate.** L1, L3, L4, L5, L6 peggiorano l'IS; L2 e' inerte. **L7 e L8 passano PF e DD ma falliscono SOLO la ritenzione (67,3% e 69,6% contro 70%).** Soglia NON modificata a posteriori.
- L7 e' l'unica leva a priori (1 parametro standard): IS +0,15, OOS +0,09, DD -26%, ma anni positivi scendono (70% -> 62%) e HO cala (1,26 contro 1,33).
- L8 e' POST HOC (l'ora e' stata guardata sullo stesso campione nella forense): non fa fede, anche se migliora IS, OOS e HO.
- Combinazioni (L7+L8) non provate: la regola le ammetteva solo con leve adottate da sole.

**Previsioni:** P1 (>= 1 adottata, 45%) SBAGLIATA; P2 giusta; P3 (L7 non alza il PF OOS di +0,05) SBAGLIATA (+0,09); P4 (ADX/BB tagliano >30%) giusta (43% / 51%); P5 (L8 solo IS) SBAGLIATA (migliora anche OOS); P6 (chandelier peggiora) in gran parte giusta (IS 1,15, OOS pari, HO migliore).

**Prossimo passo possibile (round 2 pre-registrato, decide Claudio):** L7 da sola con plateau sulla SMA (100/150/200/250/300), controllo ingressi casuali, correlazione con GoldenZoe (un filtro di regime di trend probabilmente la ALZA oltre 0,47) e ritenzione dichiarata 65-70% come nuova regola scritta prima; poi eventuale input nell'EA (`InpUsaRegimeD1`) e prova nel tester. Senza modifiche all'EA, Ichimoku resta candidato B come da test del 02/12.
