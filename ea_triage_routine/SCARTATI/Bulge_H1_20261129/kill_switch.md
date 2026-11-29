# Kill-Switch (STEP 2): SCARTA

nessuna leva porta il PF OOS a >= 1.05 con almeno 100 trade OOS; movimento lordo medio (-0.004R) inferiore ai costi (0.027R)

Baseline PF 0.93 (OOS 0.91). Leve testate: 4 (scelte su IS fino al 2018-02-08, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 11894 | 0.95 | 7943 | 0.93 | no |
| solo Short [NON scelta su IS: solo informativa] | 11790 | 0.92 | 7847 | 0.89 | no |
| togliere ore [16, 17, 18, 19] (server, scelta su IS) | 16056 | 0.96 | 10468 | 0.91 | no |
| solo simboli con PF IS>=1: ['EURUSD', 'USDCHF'] | 4606 | 1.05 | 3104 | 0.90 | no |

Nota: con 4 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
