# Challenge 80k con il Dow NOSTRO (V2, V3, V5), risultati (02/12/2026)
**Cos'e:** stesso mix da 5 EA (Zoe 1,3% venerdi + Artu 0,9% + GBPUSD_H 0,9% + GoldJack 1,3 lotti + Dow 1,55 lotti) con il Dow `g` di Wim sostituito dalle varianti R13. Criteri/previsioni: `CHALLENGE_DOW_NOSTRO_CRITERI_2026-12-02.md`; script `backtest_runner/simulatore/challenge_dow_nostro.py`; dati `CHALLENGE_DOW_NOSTRO_2026-12-02.csv`. Tempi = mediana su partenze gen-giu 2025 (26/26 complete in tutte le righe); fallite su 90 partenze; DD dal picco su 90 partenze.

| Scala | Dow | Fallite/90 | Giorno peggiore | DD picco | Mediana giorni |
|---|---|---|---|---|---|
| x1,0 | g (Wim) | 0 | 2,38% | 7,4% | 220 |
| x1,0 | V2 | 0 | 2,30% | 8,7% | 225 |
| x1,0 | V3 | 0 | 2,35% | 7,4% | 227,5 |
| x1,0 | V5 | 0 | 2,30% | 8,8% | 225 |
| x1,0 | V2+V3+V5 | 0 | 2,30% | 8,2% | 225 |
| x1,5 | g (Wim) | 0 | 3,56% | 10,8% | 165,5 |
| x1,5 | V2 | **1** | 3,46% | 12,8% | 168,5 |
| x1,5 | V3 | 0 | 3,52% | 10,9% | 165,5 |
| x1,5 | V5 | **1** | 3,45% | 12,9% | 165,5 |
| x1,5 | V2+V3+V5 | 0 | 3,45% | 12,0% | 165,5 |

**Correlazione dei profitti Dow fra varianti (settimanale/mensile):** g-V3 0,99/0,99 (stesso set in pratica); V2-V5 0,94/0,93; g con V2 o V5 0,59/0,66. Le 4 serie sono **due famiglie** (g=V3, V2=V5), non 4 strategie.

**Lettura:** il Dow nostro NON accelera (225 giorni contro 220, +2-3%) ne' riduce il giorno peggiore (2,30 contro 2,38). Cambia il DD: V2/V5 lo alzano (8,7-8,8% contro 7,4%) e a x1,5 fanno 1 fallita su 90; V3 e quasi identico al `g`; V2+V3+V5 a un terzo ciascuno e il compromesso (0 fallite, DD 8,2% / 12,0%). **Il valore del Dow nostro e di unicita (set diversi dall'originale di Wim, magic/commento propri), non di prestazione.** Previsioni: P1 giusta, P2 giusta, P3 giusta. Limiti: Dow solo da 09/2024, H con 26% tick, una finestra con oro in rialzo, set non provati su FTMO (`US30.cash`, hard SL, tick size aperti). Nessun consiglio su taglie.
