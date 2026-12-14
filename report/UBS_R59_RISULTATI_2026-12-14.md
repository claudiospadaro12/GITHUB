# UBS R59 - LoryXau: si puo migliorare? RISULTATO (14/12/2026)

**Zip:** `ANNO_ORO_GRADINI_UBSR59_20261214_1042` (738 file, 42 report). Parser `backtest_pipeline/ubs_r59_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R59_2026-12-14.csv`. Criteri e previsioni scritti prima: `UBS_R59_CRITERI_2026-12-14.md`.

## Cancello 0: controlli riprodotti
C0A 368 op PF 1,13 e C0B 819 op PF 1,95 = R58 al centesimo (stesso set MEDIO, 1 minuto, 80.000). **42/42 passate valide**, qualita storico 98%.

## Esito: 0 leve candidate su 20
Cancello 1 (A >= 1,23 con >= 258 op **e** B >= 1,85 con >= 574 op): **nessuna.** Il PF migliore in A e 1,15 (L06, L12, L16, L17, L18), cioe +0,02: sotto il cancello di 0,08 e dentro il rumore (368 operazioni).

| Leva | A 2013-15 (PF, dPF, op) | B 2020-26 (PF, dPF, op) |
|---|---|---|
| Controllo | 1,13 / 368 | 1,95 / 819 |
| L -20% / +20% | 1,14 (+0,01, 407) / 1,08 (-0,05, 328) | 1,92 (-0,03) / 2,02 (+0,07) |
| R -20% / +20% | 1,05 (-0,08, 453) / 1,10 (-0,03, 308) | 1,78 (-0,17) / 2,05 (+0,10) |
| countback -20% / +20% | 1,05 (-0,08) / 1,15 (+0,02) | 1,96 (+0,01) / 1,93 (-0,02) |
| MinDist -20% / +20% | 1,13 (0) / 1,13 (0) | 1,88 (-0,07) / 1,95 (0) |
| UpDiff -20% / +20% | 1,14 (+0,01) / 1,10 (-0,03) | 1,94 (-0,01) / 1,82 (-0,13) |
| DownDiff -20% / +20% | 1,07 (-0,06) / 1,15 (+0,02) | 1,89 (-0,06) / 2,00 (+0,05) |
| Exit_stop -20% / +20% | 1,13 / 1,14 (inerte) | 1,95 / 1,95 (inerte) |
| Exit_limit -20% / +20% | 1,14 (+0,01) / 1,15 (+0,02) | 1,91 (-0,04) / 1,93 (-0,02) |
| TrailSL_size -20% / +20% | 1,15 (+0,02) / 1,15 (+0,02) | 1,97 (+0,02) / 1,93 (-0,02) |
| TrailSL_Start -20% / +20% | 1,13 / 1,13 (inerte) | 1,95 / 1,95 (inerte) |

Letture:
- **Nessuna leva sposta il PF del 2013-15:** il massimo e +0,02, il minimo -0,08 (R -20% e countback -20%, che aggiungono operazioni e peggiorano). La debolezza di LoryXau in un regime di oro in calo non e un problema di parametro ma di strategia.
- 6 leve inerti su 20 (Exit_stop, TrailSL_Start, MinDist +20%, UpDiff -20%): parametri quasi non vincolanti, coerente con R35/R57.
- Scambio fra periodi: nessuna leva migliora A e peggiora B oltre 0,10; le due peggiori per B (R -20% -0,17, UpDiff +20% -0,13) peggiorano anche A o la lasciano uguale. R +20% migliora B (+0,10) e peggiora A (-0,03): e il tipo di "miglioramento" da non cercare.
- DD in A invariato (4,8% su 80.000) salvo R -20% (8,1%).
- Weekend: 1 solo residuo per passata in B = 31/12/2020 (festivo, copre FestiviGuard); 0 in A.

## Previsioni (5/7 giuste)
P1 almeno 1 candidata (50%): **SBAGLIATA** (0). P2 almeno 3 candidate (15%): giusta. P3 controlli riprodotti (90%): giusta. P4 almeno 4 leve peggiorano A di > 0,10 (35%): giusta (0). P5 nessuna leva di struttura candidata (55%): giusta (0 candidate in tutto). P6 scambio fra periodi (40%): giusta (non avvenuto). P7 almeno 5 inerti (25%): **SBAGLIATA** (6).

## Verdetto
**LoryXau NON migliorabile con una leva alla volta** (regola fissa del 02/12 applicata, un giro, soglie invariate). Resta quello di R58: PF 2013-15 1,13 < 1,15, quindi non promosso dalle regole scritte; i set `LoryXau` restano come sono (magic 993011-13) e il loro uso e una decisione di Claudio (categoria B in osservazione, con questo limite). Nessuna R60 (nessuna leva candidata), nessuna combinazione di leve. Contatore prove G50561/LoryXau: 38 (R57) + 20 = 58.

Limiti: screening su 3 anni di oro in calo (368 operazioni), 1 minuto, set di terzi, un mercato; 20 leve non indipendenti. Nessun consiglio su taglie.
