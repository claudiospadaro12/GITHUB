# GoldichiClau: quando alzare lo stop in pari o sopra l'ingresso — griglia fine, criteri e previsioni (24/12/2026)

**Scritti PRIMA di eseguire.** Seguito di `ICHIMOKU_BE_RISULTATI_2026-12-24.md` (4 livelli di BE a stop = ingresso, 0/6 passano). Richiesta di Claudio: "test per capire quando lo stop puo andare in pari o leggermente sopra il prezzo di ingresso".

## Griglia (32 celle, nessun'altra)
- Livello di attivazione k (in R, dove 1R = 1,5 ATR = distanza dello stop iniziale): 0,75 / 1,0 / 1,25 / 1,5 / 1,75 / 2,0 / 2,5 / 3,0.
- Posizione del nuovo stop sopra l'ingresso, in R: 0 (in pari) / +0,10 / +0,25 / +0,50 (con 1R ~ 20 USD: +2 / +5 / +10 USD).
- Stessa replica di `ichimoku_be.py` (oro H1 FTMO 2004-26, uscita sul cross opposto, costo 0,35 USD + swap 5,5%), nuovo stop valido dalla barra successiva a quella che attiva la regola. Scenario principale senza slippage; secondo scenario con 0,3 USD/oz sugli stop.

## Cancelli (scritti prima; IS 2004-14, OOS 2015-22, hold-out 2023-26 solo riportato)
- **Cancello A (come prima, rigoroso):** PF IS e PF OOS >= base + 0,05; R netto >= 85% della base; DD in R <= base; anni positivi >= base; n >= 90%.
- **Cancello B (rischio-corretto, per chi accetta di perdere un po' di guadagno per ridurre il DD):** rapporto R netto / DD in R >= 1,10x quello della base sia in IS sia in OOS (calcolato per periodo), R netto totale >= 75% della base, PF IS e PF OOS >= base − 0,05, n >= 90%, anni positivi >= base − 5 punti.
- **Adozione solo se** la cella passa A o B e **almeno 3 delle sue 4 celle vicine** (k precedente/successivo, offset precedente/successivo) passano lo stesso cancello; la zona di plateau, non il massimo. Mai scelta sull'hold-out. Contatore prove Ichimoku 18 -> 50.
- Un cambio ai set vivi richiede un EA modificato, prova nel tester, conto piatto e conferma di Claudio.

## Previsioni
- P1 (85%): 0 celle su 32 passano il cancello A.
- P2 (45%): almeno 1 cella passa il cancello B.
- P3 (65%): il miglior rapporto R/DD (IS+OOS) si ottiene con k >= 1,5.
- P4 (70%): alzare l'offset sopra l'ingresso riduce il R netto in modo monotono (a parita di k).
- P5 (70%): con slippage almeno meta delle celle che passavano B cadono.
- P6 (60%): nessuna cella supera il R netto della base (BE costa sempre guadagno).

Limiti: replica Python, H1, ordine intrabarra ignoto, 32 celle (rischio di falsi positivi: per questo il plateau), nessun controllo con ingressi casuali, un solo mercato.
