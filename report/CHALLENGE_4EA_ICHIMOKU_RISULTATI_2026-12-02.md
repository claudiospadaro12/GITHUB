# Challenge 80.000 con Ichimoku + GoldenZoe + GoldenArtu + GBPUSD_H: risultati (02/12/2026)
Criteri e previsioni scritti prima: `CHALLENGE_4EA_ICHIMOKU_CRITERI_2026-12-02.md`. Script `backtest_runner/simulatore/challenge_4ea_ichimoku.py`, dati `CHALLENGE_4EA_ICHIMOKU_DATI_2026-12-02.csv` (48 combinazioni: Zoe 0,5/0,9/1,3 x Artu 0,5/0,9 x GBPUSD_H 0,5/0,9 x Ichimoku 0/0,15/0,30/0,50). Gruppo A = 118 partenze mensili 2014-12..2024-09; gruppo C = 26 settimanali gen-giu 2025.

**Regola scritta prima (0 fallite su A, giorno peggiore <= 3,5%, poi mediana minima): 11 combinazioni su 48 passano il filtro.**
| Combinazione | Complete A | Mediana A | Giorno peggiore | DD dal picco | Complete C / mediana C |
|---|---|---|---|---|---|
| **Zoe 0,5 + Artu 0,9 + GBP 0,9 + Ichimoku 0,15 (PROP)** | 118/118 | **583 g (~19 mesi)** | 1,96% | 9,5% | 25/26 / 294 g |
| Zoe 0,9 + Artu 0,5 + GBP 0,9 (migliore SENZA Ichimoku, come il 01/12) | 118/118 | 733 g (~24 mesi) | 1,99% | 11,1% | 14/26 / 343 g |
| Zoe 0,5 + Artu 0,9 + GBP 0,9, senza Ichimoku | 118/118 | 812 g | 1,98% | 10,0% | 1/26 / 414 g |

- **Ichimoku PROP (0,15%) accorcia la migliore combinazione del 20%** (583 contro 733 giorni) con DD dal picco piu basso (9,5% contro 11,1%): e il rischio piu piccolo di Zoe (0,5) a fare spazio. Sul gruppo C 25/26 completano contro 14/26.
- **Ichimoku MEDIO (0,30) e ALTO (0,50): nessuna combinazione con 0 fallite.** Nei 24 casi con Ichimoku >= 0,30 il giorno peggiore supera il 3,5% (fino a 5,77%). A Zoe 1,3 le fallite sul gruppo A salgono da 53 (senza Ichimoku) a 85 (0,15), 159 (0,30), 205 (0,50).
- **Gruppo C (2025, oro in rialzo):** le piu veloci sono Zoe 1,3 + Ichimoku 0,50 (171 giorni, 26/26 complete), ma sul gruppo A le stesse combinazioni falliscono 46-51 volte su 118 (5 per il 5% giornaliero): il tempo breve del 2025 non dice nulla sul rischio.
- **Il vantaggio e di tempo, non di sicurezza.** Ichimoku e oro come Zoe e Artu: correlazione 0,44-0,49 sui profitti chiusi; il rischio comune e il mercato oro. Con Zoe a 0,5 il peso dell'oro totale (Zoe 0,5 + Artu 0,9 + Ichimoku 0,15) resta simile alla combinazione del 01/12.
- Mediane di circa 19 mesi: piu lunghe dei 7-8 mesi dei mix da 5 EA con set di Wim (altra finestra e altre taglie).

**Previsioni:** P1 (< 25% di accorcio) giusta (20%); P2 (la scelta cade su 0,15 o 0,30, non su ALTO) giusta (solo 0,15); P3 (fallite a Zoe 1,3 + Ichimoku 0,50) giusta; P4 (gruppo C piu veloce con Ichimoku 0,50) giusta; P5 (giorno peggiore > 3,5% con Ichimoku >= 0,30) giusta. 5/5 (il numero di combinazioni nel criterio era scritto 72: erano 48).
**Limiti:** una finestra dell'oro in rialzo nelle partenze recenti, Zoe/Artu a 1 minuto, Ichimoku con flottante H1 (replica, set non provati nel tester), GBPUSD_H flottante stimato, partenze correlate. Nessun consiglio su taglie: decide Claudio.
