# UBS R81 - ritardo di esecuzione del tester su GoldenEmily MEDIO_F e StefyGold MEDIO (19/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR81_20261219_1924`, 10/10 passate valide, tick reali 2025-01..2026-11-13, XAUUSD H1, deposito 80.000. Parser `backtest_pipeline/ubs_r81_parse.py`. Criteri e previsioni: `UBS_R81_CRITERI_2026-12-19.md`.

| Job | ExecutionMode | Emily op | PF | Netto | DD eq % | Slippage ingresso medio / mediana / max (USD/oz) |
|---|---|---|---|---|---|---|
| E0 | 0 | 175 | 2,65 | 15.780 | 2,16 | 0,539 / 0,09 / 13,15 |
| E50 | 50 ms | 175 | 2,65 | 15.780 | 2,16 | uguale |
| E250 | 250 ms | 175 | 2,65 | 15.780 | 2,16 | uguale |
| E1000 | 1000 ms | 175 | 2,52 | 15.283 | 2,16 | uguale |
| ER | casuale | 175 | 2,52 | 15.300 | 2,16 | uguale |

| Job | Stefy op | PF | Netto | DD eq % | Slippage medio / mediana / max |
|---|---|---|---|---|---|
| S0 | 202 | 2,53 | 22.953 | 2,26 | 0,500 / 0,08 / 12,83 |
| S50 | 202 | 2,55 | 23.162 | 2,26 | uguale |
| S250 | 202 | 2,54 | 22.954 | 1,99 | uguale |
| S1000 | 201 | 2,40 | 21.943 | 2,28 | 0,502 / 0,08 / 12,83 |
| SR | 201 | 2,29 | 21.498 | 2,60 | 0,502 / 0,08 / 12,83 |

Controllo C1: riprodotto (Emily 175 op PF 2,65 contro 2,67; Stefy 202 op PF 2,53 contro 2,56).

## Lettura
- **Il ritardo del tester NON riproduce lo slippage reale.** Lo slippage d'ingresso resta identico (media 0,50-0,54, mediana 0,08-0,09 USD/oz) a qualunque ritardo: il tester ritarda l'esecuzione ma riempie lo stop vicino al prezzo dell'ordine; nel reale la media e 2,47 e la mediana 1,7.
- Il PF scende poco (Emily 2,65 -> 2,52 a 1000 ms, -5%; Stefy 2,53 -> 2,40 / 2,29 casuale, -5/-9%): nella fascia 'compatibile col reale' (Emily 1,00-1,35, Stefy 1,00-1,30) nessuna passata arriva.
- La differenza fra tester e reale NON e quindi spiegabile dal solo ritardo: contano lo spread/liquidita degli spike (16/12 3 fill nello stesso spike, 09/12 +7,94 USD/oz), non simulati. La stima con slippage sottratto (Emily 1,27, Stefy 1,25 a tick, `SLIPPAGE_PF_RISULTATI_2026-12-19.md`) resta la lettura piu prudente; il ritardo del tester non e un modo per stimarlo.

## Previsioni: 4/7
P1 giusta, P2 giusta (nessun calo a 50 ms), P3 sbagliata (Emily a 1000 ms 2,52, non < 1,35), P4 sbagliata (Stefy 2,40), P5 sbagliata (casuale: Emily = 1000 ms, Stefy sotto 1000 ms), P6 giusta (massimo +1%), P7 giusta (nessun PF < 1,00).

Limiti: 175-202 operazioni, una finestra (oro in rialzo), una sola ripetizione per ritardo, il casuale non e ripetuto. Nessun set modificato.
