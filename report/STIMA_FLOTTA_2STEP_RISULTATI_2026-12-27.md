# Stima dei tempi della flotta caricata su una 2-Step (risultati)

Data: 27/12/2026. Criteri e previsioni scritti prima: `STIMA_FLOTTA_2STEP_CRITERI_2026-12-27.md`. Script `backtest_runner/simulatore/stima_flotta_2step.py`, dati `STIMA_FLOTTA_2STEP_DATI_2026-12-27.csv` (regola dei criteri) e `STIMA_FLOTTA_2STEP_LOCKDOWN_DATI_2026-12-27.csv` (sensibilita aggiunta DOPO aver visto i risultati, dichiarata sotto).

## Risultati, variante "caricata" (giorni di calendario, mediane)
| Finestra | Slippage | Partenze | Complete | Fallite | Non finite | Fase 1 | Due fasi |
|---|---|---|---|---|---|---|---|
| Rialzo (12 gambe) | A tester | 13 | 13 | 0 | 0 | 37 | 73 |
| Rialzo | B medio | 13 | 13 | 0 | 0 | 62 | 108 |
| Rialzo | C stress | 13 | 12 | 1 | 0 | 111 | 158 |
| Calo (10 gambe) | A | 6 | 2 | 4 | 0 | 107 | 160 |
| Calo | B | 6 | 0 | 6 | 0 | - | - |
| Calo | C | 6 | 0 | 6 | 0 | - | - |

Variante "base" (tutti i profili a 1,0): rialzo A 39 / 73, B 73 / 108, C 108 / 164 (13/13 complete); calo A 1/6 complete (125 / 168), B e C 0/6.

## Letture
- **Rialzo (ott 2024 - ott 2026):** con slippage medio misurato la flotta passa le due fasi in circa 108 giorni mediani (3,5 mesi), contro i 1.364 giorni (3,7 anni) della sola coppia Artu + EmilyXau senza slippage. Con stress 158 giorni, una partenza su 13 fallisce per perdita totale (fase 2, -8,96% di fase).
- **Calo (ott 2021 - dic 2022, senza LoryDaq e NasLory, che li' non hanno serie):** con slippage nullo 2 partenze su 6 completano; **tutte le fallite del calo sono lo stesso giorno, 06/04/2022**, con minimo flottante di -4,9% (A) o -5,2% (B) contro una chiusura di -3,5% / -3,9%. Con la regola dei criteri (stop definitivo al -4,7% giornaliero) e conto fallito; con un guardiano che chiude tutto a -4,7% e ferma il giorno (sensibilita aggiunta dopo): A 6/6 complete in 139 giorni, B 0/6 (4 fallite per perdita totale, 2 non finite), C 0/6. Con slippage medio nel calo la flotta non rende: rendimento di finestra -1,4% / +0,8% (caricata / base).
- **Il nodo e il regime e lo slippage dell'oro:** nel rialzo i tempi sono corti con tutti e tre gli scenari; nel calo con slippage B la flotta non arriva al +10%. Il guadagno dei 3-6 mesi del documento ricevuto e ottenibile solo in finestre favorevoli.
- Caricata contro base: rialzo B Fase 1 62 contro 73 giorni (le due fasi 108 uguali); in C l'unica fallita e della variante caricata.

## Previsioni
- P1 (rialzo B, Fase 1 sotto 120 giorni): giusta (62).
- P2 (rialzo B, due fasi sotto 240): giusta (108).
- P3 (calo B, meno del 50% completa): giusta (0/6).
- P4 (rialzo C, almeno il 25% fallisce): sbagliata (1/13 = 8%).
- P5 (rialzo B, meno di un quinto dei 1.364 giorni della coppia): giusta (108 contro 273).
- P6 (caricata piu veloce ma piu fallite in C): giusta ma marginale (Fase 1 -11 giorni, 1 fallita contro 0).
Esito 5 giuste, 1 sbagliata.

## Limiti
Una finestra col rialzo (13 partenze, 2024-26) e una in calo (6 partenze, 2021-22 con 10 gambe); GoldichiClau e ClauBigben assenti; DowMax e profili di alcune gambe assunti; scalatura lineare dei lotti; flottante a 1 minuto (gambe oro e USDJPY meno affidabili nel calo); set di terzi in campione; nessun filtro notizie; partenze mensili sovrapposte; nessuna Fase 2 verificata con regole di consistenza (la 2-Step non ne ha). Nessun consiglio su taglie.
