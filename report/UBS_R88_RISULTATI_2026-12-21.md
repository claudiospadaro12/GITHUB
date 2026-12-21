# UBS R88: 6 set non-oro mai misurati (21/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR88_20261221_1602`; parser `backtest_pipeline/ubs_r88_parse.py`; dati `report/UBS_NOTTE/RISULTATI_R88_2026-12-21.csv`. Criteri e previsioni scritti prima: `UBS_R88_CRITERI_2026-12-21.md`. Deposito 100.000, 0,1 lotti, set cosi come consegnati.

**18/18 passate valide** (qualita 97-100%, tick 99-100%, nessuna con 0 operazioni).

| Set | Finestra | Op | PF | Netto | Note |
|---|---|---|---|---|---|
| EURUSD_i (M15) | A 2013-19 1 min | 195 | 1,26 | +1.660 | 56% attraversa il sabato |
| | B 2020-26 1 min | 155 | 1,83 | +3.486 | 58% weekend |
| | T tick 2025-26 | 39 | 2,10 | +1.048 | T1 2,04 (T/T1 1,03) |
| usdjpy_H1_SL30 | A | 1.411 | 2,25 | +2.765 | |
| | B | 1.629 | 2,32 | +3.037 | |
| | T tick | 498 | **0,93** | -64 | T1 1 min 1,76: T/T1 **0,53** |
| GER40_VT_S5 (D30EUR_T) | M per stagione | 347 | 1,12 | +182 | versione sbagliata 1,16 |
| | T per stagione | 321 | 1,08 | +127 | 2026 PF 0,99-1,01 |
| US500_M15_U5W10 | M | 433 | 1,16 | +51 | senza top3 1,00 |
| | T | 389 | 1,00 | -1 | |
| XTI H2 XT207 (USOIL) | M | 258 | 1,33 | +126 | |
| | T | 229 | 1,22 | +74 | T/M 0,92 |
| XTI H1 XTO06 (USOIL) | M | 698 | 1,36 | +564 | |
| | T | 615 | 1,07 | +121 | T/M 0,79 |

## Cancelli (scritti prima)
- **EURUSD_i: PASSA** (A 1,26 e B 1,83 >= 1,15 con >= 60 op; tick 2,10 con 39 op >= 30; T/T1 1,03; DD 0,87% max).
- **usdjpy_H1_SL30: NO** (tick 0,93 e T/T1 0,53): il 1 minuto gonfia il PF di 1,9x; a tick perde.
- **GER40_VT_S5: NO** (M 1,12 < 1,20; T 1,08 < 1,15).
- **US500_M15_U5W10: NO** (M 1,16; T 1,00).
- **XT207: PASSA** (M 1,33, T 1,22 con 229 op, T/M 0,92).
- **XTO06: NO** (T 1,07 < 1,15).

## Letture e limiti
- **XT207 passa i cancelli ma tutto il guadagno e 2026:** PF per semestre a tick 2025a 0,89, 2025b 0,46, 2026a 1,33, 2026b 3,97; senza i 3 migliori PF 1,09 (a tick) e i 3 migliori valgono il 60% del netto. Stesso schema di Oil14 (R51/R55): effetto del 2026 sul petrolio, non dimostrato. Netto +74 su 100k a 0,1 lotti. 25 mesi di USOIL, nessun secondo periodo.
- **EURUSD_i regge le 7+7 annate a 1 minuto** (PF >= 1,10 nella maggior parte, anni sotto 1: 2015 0,95, 2016 0,80; semestri 2014a 0,63, 2016b 0,31), ma ~28 operazioni/anno, **56-62% attraversa un sabato (non Friday-safe)**, netto minuscolo (+1.048 a tick in 23 mesi, 39 operazioni, senza top3 PF 1,61) e **stesso mercato dei nostri forex gia testati**. Set di terzi probabilmente in campione (Wim ha ottimizzato su lunghe storie).
- GER40: la versione per stagione NON batte quella sbagliata (1,12 contro 1,16, opposto di R75): la mia correzione dell'orologio non e confermata su questo set; DEB (versione -2 h) 0 weekend, DEA 3. TF M15 scelto da me.
- US500: top3 = 98% del netto: nulla.
- Dubbi non verificati: XT207 (set H2) girato su grafico H1; unita delle distanze sull'USOIL; spread/costi del petrolio BCM.
- 1 minuto gonfia i set veloci (USDJPY 2,25 contro 0,93 a tick): coerente con R1b/R26/R47.

## Previsioni (P1-P9): 5 su 9 giuste
P1 giusta (75%, tutte valide); P2 sbagliata (30%: 2 set passano); P3 sbagliata (20%: EURUSD_i passa); P4 giusta (60%: USDJPY tick < 1,15); P5 giusta (15%: US500 no); P6 sbagliata (20%: un petrolio passa); P7 sbagliata (65%: versione per stagione non migliore); P8 giusta (55%: T/T1 0,53); P9 giusta (70%: weekend 56-62%).

## Verdetto
Nessuna promozione. **EURUSD_i e XT207 passano i cancelli** ma restano **piste deboli**: EURUSD_i non Friday-safe e di vantaggio piccolo (candidato al secondo giro: varianti nostre +-20%, venerdi, correlazione con la flotta, solo se Claudio vuole); XT207 = effetto 2026 sul petrolio (come Oil14), aspetta un secondo periodo/feed. Contatore prove campagna +18. Nessun consiglio su taglie.
