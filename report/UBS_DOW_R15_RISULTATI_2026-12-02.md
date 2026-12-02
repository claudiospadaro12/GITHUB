# UBS R15 — Dow b / c / a su storia lunga (2020-2026, US30F_T, 1 minuto) — 02/12/2026

Zip: `ANNO_ORO_GRADINI_UBSR15_20261202_1133` — 24/24 passate valide (21 su `US30F_T`, 3 controlli sul clone BCM `U30USD_T` 2025-01..2026-11).
Criteri e previsioni scritti prima: `UBS_DOW_R15_CRITERI_2026-12-02.md`. Dati grezzi parsati: `UBS_NOTTE/RISULTATI_R15_2026-12-02.csv` (se presente) / tabella sotto.

## Risultati (pool 2020-2026, 1 minuto, 0,1 lotti)
| Set | PF pool | Operazioni | Netto | PF 2020-24 (op) | Anni PF>1 | Controllo BCM 1 min 2025-26 | Tick (CT4) | Fattore 1min/tick |
|---|---|---|---|---|---|---|---|---|
| b | 3,28 | 194 | +472 | 1,91 (118) | 6/7 | 12,22 (74 op) | 1,90 (73 op) | **6,43** |
| c | 1,56 | 341 | +428 | 1,49 (225) | 5/7 | 1,58 (111 op) | 1,18 (110 op) | 1,34 |
| a | 1,46 | 280 | +714 | 1,18 (180) | 5/7 | 1,71 (95 op) | 1,60 (94 op) | 1,07 |

PF per anno 2020..2026 — b: 0,79 / 53,5 / 1,06 / 8,41 / 60,3 / 27,4 / 9,32 (17/9/39/26/27/40/36 op); c: 332 (15 op) / 1,01 / 1,31 / 0,96 / 2,25 / 4,06 / 0,97; a: 0,76 / 0,92 / 1,06 / 1,82 / 1,36 / 2,05 / 1,96.

## Cancelli (scritti prima)
Formalmente **b, c, a passano tutti** (PF pool >= 1,15 con >= 150 op; PF 2020-24 >= 1,15; >= 5/7 anni PF>1).

## Previsioni
P1 (b passa) giusta; P2 (a passa) giusta; **P3 (c fallisce) SBAGLIATA**; **P4 (fattori 0,8-1,2 per tutti) SBAGLIATA** (b 6,43, c 1,34); P5 (>= 2 set con PF 2020-24 >= 1,5) SBAGLIATA di poco (solo b 1,91; c 1,49).

## Letture oneste
- **b**: PF gonfiato. Pochissime operazioni per anno e profitto concentrato (PF 53 e 60 su 9 e 27 op); il controllo a 1 minuto da 12,2 contro 1,90 a tick: il modello a 1 minuto non e' affidabile per questo set (stop stretti dentro la barra). Il PF vero e' molto piu' basso (a tick 1,90 su 73 op, hold-out R13 senza dati sufficienti). Non prendere 3,28 come aspettativa.
- **c**: PF 2020 = 332 su 15 op e' un artefatto (quasi nessuna perdita); senza il 2020 il pool e' ~1,4; anni sotto 1 nel 2023 e 2026; a tick 1,18 (debole). Fattore 1,34: il 1 minuto gonfia.
- **a**: il piu' coerente (fattore 1,07, PF per anno 1,06-2,05 dal 2022), ma PF 2020-24 solo 1,18 e 2020-21 sotto 1: edge debole in tutta la finestra, buono solo nell'ultimo triennio.
- **Replica, non fuori campione**: i set sono di Wim, costruiti sul 2020-2023 (PF dichiarati nel pacchetto a 2,24 / b 1,43 / c 1,53): questi numeri riproducono il periodo di costruzione. Nessun feed indipendente oltre BCM 2024-26 e FTMO 2020-26 (stesso mercato).
- Spread 1,80 punti riempito nel 2020-21 (dati FTMO a spread 0): il 2020 (poche operazioni) e' il meno affidabile.
- Aperti: simbolo FTMO `US30.cash`, hard SL = 0 nei set, swap del clone, licenza .ex5 sul terminale FTMO, DD flottante.

## Prossimo passo proposto (NON lanciato, decide Claudio)
Varianti NOSTRE +-20% (stile R13, magic/commento propri) solo per i set che meritano: **a** (piu' coerente) e **c** (con cautela, tick 1,18); **b** solo se Claudio vuole, perche' il modello a 1 minuto non lo misura bene (servirebbero passate a tick sul clone BCM 2025-26, senza storia lunga). Le varianti andrebbero validate a 1 minuto 2020-26 su `US30F_T` + tick 2025-26 con fattore per set.
