# UBS R30 - indici (DAX, S&P 500, Nasdaq), 8 set di Wim: RISULTATI (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR30_20261206_2036` (24 passate valide, qualita 97-100% a 1 minuto, 99% a tick reali su tutte). Criteri e previsioni scritti prima: `UBS_R30_CRITERI_2026-12-06.md`. Script `backtest_pipeline/ubs_r30_parse.py` (unisce le versioni W/S per stagione con le regole del DST europeo/USA; coerenza col report: operazioni e netto di tutte le 24 passate coincidono al centesimo). CSV: `UBS_NOTTE/RISULTATI_R30_2026-12-06.csv`, `TRADES_R30_2026-12-06.csv`. Lotto 0,1 fisso: i netti in valuta sono piccoli, contano PF e rapporti.

## Tabella (operazioni unite per stagione giusta; 1 minuto = 2024-09..2026-11, tick = 2025-01..2026-11)
| set | 1 min: op / PF | 1 min 2025-26: PF | tick: op / PF | rapporto tick/1min | DD tick / DD 1min (stessa finestra) | cancelli |
|---|---|---|---|---|---|---|
| DAX_M15_a | 234 / 1,15 | 1,06 | 209 / 1,07 | 1,01 | 130 / 119 (1,10) | NO: PF tick < 1,15, PF 1 min < 1,20 |
| DAX_M15_c | 238 / 1,20 | 1,08 | 212 / 0,98 | 0,91 | 108 / 86 (1,26) | NO: PF tick |
| US500_M15_c | 91 / 0,84 | 0,85 | 77 / 0,82 | 0,96 | - | NO |
| USTEC_M15_a | 58 / 0,95 | 0,81 | 52 / 0,75 | 0,93 | - | NO (PF < 1 ovunque) |
| VolUS500_a | **82** / 1,33 | 1,26 | 71 / 1,24 | 0,98 | 78 / 80 | NO alla lettera: 82 operazioni a 1 minuto (< 100); senza i 3 migliori tick PF **0,88** |
| VolUS500_c | **84** / **1,16** | 1,21 | 69 / 1,20 | 0,99 | 316 / 312 | NO: 84 operazioni e PF 1 min 1,16 < 1,20 |
| nas100_H1_G | 229 / 1,31 | 1,37 | 198 / 1,20 | 0,88 | 183 / 107 (**1,70**) | NO per il DD (1,70x; col DD equity del report 0,23% contro 0,15% = 1,53x, comunque oltre 1,5) |
| **nas100_H1_L** | 198 / 1,64 | 1,53 | 171 / **1,25** | **0,82** | 67 / 67 (1,01) | **SI, tutti i cancelli** |

## Candidato: nas100_H1_L (USTEC H1, Nasdaq, set `Breakout_Support_Resistance/Other sets/NAS100/nas100_H1_L` di Wim)
- Passa i cancelli scritti prima: 171 operazioni a tick, PF 1,25 (1 minuto 1,64, rapporto 0,82), DD uguale fra tick e 1 minuto. **Il periodo e FUORI campione vero:** dal pacchetto di Wim il suo IS dichiarato e 2020-2023, i nostri dati partono da 09/2024 (finestra corta: 26 mesi).
- **Limiti (da non nascondere):** PF tick 2025 +119 contro 2026 +9 (2026 a pareggio): quasi tutto 2025; senza i 3 migliori PF 1,16; mesi positivi 48%; **11% delle operazioni attraversa il weekend** (non Friday-safe per FTMO Standard); un solo regime (indici in rialzo), un solo mercato (Nasdaq), il set e popolare (esiste anche come `UBS_NAS100_H1_L_P006` nel portafoglio Xmas di un cliente: rischio sovrapposizione con altri utenti, regola strategia unica FTMO); set di terzi. Nessun hold-out lungo disponibile: va confermato con lo storico FTMO US100.cash dal 12/2017 (serve un feed FTMO valido) o con `NASUSD_EXT` 2010-26 (spread 0, orologio _EXT).
- `nas100_H1_G` (famiglia gemella, stessa logica) cade solo sul DD (1,53-1,70x): non e un secondo edge indipendente.

## Previsioni (scritte prima)
P1 almeno 1 set su 8 passa tutti i cancelli (40%): **si** (nas100_H1_L). P2 la versione sbagliata per stagione fa peggio della giusta (80%): **non confermata**: le versioni W (ora solare) vincono nella stagione giusta 4/4 (es. DAX_a 1,66 contro 0,99; USTEC_a 3,75 contro 1,90), le versioni S NO (DAX_a 0,91 giusta contro 1,37 sbagliata; USTEC_a 0,55 contro 1,49): campioni di 8-132 operazioni, nessuna conclusione; per i set con finestra pochi trade comunque. P3 rapporto tick/1 minuto mediano < 0,9 (70%): **no** (mediana 0,96-0,98: sugli indici il 1 minuto non gonfia come sull'oro H1). P4 i DAX peggiori degli altri (55%): marginale (PF tick medio 1,03 contro 1,08 degli altri 6). P5 almeno un VolUS500 con PF 1 min > 1,20 (50%): **si** (a 1,33), ma 82 operazioni e fragile. P6 nessun set con PF tick >= 1,15 e DD <= 1,5x (35%): **no** (nas100_H1_L). Giuste 3 su 6.

## Letture
1. Le due famiglie ORB Master (DAX, US500, USTEC) NON hanno vantaggio su 2024-26 (come gia misurato per gli indici di Wim il 18/11): chiuse anche con la correzione oraria.
2. Le Volatility M15 (VolUS500) hanno pochi trade (70-80 in 22 mesi) e dipendono dai migliori 3: non giudicabili.
3. Candidata sola: nas100_H1_L. Prossimi passi possibili (decide Claudio, niente lanciato): varianti nostre +-20% (plateau, stile R22d: 6 varianti + 4 finestre), controllo con ingressi casuali, correlazione con la flotta, Friday-safe (chiusura del venerdi nel set), storico FTMO/EXT per un secondo periodo. Nessun consiglio su taglie.
