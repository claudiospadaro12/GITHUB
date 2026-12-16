# UBS R70 - trailing TP di GoldenEmily MEDIO_F (risultati, 16/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR70_20261216_1406`, parser `backtest_pipeline/ubs_r70_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R70_2026-12-16.csv`. Criteri e previsioni scritti prima: `UBS_R70_CRITERI_2026-12-16.md`. 12/12 passate valide. Deposito 80.000, XAUUSD H1, set R25 MEDIO_F (venerdi 20:30 + hard SL).

| job | PF | op | netto | DD equity (% di 80k) | peggior giorno | chiusure `tp` (di cui in perdita) | perdita media |
|---|---|---|---|---|---|---|---|
| C0A (trailing TP attivo) 2013-15 | 1,44 | 324 | 13.640 | 5,12 | -2,25% | 109 (61 = 18,8%) | -420 |
| OFA (spento) | 1,65 | 324 | 21.791 | 6,27 | -3,05% | 66 (0) | -916 |
| S4A (400) | 1,45 | 324 | 12.157 | 4,78 | -2,25% | 131 (89) | -269 |
| S12A (1200) | 1,60 | 324 | 18.564 | 4,52 | -2,25% | 101 (44) | -529 |
| C0B 2020-26 | 2,01 | 704 | 49.498 | 4,85 | -1,24% | 236 (143 = 20,3%) | -319 |
| OFB | 1,60 | 704 | 43.278 | 11,17 | -4,40% | 109 (0) | -883 |
| S4B | 2,03 | 704 | 41.710 | 3,88 | -1,01% | 293 (217) | -178 |
| S12B | 1,97 | 704 | 51.216 | 5,10 | -1,50% | 207 (109) | -422 |
| C0T tick 2025-26 | 2,65 | 175 | 15.780 | 2,18 | -1,00% | 53 (26) | -339 |
| OFT | 2,03 | 175 | 13.679 | 4,34 | -2,08% | 29 (0) | -822 |
| C0U 1 min stessa finestra | 2,93 | 175 | 15.356 | 2,16 | -1,01% | 39 (19) | -392 |
| OFU | 2,44 | 175 | 14.912 | 4,19 | -1,98% | 23 (0) | -856 |

## Cancelli
- G0 validita: qualita 98-100% (tick 100%): passa.
- G1 riproduzione: C0A 324 op PF 1,44 (R25 324 / 1,44), C0B 704 op PF 2,01 (R25 704 / 2,00): passa.
- G2 leva attiva: OF cambia PF e DD in tutte le finestre (stesse operazioni di ingresso, uscite diverse): attiva.
- **Verdetto scritto (AIUTA = PF C0 >= OF + 0,05 in A e B): NEUTRO sul PF** (A: spento meglio, 1,65 contro 1,44; B: attivo meglio, 2,01 contro 1,60).
- Leva S4/S12 (PF >= C0 + 0,10 in A e B): nessuna (S12 A +0,16 ma B -0,04; S4 +0,01 / +0,02). Nessuna adozione.
- Tick: T/U = 0,90 (attivo) e 0,83 (spento) >= 0,75; stessa direzione di B (attivo meglio, 2,65 contro 2,03): passa.

## Lettura
- Il trailing TP e il comportamento progettato: circa il 19-20% delle operazioni (143 su 704 nel 2020-26) esce con commento `tp` e **in perdita**, ma piccola (media -320 contro -883 senza trailing, quasi tutte le perdite dello stop pieno sono evitate: sl in perdita 4-5 invece di 62). Il trade di stamattina (-379,54 EUR, `[tp 3662.42]`) e un caso tipico, non un errore dell'EA.
- **Effetto sul rischio: forte e coerente.** DD equity 2020-26 4,85% contro 11,17% (-57%), tick 2,18% contro 4,34%, peggior giorno -1,24% contro -4,40%. In 2013-15 (oro in calo) DD 5,12 contro 6,27.
- **Effetto sul rendimento: dipende dal regime.** Con oro in rialzo (2020-26, tick 2025-26) l'attivo guadagna di piu (+14% netto in B, +15% in T); nel 2013-15 il netto cala da 21.791 a 13.640 (-37%) e il PF peggiora.
- S4 (400) riduce ancora il DD (3,88%) ma costa il 16% di netto nel 2020-26; S12 (1200) tiene il netto (51.216) con DD 5,10% e PF 1,60 nel 2013-15: nessuna e dimostrabilmente migliore del valore attuale 800 (solo 1 valore per lato, nessun plateau).
- Nessuna modifica ai set vivi: il valore 800 resta; un cambio richiederebbe conto piatto e conferma di Claudio.

## Previsioni
P1 C0 riproduce 85%: giusta. P2 OF differisce 90%: giusta. P3 AIUTA 55%: **sbagliata** (verdetto NEUTRO). P4 PEGGIORA 20%: giusta (non avvenuto). P5 DD di OF piu alto in entrambe 55%: giusta (6,27 > 5,12 e 11,17 > 4,85). P6 leva S4/S12 15%: giusta (non avvenuta). P7 >= 10% chiusure tp in perdita 60%: giusta (18,8% / 20,3%). P8 T/U >= 0,75 75%: giusta. P9 tick stesso segno di B 65%: giusta. **8/9.**

## Limiti
Un solo set (stesso mercato, stessa famiglia di Emily), set di terzi, 1 minuto sulle finestre lunghe (il tick 2025-26 conferma la direzione), finestra B con oro in rialzo; contatore prove +12.
