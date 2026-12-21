# UBS R84 - RISULTATO: Luna AI Pro 1.60 e Stability Pro V2.0 a tick reali 2025-01..2026-11 (21/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR84_20261221_0147` (11 passate su 11 valide, nessun KO; set applicati: verificati gli `.ini` e i `.set`, offset Luna 1/0/2 e set Stability low/medium-low diversi per md5). Parser `backtest_pipeline/ubs_r84_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R84_2026-12-21.csv`. Criteri e previsioni scritti prima: `UBS_R84_CRITERI_2026-12-20.md`. EURUSD M5 (Luna) e AUDCAD/AUDNZD/NZDCAD (Stability, griglia), EA di Wim, scatola nera.

## Controllo C0 (riproduzione dei valori di novembre, deposito 4.000, solo 2025)
- **Luna LC4**: 434 operazioni (= 434), +173 (atteso +197), PF 1,34 (atteso 1,39): RIPRODOTTO.
- **Stability low SLC**: 425 operazioni (= 425), +477 (atteso +482), PF 1,71 (atteso 1,72): RIPRODOTTO.

## Tabella (deposito 80.000 se non indicato; DD = equity; peggior giorno = solo profitti chiusi)
| Passata | Op | Netto | PF | DD equity | Peggior giorno | Mesi + | Weekend (non festivi) |
|---|---|---|---|---|---|---|---|
| Luna offset 1 tick (LT1) | 830 | +13.404 | 1,71 | 3,83% | -1,73% | 17/23 | 13 |
| Luna offset 0 tick (LT0) | 1.341 | -3.025 | 0,94 | 13,51% | -4,26% | 12/23 | 75 |
| Luna offset 2 tick (LT2) | 925 | -2.169 | 0,93 | 11,14% | -3,09% | 12/23 | 8 |
| Luna offset 1, 1 minuto (LM1) | 1.296 | +42.628 | 3,00 | 3,18% | -1,70% | 22/23 | 12 |
| Luna reale 1.409 (LR1) | 828 | +209,5 | 1,68 | 54,8 EUR (3,9%) | -23 EUR | 16/23 | 13 |
| Stability low tick (SLT) | 871 | +24.569 | 1,64 | 19,55% | -0,41% | 23/23 | 61 |
| Stability medium-low tick (SMT) | 869 | +72.838 | 1,77 | 39,54% | -0,95% | 23/23 | 62 |
| Stability low, 1 minuto (SLM) | 932 | +28.575 | 1,76 | 21,33% | -0,37% | 23/23 | 64 |
| Stability low reale 1.409 (SLR) | 871 | +445 | 1,60 | 361 EUR (25,6%) | -9 EUR | 23/23 | 60 |

Lotto mediano a 80.000: Luna 1,18 (max 1,33); Stability low 0,55 (max 5,22), medium-low 1,38 (max 15,21). A 1.409: Luna 0,02, Stability 0,01 (max 0,09).

## Cancelli (soglie invariate)
**Luna (set 4%DD, offset 1 = riferimento):** C1 PF tick 1,71 con 830 op = PASSA; C2 tick/1 minuto = 1,71/3,00 = **0,57 = NON PASSA** (il 1 minuto gonfia Luna di 1,75x); C3 DD 3,83% e giorno peggiore -1,73% = PASSA; C4 mesi positivi 17/23 = PASSA; C5 weekend: **13 posizioni a cavallo del sabato non festive = NON PASSA**; C6 offset: **LT0 e LT2 in perdita (PF 0,94 / 0,93, netto < 0), quindi DIPENDENZA FORTE dall'orario**; C7 reale 1.409: netto +209,5, DD 54,8 EUR (<= 986) = PASSA a lotto 0,02. **Verdetto: Luna NON promossa** (C2, C5, C6).
**Stability Pro (griglia):** C1 low PF 1,64 con 871 op = PASSA; C2 tick/1 minuto 1,64/1,76 = 0,93 = PASSA; **C3 DD equity 19,55% (low) e 39,54% (medium-low) contro il limite 8% = NON PASSA; C5 61-62 posizioni a cavallo del weekend = NON PASSA (griglia)**; C4 mesi 23/23 = PASSA; C7 reale 1.409: netto +445, DD 361 EUR (<= 986 ma 25,6% del saldo) = PASSA a lotto 0,01. **Verdetto: Stability NON promossa per il rischio, non per il PF.** Il peggior giorno chiuso (-0,4%) inganna: la griglia incassa a pacchetti, il rischio vero e il DD equity. Upcomers vieta grid; per gli altri prop da chiedere.

## Previsioni P1-P14: 13 giuste su 14
P1 giusta (LT1 passa C1), P2 giusta (LC4 riprodotto), P3 giusta (rapporto 0,57 < 0,75), P4 giusta, P5 giusta (17/23), **P6 SBAGLIATA (Luna 0 weekend 75%: ce ne sono 13)**, P7 giusta (DIPENDENZA FORTE), P8 giusta, P9 giusta (DD non <= 8%), P10 giusta, P11 giusta (39,5% > 19,6%), P12 giusta, P13 giusta, P14 giusta.

## Letture e limiti
- Luna: l'offset 1 e quello giusto per BCM (GMT+1 fisso); con 0 e 2 il tick e in perdita, come nel test a barre del 18/11 (offset 2: 2025 PF 1,19 a barre; qui a tick 0,93 su 23 mesi). Su FTMO (orologio New York+7, GMT+2/+3) l'offset da scrivere sarebbe diverso e non e stato misurato: andrebbe rifatto il test sul feed FTMO prima di qualsiasi uso.
- Il PF a tick 2025-26 (1,71) e piu alto del 2025 solo (1,34): finestra con EURUSD molto direzionale; 23 mesi, un solo mercato, EA di Wim a scatola nera, in campione per la scelta del set.
- Stability: PF solido anche a tick e 23/23 mesi positivi, ma DD equity 20-40% a 80.000 per via dell'auto-lotto (fino a 15 lotti nel medium-low): con lotto ridotto ad un quarto o meno il DD scenderebbe sotto l'8% (lineare stimato, NON provato) ma griglia e weekend restano.
- Conto reale 1.409: Luna 0,02 lotti +209 in 23 mesi (DD 55); Stability 0,01 lotti +445 (DD 361 = 25,6%, 60 posizioni a cavallo del weekend). Nessun consiglio su taglie.
- Contatore campagna +11.

## Prossimi (decide Claudio)
1. Luna: solo se vuole, test sul feed FTMO con l'offset corretto e chiusura del venerdi (oggi non Friday-safe: 13 weekend). Aspettativa bassa (C2 e C6).
2. Stability: variante a lotto ridotto + chiusura del venerdi misurate nel tester, solo se i prop usati ammettono griglie (da chiedere per iscritto).
3. Triage `ea_triage_routine` ("si puo migliorare?"): non applicabile a scatole nere; le leve disponibili sono solo i parametri del set e il lotto.
