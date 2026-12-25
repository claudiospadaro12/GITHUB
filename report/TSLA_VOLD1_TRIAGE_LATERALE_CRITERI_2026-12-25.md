# Triage Tesla `BK_TSLA_VOL_D1ATR` (R108): si puo migliorare il laterale 2018? — criteri e previsioni scritti PRIMA (25/12/2026)

Regola fissa: scartato -> triage. G3 di R108 fallisce solo sul laterale 2018 (PF 0,73 su 33 op, N; 0,94 su 34 op nella versione S/I). Adattatore `ea_triage_routine/adapters/tsla_vold1_trades.py` (406 op N, 440 op S/I), STEP 1 e STEP 2 gia lanciati con le soglie di `config/soglie.json` (non toccate): **N = BASELINE_OK** (PF IS 1,85 / OOS 1,67; taglio 21/07/2022; unica leva passata "togliere ore server 16-19", rumore: 6 leve testate), **S/I = SCARTA** (nessuna leva porta il PF OOS >= 1,05 con >= 100 op).
Gia visto prima di scrivere questo file (dichiarato): PF per terzile ER20 D1 (causale) su N = basso 1,62 (126 op), medio 2,27, alto 1,55: **un terzile "laterale" non e peggiore** nel campione intero.

## Domande
D1. 2018 e statisticamente anomalo (caso) o e il segno di un regime perdente? Bootstrap: 33 operazioni estratte con reinserimento dalle operazioni N NON del 2018, 20.000 volte; P(PF <= 0,73).
D2. Una leva di regime causale (D1, chiusure fino al giorno prima) migliora il laterale senza rovinare il resto? Tre leve pre-registrate, soglia = mediana su tutti i giorni 2017-26 (solo distribuzione, dichiarato):
 - L1: salta se ER20 D1 <= terzile basso (0,131);
 - L2: salta se |chiusura/SMA50 - 1| < mediana (prezzo schiacciato sulla media);
 - L3: salta se (max-min delle chiusure a 20 giorni)/chiusura < mediana (compressione).
 Scelta fra L1-L3 sull'IS (fino al 21/07/2022) per PF IS con >= 60 op; giudizio sull'OOS (soglie del triage: PF OOS >= 1,05, >= 100 op OOS, miglioramento >= 0,05 sul baseline OOS 1,67).
D3. Dove sono le perdite del 2018 (lato, ora d'ingresso, terzile ER)? Solo descrittivo.

## Cancelli (soglie non modificate)
- Leva "laterale risolto" = passa i cancelli OOS del triage **e** il 2018 filtrato ha PF >= 1,10 con >= 15 operazioni (deviazione dichiarata: il G3 originale chiede >= 30 op, che un filtro non puo mantenere) **e** la leva non toglie piu del 30% delle operazioni totali.
- Nessuna adozione dal solo triage: ogni leva e una scelta fatta guardando UN anno (33 op); eventuale conferma richiederebbe anni laterali nuovi (non esistono: per TSLA il laterale completo e solo il 2018).

## Previsioni
| N | Previsione | P |
|---|---|---|
| P1 | D1: P(PF <= 0,73) nel bootstrap > 5% (2018 non e un'anomalia statistica) | 75% |
| P2 | L1 non migliora il PF OOS di >= 0,05 | 80% |
| P3 | almeno una delle 3 leve e "laterale risolto" | 15% |
| P4 | nel 2018 piu della meta delle operazioni perdenti sono short | 45% |
| P5 | la leva scelta sull'IS perde piu del 30% delle operazioni | 25% |
