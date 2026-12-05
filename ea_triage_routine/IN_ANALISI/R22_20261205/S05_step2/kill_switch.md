# Kill-Switch (STEP 2): BASELINE_OK

PF IS 1.35 >= 1.25 e PF OOS 1.41 >= 1.15 con 448 trade: l'EA non ha bisogno di recupero. Va al verdetto (plateau, anni positivi, DD prop), non si ottimizza.

Baseline PF 1.37 (OOS 1.41). Leve testate: 5 (scelte su IS fino al 2021-08-27, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long [NON scelta su IS: solo informativa] | 121 | 1.22 | 104 | 1.30 | no |
| solo Short | 148 | 1.47 | 75 | 1.59 | no |
| solo segmento W1 [NON scelta su IS: solo informativa] | 226 | 1.19 | 0 | nan | no |
| solo segmento W2 | 43 | 2.45 | 179 | 1.41 | no |
| togliere ore [0, 1, 2, 23] (server, scelta su IS) | 164 | 1.58 | 115 | 1.55 | SI |

Nota: con 5 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
