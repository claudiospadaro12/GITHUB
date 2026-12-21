# Confronto ArtùTsla / JackTsla (21/12/2026)

JackTsla (SR_H4, magic 995032) e GIA caricato su FTMO (TSLA H4, MEDIO, 154 azioni). ArtùTsla (TSV07, H1, magic 995022 MEDIO, 107 azioni) non lo e. Nessuna decisione presa, nessun set toccato. Tutti i dati sono di test a 1 minuto, set di terzi, un solo titolo.

| Misura (fonte) | JackTsla | ArtùTsla |
|---|---|---|
| PF A 2021-23 / B 2024-26, spread 13 punti (R68) | 1,88 / 1,55 | 1,45 / 1,28 |
| PF A / B con spread reale mediano 0,0825% (R72, cancello 1,20) | **1,76 / 1,33 passa** | 1,40 / **1,198 manca 0,002** |
| PF A / B con spread p90 0,1216% | 1,67 / 1,18 | 1,34 / 1,12 |
| Netto B con spread mediano contro 13 punti | -31% | -27% |
| PF per anno (13 punti) 2021 / 2022 / 2023 / 2024 / 2025 | 2,78 / 1,49 / 1,97 / 1,29 / 1,50 | 1,44 / 1,23 / 1,70 / 1,71 / 1,21 |
| Anno peggiore | 1,29 | 1,21 |
| Laterale 2018 (R87, spread 0,0825%) | **0,81** (46 op, netto -110, IC90 bootstrap 0,41-1,54, P(PF>=1,10) 21%) | **1,72** (58 op, netto +349, IC90 0,97-2,85, P(PF>=1,10) 90%) |
| Ribasso 2022 | 1,49 (48 op) | 1,23 (67 op) |
| Regge i tre regimi | NO (laterale) | si (1,49 -> 1,23 / 1,72) |
| Operazioni per anno | ~40 | ~70-85 |
| Giorno peggiore chiuso MEDIO / margine su 80.000 | 1,59% / 19,6% | 1,30% / 13,6% |
| Weekend | 0 | 1 (Black Friday) |

## Lettura
- **Jack e piu forte nel rialzo e con lo spread reale** (passa G3, Artu no per 0,002); **Artu e piu regolare** fra i regimi e ha l'anno peggiore piu vicino a Jack ma regge il laterale.
- Il laterale di Jack (0,81) e statisticamente debole: 46 operazioni, vincita media 23 contro perdita media 22, il netto e circa pari; l'intervallo (0,41-1,54) include 1,10 e il confronto con Artu (0,97-2,85) si sovrappone. Un solo anno (2018, +7%, prezzo ~20 USD, qualita 79%): non prova che Jack perde nei laterali.
- **Correlazione mensile Jack-Artu 0,17 (2021-26) e 0,24 nel 2018** (n 12): non alta; PF insieme nel 2018 1,23. Stessa azione: rischio comune (gap, notizie sul titolo, giorno peggiore insieme) NON misurato.
- Artu fa il doppio delle operazioni con un vantaggio per operazione piu piccolo: pesa di piu sulle richieste/giorno e sullo spread (A 1,40 a spread mediano, B appena sotto 1,20).
- Entrambi: rialzo dominante nel campione (2021-26), set in campione, spread misurato in un solo giorno, chiusura 22:50 server.

## Strade (decide Claudio, nessun consiglio su taglie)
1. Tenere solo Jack (nessun cambio).
2. Aggiungere Artu come seconda gamba (set diverso, magic 995022, non tocca Jack; margine MEDIO insieme 33% di 80.000; giorno peggiore insieme da misurare prima).
3. Sostituire Jack con Artu: richiede togliere Jack a conto piatto; Artu non ha superato G3 R72 (0,002 sotto): solo come B per decisione tua, senza cambiare soglie.
