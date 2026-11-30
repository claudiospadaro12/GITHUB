# Short di GoldenZoe V2 asimmetrico: risultati (30/11/2026)

Criteri scritti prima: `GOLDENZOE_SHORT_V2_CRITERI_2026-11-30.md`. Script `backtest_runner/simulatore/goldenzoe_short_v2.py`; griglia `GOLDENZOE_SHORT_V2_GRIGLIA_2026-11-30.csv`, cluster `GOLDENZOE_SHORT_V2_CLUSTER_2026-11-30.csv`. Oro M1 FTMO 2004-26, barre H4, 72 celle (contatore prove short totale 84).

**Verdetto: 0 celle su 72 passano i cancelli (PF IS >= 1,30 e OOS >= 1,20, anni positivi, stress costi) e 0 cluster validi su 12 famiglie.**

| Uscita | Regime | PF IS (mediana) | PF OOS 2015-22 | Cluster |
|---|---|---|---|---|
| X1 trail 1,5 ATR | R1 / R2 / nessuno | 1,50 / 1,41 / 1,13 | 0,89 / 0,84 / 0,92 | no |
| X2 trail 2,5 ATR | R1 / R2 / nessuno | 1,42 / 1,47 / 0,99 | 0,89 / 0,82 / 0,99 | no |
| X3 TP 2R | R1 / R2 / nessuno | 1,16 / 1,17 / 0,92 | 0,87 / 0,90 / 0,87 | no |
| X4 a tempo 12 barre | R1 / R2 / nessuno | 1,28 / 1,25 / 1,07 | 0,83 / 0,83 / 0,93 | no |

PF IS mediano per uscita: X1 1,41, X2 1,40, X3 1,12, X4 1,14. PF OOS mediano: 0,87-0,89 per tutte. Perdita mediana di PF dall'IS all'OOS: 0,34.

**Previsioni:** P1 (le uscite veloci X3/X4 battono i trail in IS) **SBAGLIATA**: nell'IS i trail vincono (1,40-1,41 contro 1,12-1,14): l'ipotesi "ribassi rapidi, uscite veloci" non e sostenuta dai dati. P2 (perdita >= 0,3 di PF IS->OOS) giusta (0,34). P3 (nessun cluster passa) giusta.

**Nota sull'hold-out:** non l'ho aperto per i criteri (nessun cluster passava). Le colonne PF HO 2023-26 nel CSV sono descrittive e non usate: hanno 8-17 operazioni per cella (es. X1 R1 mediana 1,81) e il periodo 2015-22 resta negativo, quindi non sono una conferma.

**Lettura onesta:** nelle fasi ribassiste 2004-14 (2008, 2011-13) lo short con regime guadagnava; nel 2015-22 perde in tutte le varianti. Un vantaggio che esiste in un periodo e sparisce nell'altro non e sufficiente per un EA da prop.

**Conclusione:** short asimmetrico CHIUSO (84 prove, 0 candidati). GoldenZoe resta solo long. Resta aperto l'upgrade del lato long (gia provato su D1 con 4 interventi: nessun miglioramento comune, `METALLI_MIGLIORAMENTI_E_PORTAFOGLIO_2026-11-28.md`) e le famiglie nuove sull'oro (gap, compressione H4, pullback).
