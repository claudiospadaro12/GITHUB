# Kill-Switch (STEP 2): SCARTA

nessuna leva porta il PF OOS a >= 1.05 con almeno 100 trade OOS; movimento lordo medio (+0.011R) inferiore ai costi (0.012R)

Baseline PF 1.00 (OOS 0.87). Leve testate: 4 (scelte su IS fino al 2017-12-04, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 511 | 1.11 | 340 | 0.87 | no |
| solo Short [NON scelta su IS: solo informativa] | 0 | nan | 0 | nan | no |
| togliere ore [1] (server, scelta su IS) | 511 | 1.11 | 340 | 0.87 | no |
| solo simboli con PF IS>=1: ['Dow30', 'DAX', 'CAC40', 'Nasdaq100', 'Nikkei225'] | 418 | 1.13 | 297 | 0.99 | no |

Nota: con 4 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
