# UBS R76, pacchetto USTEC di black_taurus: risultati (17/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR76_20261217_2025`, 48/48 passate valide (qualita 99-100%, X 99%), parser `backtest_pipeline/ubs_r76_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R76_2026-12-17.csv`. Criteri e previsioni scritti prima: `UBS_R76_CRITERI_2026-12-17.md`. Soglie non cambiate.

## Esito: pacchetto NON promosso (2 set su 16 passano; servivano 4)
Passano G0-G3 solo **P05 (H6 Swing Runner)** e **P06 (H6 Swing Harvester)**:
| set | M (1 min 2024-26) | T (tick 2025-26) | T/M | X (2020-22, relativo) |
|---|---|---|---|---|
| P05 | PF 1,55 / 172 op | PF 1,39 / 151 op (+154 su 100k a 0,1 lotti) | 0,90 | 1,44 / 217 op |
| P06 | PF 1,48 / 176 op | PF 1,21 / 156 op (+78) | 0,82 | 1,50 / 231 op |

Gli altri 14 cadono: P01, P02 e P03 sul PF M o T (P03 tick 0,45), P04 sul tick (0,84), tutti i veloci P07-P16 sul PF M < 1,20 (P07 1,13; P08-P12, P14-P16 sotto 1; P13 1,09). I rapporti T/M sono quasi sempre buoni (0,76-1,02, solo P03 0,36 e P04 0,69 sotto 0,75): qui il 1 minuto non gonfia, il problema e che i set non hanno vantaggio.

## Limiti dei due che passano
- **Fragili:** senza i 3 migliori trade il PF tick scende a 0,99 (P05) e 0,88 (P06); a 1 minuto 1,20 e 1,17.
- **Tutto nel 2026:** P05 tick 2025 -3, 2026 +157; P06 tick 2025 -20, 2026 +98. Per P05/P06 a 1 minuto 2024 e circa zero.
- X (2020-22, storico importato, spread fisso, set in punti non scalati al prezzo): PF 1,44-1,50 ma il 2021 e negativo per P06 (-25).
- Netto minuscolo (+78..+154 su 100.000 a 0,1 lotti), stesso mercato di NasLory, set di terzi scelti da chi li posta, motore S/R, nessuna correlazione misurata.
- Quota di operazioni che attraversa un weekend molto bassa (2-5%) per tutti: i set non tengono posizioni di giorni.

## Previsioni: 5/8 giuste
P1 (<= 4 passano, 65%) giusta; P2 (PF mediano M < 1,30, 60%) giusta (mediana 1,02); P3 (H1 > 3x i lenti, 80%) giusta (787 contro 60 operazioni); P4 (>= 8 cadono su T/M, 40%) giusta (cadono 2); **P5 (X < M, 60%) sbagliata** (X mediano 1,27 contro M 1,02); **P6 (meta dei lenti attraversa un weekend, 70%) sbagliata** (2-4%); **P7 (un veloce con PF M >= 1,50, 55%) sbagliata** (massimo 1,13); P8 (promosso, 35%) giusta.
Il controllo del timeframe (P3) conferma che i set H1 girano molto piu spesso dei lenti, ma non prova che i set H2/H6/H8/H12 leggano il loro TF dal set invece che dal grafico H1: le operazioni di P05/P06 (172/176) sono piu del doppio di P01-P04 (43-65), coerente con TF diversi.

## Conclusione
Il pacchetto USTEC di black_taurus non e una fonte di EA: 2 su 16, entrambi fragili e concentrati nel 2026. Nessun set va alla flotta. Se Claudio vuole, passo successivo solo su P05/P06: varianti nostre +-20%, correlazione con NasLory/DowCla, venerdi/hard SL, e controllo della dipendenza dal 2026. Contatore campagna +48.
