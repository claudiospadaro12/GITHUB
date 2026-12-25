# UBS R106 — LoryDaq (B27, Nasdaq H1) sui regimi mancanti (25/12/2026)

**Cosa e:** allineamento per regime. LoryDaq MEDIO_F (R103), `NASUSD_F_T` (storico NY importato -> orario BCM, spread fisso 1,80, qualita 0%), 1 minuto, deposito 80.000, 5 passate (zip `ANNO_ORO_GRADINI_UBSR106_20261225_1803`, parser `allinea_parse.py`, csv `UBS_NOTTE/RISULTATI_R106_PF_PER_ANNO_2026-12-25.csv`). 5/5 valide, qualita 99%.

## PF per anno (definizione del tester) e regime del Nasdaq
| Anno | Regime | Operazioni | Netto | PF |
|---|---|---|---|---|
| 2013 | rialzo | 174 | -6.879 | 0,72 |
| 2014 | rialzo | 187 | -7.934 | 0,68 |
| 2015 | rialzo | 146 | -5.765 | 0,75 |
| 2016 | laterale | 157 | -13.184 | 0,56 |
| 2018 | laterale | 127 | +2.721 | 1,20 |
| 2020 | rialzo | 121 | +7.375 | 1,66 |
| 2021 | rialzo | 122 | +529 | 1,03 |
| 2022 | ribasso | 132 | +6.660 | 1,40 |

Per regime (lordo/perdita, pool): rialzo 2013-15 **0,72** (507 op); rialzo 2020-21 **1,28** (243 op); laterale 2016+2018 **0,76** (284 op); ribasso 2022 **1,40** (132 op); ostili (laterale+ribasso) **0,94** (416 op).

## Cancelli (invariati)
- Copertura (>= 1 anno completo e >= 30 op per cella): passa in 3 regimi.
- Ostili >= 1,10: **NON passa** (0,94). Il ribasso regge (1,40), il laterale no (0,76: 2016 0,56 trascina; 2018 1,20 da solo passerebbe).
- Confronto con NasLory (stesso mercato, R44/R86): 2013-15 0,78, 2016 1,06, 2018 1,27, 2020-21 1,77, 2022 1,64 -> LoryDaq e piu debole in tutte le celle.

## Previsioni (scritte prima)
P1 5/5 valide: **giusta**. P2 ribasso >= 30 op: **giusta** (132). P3 ribasso PF >= 1,10: **giusta** (1,40). P4 laterale >= 1,10: **sbagliata** (0,76). P5 entrambi gli ostili: **sbagliata**. P6 2013-15 < 1,00: **giusta** (0,72). P7 2020-21 >= 1,40: **sbagliata** (1,28). Risultato 4/7.

## Lettura e limiti
- Le celle che reggono (2020, 2022) sono DENTRO l'IS di Wim (2020-23, 2021 a 1,03 e il debole); le celle fuori campione (2013-16) perdono, il 2018 regge di poco: segno compatibile con adattamento al periodo, non una prova.
- Distorsioni dichiarate: spread fisso 1,80 punti pesa molto di piu a 3.000 che a 15.000 (0,06% contro 0,012%), qualita storico 0%, il lotto scala col prezzo e il set e in punti non scalati (a prezzi bassi stop e lotti sono molto piu grandi in % e in euro: i netti in euro del 2013-16 NON sono confrontabili, solo il PF). 1 minuto non tick. Una passata per cella.
- Quindi il verdetto sul laterale e debole ma coerente: nessuna soglia modificata, LoryDaq NON supera l'allineamento sul regime ostile. Resta com'e in flotta per decisione di Claudio (MEDIO); questa misura e un limite da ricordare, non una decisione.
