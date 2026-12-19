# UBS R79 - GinoLeoPro con KillPending=true (19/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR79_20261219_2013`, 8/8 passate valide (qualita 98-100%), parser `backtest_pipeline/ubs_r79_parse.py`. Criteri e previsioni scritti prima: `UBS_R79_CRITERI_2026-12-19.md`.

| job | set | PF | op | netto | DD USD | sabati non festivi con pendenti vivi | fill dopo weekend (tutti / non festivi) |
|---|---|---|---|---|---|---|---|
| MK0A | KP0 2013-15 | 1,86 | 172 | 13.257 | 2.170 | 142 | 40 / 31 |
| MK1A | KP1 2013-15 | 1,88 | 169 | 13.641 | 2.170 | 0 | 5 / 0 |
| MK0B | KP0 2020-26 | 2,09 | 348 | 57.598 | 5.103 | 325 | 98 / 84 |
| MK1B | KP1 2020-26 | 1,89 | 352 | 50.186 | 7.343 | 0 | 7 / 0 |
| MK0T | KP0 tick 2025-26 | 2,43 | 82 | 30.227 | 4.398 | 87 | 27 / 25 |
| MK1T | KP1 tick 2025-26 | 2,39 | 82 | 28.606 | 4.411 | 0 | 0 / 0 |
| RK0B | REALE 0,02 KP0 (1.409) | 2,09 | 348 | 1.858 | 165 | 325 | 98 / 84 |
| RK1B | REALE 0,02 KP1 (1.409) | 1,89 | 352 | 1.619 | 237 | 0 | 7 / 0 |

## Cancelli
- **G0** controllo = R38: PASSA (172/1,86, 348/2,09, 82/2,43).
- **G1** meccanismo: PASSA, con `KillPending=false` il set lascia pendenti nel weekend in tutte le finestre (87-325 sabati non festivi) e dopo il weekend ne scattano 25-84 non festivi.
- **G2** correzione: PASSA, con `true` 0 sabati non festivi con pendenti (solo festivi: i 5-7 fill residui sono tutti festivi).
- **G3** posizioni a cavallo: PASSA (0 non festive; 1 festiva 01/01/2022).
- **G4** nessun danno: **FALLISCE sulla finestra B (e RK1B)**: PF 2,09 -> 1,89 (-0,20, soglia -0,10), DD 1,44x (soglia 1,15x), netto 87% (passa). A e T passano (PF +0,02 / -0,04, DD 1,00x, netto 103% / 95%).

**Esito: correzione CONFERMATA (G0-G3), ma NON senza costo:** nel 2020-26 la cancellazione del venerdi toglie circa il 12% del netto e alza il DD da 5.103 a 7.343 USD (su 1.409: 165 -> 237). Nel 2013-15 e nel tick 2025-26 il costo e nullo o piccolo (-5%). Causa non indagata (i fill dopo il weekend erano 98 su 348 operazioni nel 2020-26: l'ingresso del lunedi su pendenti vecchi faceva parte del guadagno). Decide Claudio se accettare il costo.

## Previsioni: 6/7
P1 giusta, P2 giusta, P3 giusta, P4 giusta, P5 giusta (45%: PF -0,20 in B, quindi non entro +-0,10), P6 sbagliata (50%: netto 87% in B, non >= 90%), P7 giusta.

Limiti: 1 minuto (non tick) per A e B, un solo set, oro in rialzo nel 2020-26, il tester non conosce i gap reali del lunedi (che e il rischio che la correzione evita). Contatore prove +8.
