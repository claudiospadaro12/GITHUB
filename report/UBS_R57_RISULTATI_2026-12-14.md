# UBS R57 - risultati (14/12/2026): varianti nostre di G50561 e Zairex_MT5_longterm_O
Zip `ANNO_ORO_GRADINI_UBSR57_20261214_0023`; parser `backtest_pipeline/ubs_r57_parse.py`; dati `report/UBS_NOTTE/RISULTATI_R57_2026-12-14.csv` (+ `_SET.csv`). Criteri e previsioni scritti prima: `UBS_R57_CRITERI_2026-12-13.md`.

**38/38 passate valide** (qualita tick 100%). Controlli T riprodotti: G50561 185 op PF 1,79 (= R34C), longterm_O 203 op PF 4,60 (= R34C).

| Set | Varianti utilizzabili | Promosso | Cadute (A, B, T, rel) | PF T mediano varianti (controllo) |
|---|---|---|---|---|
| G50561 | 4/6 | SI | 0, 2, 0, 0 | 2,18 (1,79) |
| longterm_O | 4/6 | SI | 0, 0, 0, 2 | 3,88 (4,60) |

- G50561: V1-V4 passano (A 1,62-1,89, B 1,21-1,27, T 1,96-2,59); V5 e V6 cadono sul blocco B (1,14 / 1,13, appena sotto 1,15).
- longterm_O: V1, V2, V5, V6 passano (T 2,85-4,65 per tutte); V3 e V4 cadono solo sul cancello relativo (T 2,85 / 2,69 contro 3,45 = 0,75 x 4,60); A 1,20-1,40, B 1,28-1,51.

**Previsioni (3/7 giuste):** P1 controllo riprodotto 85% = giusta. P2 G50561 promosso 45% = sbagliata (promosso). P3 longterm_O promosso 50% = giusta. P4 entrambi promossi 25% = sbagliata. P5 blocco B vincolo piu frequente 65% = sbagliata (B 2 e rel 2: pari). P6 mediana T sotto il controllo 75% = sbagliata (vero solo per longterm_O; G50561 sopra). P7 longterm_O con T >= 3,0 55% = giusta (4,65).

**Limiti:** varianti +-20% = robustezza, NON trade unici (80-99% ingressi in comune); un solo edge per set; tutto oro (stessa famiglia della flotta oro); A/B a 1 minuto gonfiano i set H1; il PF T e' alto soprattutto per il rialzo 2025-26 (G50561 T 1,79-2,59 contro A/B 1,2-1,9); IS e origine di entrambi i set non noti; weekend, fuso orario, hard SL e venerdi non misurati (passo PROP/MEDIO/ALTO). Nessuna soglia cambiata. Contatore campagna +38.

**Prossimo (decide Claudio):** set PROP/MEDIO/ALTO nostri di G50561 e/o longterm_O con venerdi + hard SL (nome scelto da Claudio PRIMA dell'uso, magic unici), poi prova nel tester come R37; correlazione con la flotta oro (probabile alta, stesso mercato).
