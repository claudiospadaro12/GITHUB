# Ichimoku TK, round 2 sul regime D1 (L7): risultati (02/12/2026)
Criteri scritti prima: `ICHIMOKU_L7_ROUND2_CRITERI_2026-12-02.md` (ritenzione 65%, dichiarata dopo il round 1). Script `backtest_runner/simulatore/ichimoku_l7_round2.py`, dati `ICHIMOKU_L7_ROUND2_DATI_2026-12-02.csv`. Contatore prove Ichimoku 12.

| SMA D1 | Operazioni | PF IS | PF OOS | PF HO | Costi x2 | DD chiuso | Anni + |
|---|---|---|---|---|---|---|---|
| base | 2.008 | 1,32 | 1,20 | 1,33 | 1,07 | 47,2R | 70% |
| 100 | 1.278 (64%) | 1,29 | 1,38 | 1,34 | 1,12 | 26,0R | 64% |
| 150 | 1.338 (67%) | 1,37 | 1,37 | 1,29 | 1,14 | 24,5R | 67% |
| 200 | 1.352 (67%) | 1,47 | 1,29 | 1,26 | 1,15 | 35,0R | 62% |
| 250 | 1.377 (69%) | 1,44 | 1,29 | 1,28 | 1,14 | 33,0R | 65% |
| 300 | 1.407 (70%) | 1,47 | 1,20 | 1,32 | 1,14 | 44,1R | 65% |

**Cancelli**
1. IS e OOS >= base + 0,05 (IS >= 1,37, OOS >= 1,25) con ritenzione >= 65% e DD non peggiore: passano **solo SMA 200 e 250 (2/5 contro i 4/5 richiesti)**. SMA 150 manca l'IS di 0,004 (1,369 contro 1,374); SMA 100 ha IS 1,29 e ritenzione 64%; SMA 300 non migliora l'OOS (1,20). **FALLITO.**
2. Plateau (IS >= 1,25 e OOS >= 1,15): 5/5. **Passato.** Il filtro non e' fragile, ma il guadagno si sposta fra IS e OOS a seconda della SMA (SMA corte meglio in OOS, lunghe in IS).
3. Ingressi casuali (sottoinsiemi della base con 1.352 operazioni, 2.000 estrazioni): PF IS rango 95 (passa), **PF OOS rango 81 (sotto 90: bandiera)**; DD 35,0R contro mediana casuale 41,5R, rango 23 (passa di poco). Quindi meta' del calo del DD (47,2R -> 41,5R) si ottiene solo togliendo operazioni a caso; il merito vero del filtro e' circa -6,5R.
4. Correlazione con GoldenZoe V0: mensile 0,49 (base) -> **0,44** (SMA 200), settimanale 0,25 -> 0,29: **non sale**, resta sotto 0,5 ma sul limite: non scorrelato.
5. Costi x2 1,15 (>= 1,10), anni positivi 62% (>= 60%), n >= 200: passati.
6. HO 2023-26: 1,26 contro 1,33 (-0,07), riportato, non usato.

**Rischio prop (non cancello):** il rischio per operazione che porta il DD chiuso 2004-26 sotto l'8% sale da 0,17% (base) a 0,23% (SMA 200): a 0,5% per operazione il DD resta 17,5% contro 23,6%. Ichimoku continua a non essere un candidato prop a 0,5%.

**Verdetto: L7 NON ADOTTATA** (cancello 1 fallito: 2/5). Resta un'indicazione coerente (meno DD, PF poco piu' alto, plateau pieno) ma troppo debole rispetto al caso e dipendente dalla SMA scelta. Nessuna modifica all'EA. Ichimoku TK resta candidato B in osservazione, come test del 02/12.
**Previsioni:** P1 (>= 4/5 con +0,05) SBAGLIATA (2/5); P2 (PF IS e OOS oltre il 90 percentile) meta' giusta (IS 95, OOS 81); P3 (DD sotto il 25 percentile) giusta (23); P4 (correlazione oltre 0,5) SBAGLIATA (0,44); P5 (HO non peggio di -0,10) giusta; P6 (adottata, 25%) giusta: non adottata.
