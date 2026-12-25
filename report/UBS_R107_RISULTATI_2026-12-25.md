# UBS R107 — LoryDaq, prova di scala (25/12/2026)

**Cosa e:** LoryDaq MEDIO_F (R103) su 4 cloni di `NASUSD_F_T` con OHLC moltiplicati per K (barre SINTETICHE, stessa forma in %, livello di prezzo "di oggi"), spread invariato in punti, 1 minuto, deposito 80.000 (zip `ANNO_ORO_GRADINI_UBSR107_20261225_1826`, parser `allinea_parse.py`, csv `UBS_NOTTE/RISULTATI_R107_PF_PER_ANNO_2026-12-25.csv`). Criteri e previsioni scritti prima in `UBS_R107_CRITERI_2026-12-25.md`.
Domanda: la debolezza 2013-16 di R106 e un artefatto di scala o un limite del set?

## PF per anno: R106 (non scalato) contro R107 (scalato)
| Anno | K | Operazioni R106 -> R107 | PF R106 | PF R107 |
|---|---|---|---|---|
| 2013 | 5,5 | 174 -> 162 | 0,72 | **0,85** |
| 2014 | 5,5 | 187 -> 182 | 0,68 | **0,92** |
| 2015 | 5,5 | 146 -> 137 | 0,75 | **0,99** |
| 2016 | 5,5 | 157 -> 148 | 0,56 | **0,84** |
| 2018 | 3,5 | 127 -> 126 | 1,20 | **1,48** |
| 2020 | 2 | 121 -> 114 | 1,66 | **1,82** |
| 2021 | 2 | 122 -> 123 | 1,03 | **1,17** |
| 2022 | 1,5 | 132 -> 125 | 1,40 | **1,43** |

Pool (R107): 2013-15 **0,92** (481 op) · 2016 **0,84** (148) · laterale 2016+2018 **1,06** (274) · 2020-21 **1,41** (237) · ribasso 2022 **1,43** (125) · ostili 2016+2018+2022 **1,18** (399) · tutto 1,11 (1.117 op, +14.011 su 80.000).

## Cancelli
- **V:** passa (5/5 valide, >= 114 op per cella, qualita 99%, import `problemi=0`).
- **S1 (artefatto di scala): NON passa** — PF 2016 0,84 < 1,10 e 2013-15 0,92 < 1,00.
- **S2 (ostili sulla serie scalata): NON passa alla lettera** — laterale pooled 1,06 < 1,10; ribasso 2022 1,43 ok; ostili pooled 1,18 ok (con 399 op), ma il pool e portato da 2018 e 2022, gia sopra 1,10 in R106 (2018 1,20, 2022 1,40). Il 2016 resta sotto 1 (0,84).
- Regimi buoni di R106 (2020-21, 2022) non distrutti: 1,41 e 1,43.

## Previsioni (scritte prima)
P1 giusta · P2 (2016 >= 1,10, 35%) giusta (non avvenuto, 0,84) · P3 (2013-15 >= 1,00, 40%) giusta (0,92) · P4 giusta (1,48) · P5 (ostili pooled >= 1,10, 25%) sbagliata (1,18) · P6 giusta (1,41 contro 1,28, +0,13) · P7 giusta (1,43) · P8 (>15% di operazioni diverse in >= 3 celle, 60%) sbagliata (massimo -7%) · P9 (S1 passa, 20%) giusta. **Risultato 7/9.**

## Lettura (limiti dichiarati)
- La scala **spiega una parte**: il PF sale in TUTTI gli 8 anni (+0,03/+0,32, mediana +0,24 nei 2013-16), anche nel 2020-22 dove K e solo 1,5-2: stop in % piu realistico e spread in % piu piccolo aiutano ovunque. Non e un effetto specifico degli anni vecchi.
- **Ma non basta**: 2013-15 resta sotto 1 (0,92) e il 2016 e il piu debole (0,84, anno laterale). Con la regola scritta prima: **limite del set (non solo scala)**; LoryDaq resta categoria B per decisione di Claudio, nessuna promozione, nessuna ottimizzazione sugli stessi anni.
- Il 2018 (1,48) e il 2022 (1,43) sono i due anni che sostengono la lettura "regge nei regimi ostili"; il 2016 e il 2013-15 no.
- Barre sintetiche (nessun prezzo reale del 2013 a 17k: volatilita % di allora uguale a quella reale, ma livello e microstruttura no), storico importato qualita 0% con spread fisso, 1 minuto, una passata per cella, set ottimizzato da Wim su 2020-23 (le celle 2020-22 sono in campione). Contatore prove LoryDaq +5.
- Nessun consiglio su taglie.
