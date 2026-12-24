# UBS R105 - AAPP07 (Apple) con l'orologio corretto: risultati (24/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR105_20261224_2000`, 12/12 passate valide (qualita 76% nel blocco 2017-19, 96% dopo). Parser `backtest_pipeline/ubs_r105_parse.py` (versione A/B scelta per data d'ingresso: B = ora legale USA). Criteri e previsioni: `UBS_R105_CRITERI_2026-12-24.md`. Un solo mercato, 1 minuto, spread ipotizzato.

## Validita (nuovi cancelli): PASSANO, il test ora e giudicabile
- V1 orologio: 199/199 ingressi (0,05%) e 205/205 (0,10%) cadono 09:30-15:45 NY (100%).
- V2 niente notte: 99,5% stesso giorno (1 sola operazione notturna a 0,05%, 0 a 0,10%), 0 weekend.
- V3 artefatto d'apertura: 0 operazioni aperte e chiuse nello stesso minuto (R104: 43%). Ingressi 09:30-09:31 NY solo 9.
- Durata mediana 130 minuti (p90 363). L'errore di R104 (orologio + gap d'apertura) e quindi risolto.

## Cancelli di profitto (spread 0,05% / 0,10% del prezzo, deposito 80.000)
| Blocco | PF 0,05% | PF 0,10% | senza top3 0,05% |
|---|---|---|---|
| 2017-19 (n 58/60) | 1,26 | 0,92 | 0,74 |
| 2020-22 (n 63/62) | 1,17 | 1,03 | 0,82 |
| 2023-26.12 (n 78/83) | 1,69 | 1,22 | 1,28 |
| Totale | 1,37 (199 op, +470) | 1,07 (205 op, +96) | 1,20 / 0,93 |

- **G0 passa** (199 operazioni).
- **G1 NON passa**: il blocco 2020-22 ha PF 1,17 < 1,20 (anni positivi 8/10 ok).
- **G2 NON passa**: 2017-19 0,92 e 2020-22 1,03 a spread 0,10%.
- **G3 passa** (PF 1,20 senza i 3 migliori, soglia 1,10), ma per blocco 0,74-0,82 nei primi due.
- G4: operazioni 2018-26.11 175 (+23% su 142, ok); PF 1,34 contro 2,28 dichiarato (-41%, fuori +-30%): l'edge dichiarato da Wim NON si riproduce.

## Letture
- PF per anno (0,05%): 2017 1,66, 2018 1,32, 2019 0,94, 2020 1,02, 2021 1,01, 2022 1,36 (ribasso, 29 op), 2023 4,00, 2024 4,47, 2025 1,70, **2026 0,43 (26 op)**. Il vantaggio e concentrato nel 2023-25 e sparisce nel 2026.
- Long PF 1,71 (123 op) contro short 0,99 (76 op): edge solo long, nel rialzo di Apple. Win rate 46%.
- Netto minuscolo: +470 su 80.000 in 10 anni (nozionale medio 3.000 USD, 33 azioni); guadagno medio per operazione ~2,4 USD.
- Slippage extra (oltre lo spread 0,05% gia incluso): 0,1% per lato PF 0,63, 0,2% PF 0,32: l'edge e dello stesso ordine del costo di esecuzione, come i set oro.
- Il PF 7,6 di R104 era un artefatto (ingressi sul gap d'apertura chiusi nello stesso minuto): ora 1,37, previsione P10 giusta.

## Previsioni (scritte prima): 7 su 10 giuste
P1 V1 giusta, P2 V2 giusta, P3 V3 giusta, P4 G0 sbagliata (prevista 40%, passa), P5 PF 2018-26.11 in 1,3-3,0 giusta (1,34, al bordo), P6 G1 giusta (25%, non passa), P7 G2 giusta (20%, non passa), P8 G3 sbagliata (30%, passa), P9 PF 2022 >= 1 sbagliata (40%, ma 1,36), P10 giusta.

## Verdetto
**AAPP07 NON e candidato**: G1 e G2 falliscono, l'edge dichiarato non si riproduce (PF 1,34 contro 2,28), il 2026 e negativo, la parte long vive del rialzo di Apple e lo slippage lo azzera. Nessuna riga nuova (varianti, correlazione, set PROP/MEDIO/ALTO non necessari). Lezione confermata: controllare l'orologio delle finestre dei set di terzi prima di lanciare. Contatore prove AAPL 12 (6 R104 + 12 R105 contano come una sola famiglia: 18 passate).
