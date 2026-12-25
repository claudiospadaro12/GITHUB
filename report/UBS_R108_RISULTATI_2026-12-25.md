# R108 — TSLA `BK_TSLA_VOL_D1ATR` (M15) su `TSLAS83_T`: risultati (25/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR108_20261225_2010`, 9/9 passate valide (qualita 96-97% dal 2020, **70% nel blocco 2017-19**), controlli del report = ricalcolo mio (PF e operazioni identici). Parser `backtest_pipeline/ubs_r108_parse.py`, csv `report/UBS_NOTTE/RISULTATI_R108_2026-12-25.csv`. Deposito 80.000, 10 azioni StartLots, spread 0,0825% proporzionale, 1 minuto. Operazioni per anno di uscita; S/I = versione giusta per stagione d'ingresso (US DST).

## Passate
| Job | Blocco | PF | Op | Netto | DD chiuso |
|---|---|---|---|---|---|
| VPN / VPS / VPI | 2017-19 | 1,33 / 1,14 / 1,27 | 116 / 145 / 143 | +458 / +186 / +353 | 249 / 219 / 219 |
| VAN / VAS / VAI | 2020-22 | 2,03 / 1,45 / 1,99 | 138 / 141 / 138 | +12.930 / +5.397 / +12.435 | 2.773 / 2.947 / 3.143 |
| VBN / VBS / VBI | 2023-26.12 | 1,59 / 1,48 / 1,51 | 152 / 151 / 152 | +14.829 / +10.696 / +12.680 | 4.124 / 4.584 / 5.104 |

## Cancelli (N = come consegnato)
| Cancello | Valore | Esito |
|---|---|---|
| G0: 9 valide, >= 40 op per finestra | 116 / 138 / 152 | **passa** |
| G1: PF 2021-23 e 2024-26 >= 1,20 | **2,26** (95 op) / **1,58** (129 op) | **passa** |
| G2: >= 5/6 anni positivi 2021-26 | 6/6 (PF 2,16 / 2,83 / 1,70 / 1,55 / 1,22 / 2,16) | **passa** |
| G3: ribasso 2022 >= 1,10 (>= 30 op) e laterale 2018 >= 1,10 (>= 30 op) | 2022 PF 2,83 ma **25 op** (non giudicabile); **2018 PF 0,73 su 33 op** | **NON passa** |
| G4: PF 2021-26 senza i 3 migliori >= 1,10 | **1,52** (1,19 nel solo 2024-26) | **passa** |
| G5: chiusura giornaliera S/I: stesso giorno >= 99%, PF 2021-23 e 2024-26 >= 1,20, ritenzione >= 70% | 100% stesso giorno (228/228); PF **1,72** e **1,35**; ritenzione 102% | **passa** |

**Verdetto scritto prima: "candidato" = G1-G4; G3 fallisce (laterale 2018 PF 0,73) -> NON candidato.** Soglie non modificate.

## Cosa c'e sotto (letture, non cancelli)
- **Il vantaggio in 2024-25 sta nelle operazioni tenute di notte.** N 2024-25: 13 operazioni notturne **+17.261**, 72 dello stesso giorno **-11.718**. Con la chiusura giornaliera (S/I) il PF per anno e 2024 **0,69**, 2025 **0,78** (PF 2024-25 0,74, netto -4.050): il 2021-26 S/I regge solo per 2022 (PF 2,65) e 2026 (3,27, **73% del netto** contro 27% di N). Il 5/5 anni positivi di N non vale per S/I (4/6).
- N tiene le posizioni a lungo (durata media 17,8 h, mediana 1,0 h; 29,5% delle operazioni attraversa la notte, 22 il sabato): **non e compatibile con il funded Standard** come consegnato; la versione compatibile (S/I) ha PF 1,42 su 2020-26 contro 1,74.
- PF N 2018-26 **1,73** su 360 op (Wim: 2,11 su 355, OHLC); 2020-26 1,74 su 290 op (Zairex: 2,37 su 256). Operazioni vicine al dichiarato, PF piu basso del 18-27%: coerente con spread reale 0,0825% e 1 minuto.
- Lati: buy 1,82 / sell 1,80 (116 e 108 op, 2021-26): nessuna asimmetria. Ingressi quasi tutti 14-16 server (apertura USA).
- 2017-19: qualita storico 70%, PF 1,33 ma netto +458 su 80.000 (titolo a 20-30 USD, 10 azioni): il PF non pesa in euro; 2018 negativo.
- Non misurati (container senza i report): correlazione con Kira/Artu/JackTsla, costi x2.

## Previsioni
| N | Previsione | Esito |
|---|---|---|
| P1 | 9 valide (85%) | giusta |
| P2 | G1 passa (45%) | sbagliata (passa, PF 2,26 / 1,58) |
| P3 | PF 2024-26 < 2021-23 (60%) | giusta |
| P4 | laterale 2018 >= 1,10 (50%) | sbagliata (0,73) |
| P5 | ribasso 2022 >= 1,10 (50%) | meta: PF 2,83 ma 25 op (< 30) |
| P6 | G4 passa (45%) | sbagliata (1,52) |
| P7 | > 10% notte (70%) | giusta (29,5%) |
| P8 | G5 passa (30%) | sbagliata (passa) |
| P9 | nessun anno > 2,5 (65%) | sbagliata (2022 2,83) |
| P10 | op 2021-26 +-30% (55%) | giusta (224 su ~240) |
Previsioni 4 giuste, 1 a meta, 5 sbagliate.

## Lettura
Set di terzi con vantaggio vero 2021-26 (PF 1,81, 6/6 anni, 224 op), ma: G3 fallisce sul laterale 2018, il 2024-25 vive di 13 operazioni notturne (la versione compatibile col funded Standard PF 0,74 in quei due anni) e il 2026 porta il 73% del netto della versione S/I. **Non candidato.** Regola "si puo migliorare?": possibile una leva sola (es. tenere N con regola di uscita diversa), ma l'aspettativa e bassa perche il guadagno 2024-25 e concentrato in poche operazioni di notte; non preparata, decide Claudio. Tesla gia in flotta (Jack, Artu): questo sarebbe un terzo edge sullo stesso titolo.
