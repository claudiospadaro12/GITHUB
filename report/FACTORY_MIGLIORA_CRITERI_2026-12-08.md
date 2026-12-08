# Factory: "si puo migliorare?" sui candidati deboli o quasi-passati: criteri PRIMA dei numeri (08/12/2026)

Regola fissa (Claudio 02/12): ogni candidato B o peggio passa dal "si puo migliorare?". Qui 4 candidati della Factory, UNA leva alla volta, cancelli identici a `ea_factory/config/factory.json` e `ea_triage_routine/config/soglie.json` (PF IS >= 1,25, PF OOS >= 1,15, >= 200 operazioni IS+OOS, anni positivi >= 60%, costi x2 >= 1,10, plateau >= 80%, rango ingressi casuali con contatore: cancello duro per i pattern, bandiera per il trend). **Nessuna soglia abbassata.** Prima di questo file ho visto solo le baseline gia pubblicate (riprodotte con `fastsim`: stesse cifre dei verdetti) e nessun numero delle leve.

## Candidati e baseline (IS / OOS / HO, n operazioni)

| Cod. | Candidato | Spec di base | IS | OOS | HO | Perche |
|---|---|---|---|---|---|---|
| A | ClauBigben = GBPUSD RSI(14) pullback H4 con filtro 12:00 | `specs/EAF_RSIPB_GBPUSD_H.json` | 1,26 (176) | 1,40 (139) | 1,33 (57) | scartato di poco: rango casuale 98/100 contro 98,6 (ora 99, tetto) |
| B | USDCAD RSI pullback H4 | `specs/m5/M5_FX_USDCAD_RSIPB_opt.json` | 1,36 (163) | 1,05 (136) | 0,76 (70) | quasi-passato lotto 2/M5: OOS 1,05, rango 100/92 |
| C | GBPJPY Donchian 55 H4 (stop/trail 3 ATR) | `specs/lotto1/L1_FX_GBPJPY_DON55_H4.json` | 1,35 (298) | 1,42 (258) | 0,94 (118) | passa IS/OOS ma HO < 1 e nessun'altra coppia conferma |
| D | Nasdaq RSI pullback H4 long-only (TP 2R) | `specs/m5/M5_NASUSD_RSIPB_opt.json` | 1,30 (126) | 1,09 (73) | 0,94 (62) | n 199 < 200, OOS 1,09, rango 93/44, anni positivi 58% |

Non valutati: argento/rame D1 (a D1 il cancello >= 200 operazioni non si raggiunge: nota del lotto 1; GoldenZoe sui metalli e gia in categoria B per portafoglio, non per PF) e Ichimoku TK/GoldichiClau (gia 12 leve + round 2 su L7 il 02/12: nessuna adottata, correlazione 0,44-0,49 con GoldenZoe non migliorabile con una leva di filtro; duplicare le prove sugli stessi dati gonfierebbe solo il contatore).

## Leve (una alla volta, scritte prima, con la ragione a priori)

Filtri con i parametri di default gia in `fastsim.py` (NON ottimizzati): `volrel` = ATR14 / media 50 barre fra 0,8 e 2,0 (toglie mercato morto e picchi); `trend_ema` D1 sulla chiusura del giorno PRECEDENTE (nessun lookahead, correzione del 01/12); `compression` D1 = range di ieri < 0,8 ATR14 (quella che ha fatto la differenza in GoldenArtu); `dow` 30 = niente ingressi di venerdi (utile anche per il conto Standard); `hour` = niente ingressi alla barra H4 delle 12:00 server (prima dell'apertura USA 14:30 server: ipotesi nata su GBPUSD, qui applicata a USDCAD come trasferimento a ipotesi fissata, non riscelta).

| Cod. | Leva | Ragione a priori |
|---|---|---|
| A1 | niente ingressi di venerdi | rischio weekend/gap, bassa liquidita del venerdi sera |
| A2 | filtro volrel 0,8-2,0 | il pullback RSI funziona in volatilita normale |
| A3 | trend EMA D1 100 al posto di 200 | regime piu reattivo |
| A4 | stop 1,5 ATR (TP 1R): bersaglio piu vicino | piu operazioni vincenti a bersaglio |
| A5 | uscita a tempo 30 barre H4 (da 18) | lascia respirare il pullback |
| B1 | niente barra H4 delle 12:00 | trasferimento dell'ipotesi pre-apertura USA (USDCAD e un cross nordamericano) |
| B2 | niente ingressi di venerdi | come A1 |
| B3 | filtro volrel 0,8-2,0 | come A2 |
| B4 | trend EMA D1 100 | come A3 |
| B5 | stop 1,5 ATR | come A4 |
| C1 | filtro trend EMA D1 200 (solo breakout nel verso del regime) | un breakout controtrend e il caso peggiore |
| C2 | filtro volrel 0,8-2,0 | evita i breakout in mercato morto |
| C3 | filtro compressione D1 (range ieri < 0,8 ATR) | espansione dopo compressione |
| C4 | niente ingressi di venerdi | come A1 |
| C5 | trail 4 ATR (stop 3) | lascia correre i trend (nell'oro lo stesso schema M1 V2 non ha aiutato: ipotesi debole) |
| D1 | filtro volrel 0,8-2,0 | come A2 |
| D2 | trend EMA D1 100 | come A3 |
| D3 | stop 3 ATR (TP 2R) | indici: stop ampio per il rumore |
| D4 | uscita a tempo 30 barre | pullback sugli indici piu lento |
| D5 | RSI p1 = 35 (piu segnali) | unica leva che puo portare n sopra 200; **dichiaro che p1 = 35 era gia nella griglia M5 3x3 (scelta p1 = 30 su IS): non e indipendente** |

Escluse a priori: separare long/short (ritenzione ~50% < 60% sotto), nuovi periodi RSI/Donchian (sono le "n" del plateau, gia misurate), qualunque parametro scelto guardando OOS/HO.

## Regola di scelta (scritta prima)

1. Per ogni candidato si simulano le 5 leve con `fastsim` (nessun ritocco dopo).
2. **Ritenzione:** la leva e ammissibile solo se tiene >= 60% delle operazioni IS+OOS della baseline (D5 aumenta le operazioni: ammessa).
3. **Scelta sull'IS:** tra le ammissibili si sceglie UNA sola leva, quella con il PF IS piu alto (a parita entro 0,01 quella con piu operazioni). L'OOS giudica, l'HO e solo riportato e non entra mai nella scelta.
4. La leva scelta e **MIGLIORAMENTO REALE** solo se tutte e quattro:
   - (R1) PF IS >= baseline + 0,10;
   - (R2) PF OOS >= PF OOS della baseline e >= 1,15;
   - (R3) **specificita:** il PF pooled IS+OOS della leva batte il **99 percentile** (Bonferroni su 5 leve per candidato) di 2.000 sottoinsiemi CASUALI della baseline dello stesso numero di operazioni (sceglie a caso quali togliere); per `hour`/`dow` anche al massimo 1 delle 5 esclusioni alternative della stessa famiglia supera meta del guadagno su IS e OOS insieme (per B1 le altre barre H4 0, 4, 8, 16, 20);
   - (R4) tutti i cancelli del tribunale, con rango casuale richiesto = min(99, 95 + log2(1 + prove della famiglia)) e tutte le prove di screening contate (aggiungo le 5 leve alla famiglia e riporto sul contatore; per RSI di GBPUSD/USDCAD/Nasdaq la soglia e al tetto 99).
   Altrimenti la lettura e **RUMORE** (come V4 del 01/12) e lo dichiaro.
5. Se una leva e REALE: DD profilo PROP (0,5% per operazione, somma delle R chiuse, picco-valle; limite 8%), correlazione mensile con GoldenZoe se la serie esiste. Nessuna leva e adottata nell'EA senza prova nel tester MT5 (limite dichiarato: motore a barre, swap forex non modellato, un solo feed).
6. Dopo la scelta non cambio nulla. Il tribunale gira solo sulla leva scelta (una per candidato) e fa avanzare il contatore.

## Aggiunta scritta PRIMA di lanciare qualunque leva (08/12)

(R3) per le leve che NON sono filtri (A4, A5, B5, C5, D3, D4, D5 cambiano le uscite o l'ingresso e producono operazioni diverse, quindi non esiste un "sottoinsieme" della baseline): la specificita si misura sui due vicini del parametro (A4/B5 stop 1,2 e 1,8; A5/D4 tempo 24 e 36; C5 trail 3,5 e 4,5; D3 stop 2,4 e 3,6; D5 p1 33 e 37): la leva e specifica solo se **entrambi i vicini** hanno PF IS >= baseline + 0,05 e PF pooled IS+OOS > baseline pooled (altopiano, non un picco). Questi vicini si eseguono solo se la leva e quella scelta e si sommano al contatore. Per i filtri (A1-A3, B1-B4, C1-C4, D1-D2) vale il test dei sottoinsiemi casuali al 99 percentile (2.000 estrazioni, seme 20261208) e, per `hour`/`dow`, le esclusioni alternative.

## Contatore prove

Prima di questo giro `ea_factory/trial_counter.json` dice 93 candidati totali (famiglie `rsi_FX_GBPUSD` 17, `rsi_FX_USDCAD` 11, `rsi_NASUSD` 11, `donchian_FX_GBPJPY` 2), mentre i verdetti del 01/12 riportano 137-138 totali e 22 per le famiglie RSI di USDCAD/Nasdaq: il file e indietro rispetto ai conteggi dei documenti. Uso il valore PIU SEVERO: porto USDCAD e Nasdaq a 22 (soglia 99, tetto), lascio GBPUSD a 17 (tetto) e GBPJPY a 2, e sommo le 20 leve di screening (5 per famiglia) + 4 tribunali.

## Previsioni (con probabilita)

- P1: almeno una leva su 20 e ammissibile e con PF IS >= baseline + 0,10 (per costruzione la scelta sul massimo IS la favorisce): **85%**.
- P2: almeno un MIGLIORAMENTO REALE (R1-R4) fra i 4 candidati: **15%**.
- P3: ClauBigben diventa PROMUOVI con la leva scelta (cancello duro del rango casuale a 99): **12%**; USDCAD **4%**; Nasdaq **3%**; per GBPJPY (trend: il rango e bandiera) "miglioramento reale" **15%**.
- P4: in almeno 3 candidati su 4 la leva scelta sull'IS perde piu della meta del guadagno IS quando si guarda l'OOS: **65%**.
- P5: per GBPJPY la leva scelta riporta l'HO sopra 1,00: **35%** (solo riportato).
- P6: nessuna delle 5 esclusioni alternative di B1 supera meta del guadagno (il trasferimento dell'ipotesi 12:00 regge su USDCAD): **25%**.
- P7: il numero di leve su 20 con IS +0,10 **e** OOS >= baseline e <= 4: **70%**.

## Limiti dichiarati

Motore a barre, costi fissi, swap forex non modellato, un solo feed (BCM per le coppie, `_EXT`/HistData per il Nasdaq), campioni piccoli (A e B hanno 140-180 operazioni IS), 20 leve sugli stessi dati. Il tester MT5 e la correlazione con la flotta si fanno solo dopo un miglioramento reale. Nessun consiglio su taglie; l'HO non decide.
