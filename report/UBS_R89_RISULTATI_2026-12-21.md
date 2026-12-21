# UBS R89 - EURUSD_i, secondo giro (21/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR89_20261221_1700` (22/22 passate valide, qualita 99-100%). Parser `backtest_pipeline/ubs_r89_parse.py`, dati `UBS_NOTTE/RISULTATI_R89_2026-12-21.csv`. Criteri e previsioni scritti prima: `UBS_R89_CRITERI_2026-12-21.md`.

## Controllo e varianti
Controllo a tick C0T riproduce R88: 39 op, PF 2,10, +1.048 (cancello ok). Controlli A e B = R88 (A 1,26 / 195 op, B 1,83 / 155 op).

| Variante | A 2013-19 | B 2020-26 | T tick 2025-26 | ingressi comuni (T, 5 min) | utilizzabile |
|---|---|---|---|---|---|
| V1 | 1,28 / 217 | 1,33 / 173 | 1,72 / 43 | 91% | si |
| V2 | 0,93 / 321 | 1,18 / 239 | 1,18 / 63 | 62% | no |
| V3 | 1,24 / 216 | 1,20 / 173 | 1,60 / 43 | 91% | si |
| V4 | 0,90 / 320 | 1,05 / 240 | 0,97 / 64 | 61% | no |
| V5 | 1,10 / 200 | 1,68 / 144 | 2,34 / 36 | 94% | no (A 1,10) |
| V6 | 1,30 / 160 | 1,66 / 120 | 1,64 / 33 | 100% | si |

**3 su 6 utilizzabili: famiglia NON promossa** (servono 4). Mediane PF varianti: A 1,17 (ctrl 1,26), B 1,26 (ctrl 1,83), T 1,62 (ctrl 2,10): le varianti peggiorano in tutte e tre le finestre. Le varianti che cambiano il numero di operazioni (V2, V4: +50-65%) perdono l'edge. Ingressi in comune mediana 91%: nessuna variante e unica.

## Venerdi (F: UseTradingTimeZones, KillPending, KillOpen, FridayEnd 20:30)
| | operazioni | PF | DD equity | sabati non festivi con posizione | netto |
|---|---|---|---|---|---|
| FA | 196 (101%) | 1,21 (ctrl 1,26) | 0,70% | 3 | +959 |
| FB | 156 (101%) | 1,59 (ctrl 1,83) | 0,40% | 0 | +1.805 |
| FT | 39 (100%) | 1,39 (ctrl 2,10) | 0,29% | 0 | +251 (ctrl +1.048: -76%) |

Il numero di operazioni non cambia (le posizioni del venerdi vengono chiuse, non evitate); il PF resta >= 1,15 in tutte e tre le finestre, ma a tick il netto cala del 76%: il guadagno del set dipendeva dalle posizioni tenute nel weekend. 3 sabati non festivi in FA (il calendario festivi del parser e approssimato; i sabati vanno guardati a mano).

## Previsioni
P1 giusta (riproduce), P2 giusta (3/6 < 4; 40%), P3 giusta (A 1,17 < 1,26), P4 giusta (T 1,62 < 2,10), P5 sbagliata (>= 80% operazioni: successe, previsto 25%), P6 sbagliata (PF >= 1,15 ovunque: successe, previsto 40%), P7 sbagliata (FA 3 sabati > 2), P8 giusta (91%). **5/8.**

## Lettura e limiti
EURUSD_i non e promosso: famiglia 3/6, con la chiusura del venerdi il netto a tick crolla (+251 su 100k a 0,1 lotti = circa 0,25% in 23 mesi). Valore assoluto minuscolo, 39 operazioni a tick, set di terzi in campione, nessuna correlazione misurata. Nessuna riga nuova; nessun set PROP/MEDIO/ALTO. Contatore prove campagna +22.
