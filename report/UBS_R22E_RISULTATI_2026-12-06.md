# UBS R22e - hangsan_JPYc (USDJPY D1): replica indipendente del plateau, RISULTATO (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR22E_20261206_1237`, 25/25 passate valide (qualita 99-100%, tick reali nelle T). Parser `backtest_pipeline/ubs_r22e_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R22E_2026-12-06.csv`. Cancelli e soglie identici a R22d, scritti prima (`UBS_R22E_CRITERI_2026-12-06.md`).

| variante | W1 2013-19 PF/op | W2 2020-26 PF/op | T tick 2025-26 PF/op | H 2005-12 PF/op | esito |
|---|---|---|---|---|---|
| N1 | 2,25 / 160 | 1,64 / 155 | 1,47 / 42 | 1,35 / 213 | cade solo sul tick relativo (< 1,66) |
| N2 | 1,98 / 157 | 1,86 / 156 | 1,42 / 41 | 1,42 / 211 | cade solo sul tick relativo |
| **N3** | 1,75 / 131 | 1,68 / 137 | 1,75 / 37 | 1,23 / 181 | **utilizzabile** |
| **N4** | 2,13 / 129 | 1,65 / 143 | 1,68 / 37 | 1,40 / 164 | **utilizzabile** |
| **N5** | 1,95 / 138 | 1,80 / 144 | 1,84 / 39 | 1,25 / 184 | **utilizzabile** |
| N6 | 2,23 / 118 | 2,01 / 124 | 1,36 / 33 | 1,42 / 161 | cade solo sul tick relativo |
| D5H (V5 di R22d, hold-out) | | | | 1,52 / 185 | completa R22d, non entra nel verdetto |

**Verdetto pre-registrato: 3/6 utilizzabili = famiglia NON promossa (servono 4).** Come R22d (3/6). Nessun terzo giro con soglie cambiate (regola scritta prima).

## Letture (non cambiano il verdetto)
- 12 varianti nostre in due giri indipendenti: 6 utilizzabili col cancello relativo. Con la sola soglia assoluta del tick (PF >= 1,15, >= 15 op) R22e sarebbe 6/6 e R22d 5/6: il cancello relativo (0,75 x 2,21 = 1,66) pesa su un controllo con 35 operazioni, rumoroso. Dichiarato, non applicato.
- Il vantaggio e' presente in TUTTE le 24 passate: W1 1,75-2,25, W2 1,64-2,01, H 1,23-1,42 (tutti >= 1,20), T 1,36-1,84 (tutti > 1,15). Nessuna variante sotto 1,0 in nessun blocco. Plateau reale in senso largo, ma il cancello scritto e' un altro.
- PF mediani: W1 1,97, W2 1,72, T 1,58, H 1,40: **decadimento regolare verso il presente** (2005-12 piu debole del 2013-26, come in R22d).
- Previsioni: P1 (>= 4/6) sbagliata (3/6); P2 giusta (3 varianti cadono solo per il tick relativo); P3 giusta (H tutte >= 1,20, minimo 1,23); P4 giusta (W2 mediana 1,72 < 2,13); P5 giusta (D5H 1,52). **4 su 5.**
- Limiti: set community con periodo di costruzione ignoto (non e' fuori campione); D1 con weekend (non Friday-safe per FTMO Standard); le varianti sono molto correlate fra loro (0,79-0,88, un solo edge); 33-42 operazioni nel tick.

## Stato
hangsan_JPYc resta: STEP 4 SALVATO con plateau (R22d) e controllo casuale rango 100%, ma famiglia R22d + R22e NON promossa dai cancelli scritti (3/6 + 3/6). Come per le categorie B: eventuale ingresso in osservazione = decisione di Claudio, non una promozione; richiederebbe guardia del venerdi per Standard (oppure uso solo in Challenge/Verification, dove il weekend e' ammesso).
