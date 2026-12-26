# P19 petrolio (USOIL H1): triage STEP 1+2 — RISULTATI (26/12/2026)

**A cosa si riferisce:** il triage "si puo migliorare?" (regola fissa) sul candidato debole P19 dopo R109/R110. Criteri e previsioni scritti prima in `P19_TRIAGE_CRITERI_2026-12-26.md`; soglie invariate.

## Esito: STEP 2 = SCARTA per campione (come previsto)
- **C19 (1 minuto, 115 op):** baseline PF 1,96 (IS 1,73 su 69 op / OOS 2,24 su 46 op), win 74%, lordo +0,284R, costo 0,024R (8,5% del lordo). 3 leve: solo Short (informativa, scelta IS: PF OOS 1,57, 24 op), togliere ore 17-19 server (IS 2,53 / OOS 2,11 su 44 op), solo Long (non scelta sull'IS). **Nessuna leva ha >= 100 trade OOS: il cancello non e raggiungibile con 46 trade OOS.**
- **T19 (tick, 105 op):** baseline PF 1,57 (OOS 2,15 su 42 op circa), leve: togliere ore 1-4 (OOS 1,94 su 39 op), solo Short (IS 0,95). Stesso esito.
- STEP 1: nessuna ora tossica (PF < 0,8 con >= 30 op), nessuna inversione sospetta; long 2,25 / short 1,77 su C19 (i due lati reggono, ma 53 e 62 op).
- Il taglio IS/OOS (24/02/2026 e 18/03/2026) mette l'OOS interamente nel 2026, l'anno che domina il netto (R109: 79-83%): l'OOS piu alto dell'IS (2,24 contro 1,73) dice che il vantaggio e concentrato nel 2026, non che migliori.

## Lettura
Il PF non e il problema (baseline gia sopra soglia): il problema e il campione (115 op in 34 mesi, 14 mesi di storico effettivo) e la concentrazione in un anno. Nessuna leva da adottare; il triage non puo certificare altro. **Previsioni 4/5** (P5 sbagliata: costi 8,5% del lordo, non < 5%). Contatore leve: 3 per serie (6 in tutto). P19 resta candidato debole, nessun PROP/MEDIO/ALTO; per cambiare serve un secondo periodo/feed del petrolio (BCM solo dal 2024-09), non altre leve.

File: `ea_triage_routine/adapters/wim_p19_trades.py`, `ea_triage_routine/SCARTATI/P19_petrolio_R109_20261226/`.
