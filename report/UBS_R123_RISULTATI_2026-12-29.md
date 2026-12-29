# UBS R123 - RISULTATO: DaxZoe (DAX_a MEDIO), leve una alla volta (29/12/2026)

**Zip:** `ANNO_ORO_GRADINI_UBSR123_20261229_0033` (42/42 passate valide; qualita storico 89%). Parser `backtest_pipeline/ubs_r123_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R123_2026-12-29.csv`. Criteri e previsioni scritti prima: `UBS_R123_CRITERI_2026-12-28.md`. Finestra `DAXD_T` 1 minuto 2019-2025 (NON contiene il 2026, il periodo debole), versione A/B scelta per stagione USA.

## Cancello 0 - controlli
C0 per stagione: **622 operazioni, PF 1,312, netto +19.804** = R122 M L (622 / 1,31): **riprodotti, passa.** (Report singoli: C0A 743 op PF 1,30; C0B 480 op PF 1,10.) PF 2019-22 1,29 / 2023-25 1,35, 6 anni su 7 con PF > 1.

## Leve (PF L per stagione; controllo 1,312; candidata = PF >= 1,41 con >= 70% operazioni, nessuna meta peggiora > 0,05, >= 6 anni positivi)
| Leva | Operazioni | PF | dPF | PF 19-22 / 23-25 | Netto rispetto al controllo |
|---|---|---|---|---|---|
| countback 10 / 14 | 597 / 650 | 1,320 / 1,298 | +0,008 / -0,014 | 1,29-1,36 / 1,30 | 98% / 100% |
| MinDist_to_HL 2920 / 4380 | 755 / 512 | 1,297 / 1,264 | -0,015 / -0,048 | | 118% / 72% |
| UpDiff 560 / 840 | 626 / 613 | 1,335 / 1,343 | +0,023 / +0,030 | | 107% / 106% |
| DownDiff 800 / 1200 | 626 / 612 | 1,300 / 1,327 | -0,012 / +0,015 | | 97% / 102% |
| Exit_stop 20000 / 30000 | 622 / 622 | 1,336 / 1,297 | +0,024 / -0,016 | | 106% / 96% |
| Exit_limit 16000 / 24000 | 622 / 622 | 1,289 / 1,326 | -0,023 / +0,013 | | 93% / 104% |
| TrailSL_size 6400 / 9600 | 626 / 615 | **1,205** / 1,301 | **-0,107** / -0,011 | 1,11 / 1,33 (meta peggiore) | 59% / 108% |
| TrailSL_Start 800 / 1200 | 622 / 622 | 1,317 / **1,350** | +0,005 / **+0,037** | | 100% / 110% |
| TrailTP_size 12000 / 18000 | 623 / 622 | 1,299 / 1,326 | -0,013 / +0,014 | | 93% / 104% |
| Fine finestra -30 min | **184** | 1,183 | -0,130 | 1,09 / 1,34 | 18% |
| Fine finestra +30 min | 827 | 1,147 | -0,165 | 1,12 / 1,20 | 67% |

**0 leve su 20 candidate.** La migliore (TrailSL_Start 1200) sale di 0,037, sotto il +0,10 richiesto e dentro il rumore; 11 leve su 20 sono inerti (|dPF| < 0,02). L'unica che cambia davvero il quadro e la fine finestra: toglierla a 09:00 lascia 184 operazioni, spostarla a 10:00 ne aggiunge 205 ma abbassa PF e netto (i profitti non stanno negli ingressi tardivi). **Nessuna leva va a R124.**

## Previsioni (giuste 7 su 9)
P1 controlli riprodotti 85%: giusta. P2 almeno 1 candidata 30%: giusta (0). P3 almeno 3 candidate 6%: giusta. P4 nessuna leva di struttura candidata 65%: giusta. **P5 almeno 5 inerti 20%: sbagliata (11).** **P6 almeno una leva +0,05 70%: sbagliata (max +0,037).** P7 fine +30 migliora 35%: giusta (-0,165). P8 almeno 4 leve peggiori di 0,10 25%: giusta (3). P9 non coerente 35%: giusta (nessuna).

## Lettura
DaxZoe e **un plateau piatto sul 2019-2025**: nessun parametro lo migliora in modo distinguibile dal caso, ne in struttura ne in uscita. Non c'e una versione "migliorata" da adottare; resta il limite noto (2026 PF 0,62 su 78 operazioni, dal 2025-10 PF 0,73, R122), che questa finestra non vede. Regola "si puo migliorare?" applicata: risposta **no**. La categoria B resta decisione di Claudio. Contatore prove DaxZoe: R75 4, R121 6, R122 18, R123 42.
Limiti: finestra senza il 2026, feed Dukascopy con spread fisso, 1 minuto non tick, una sola finestra, set di Wim. Nessun consiglio su taglie.
