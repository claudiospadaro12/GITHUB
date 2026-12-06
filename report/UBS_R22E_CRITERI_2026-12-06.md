# UBS R22e - hangsan_JPYc (USDJPY D1): replica indipendente del plateau con 6 varianti NUOVE (criteri e previsioni scritti PRIMA dei numeri, 06/12/2026)

Contesto: R22d (05/12) ha dato famiglia NON promossa (3 varianti su 6: V1, V3, V6). STEP 4 della triage e il controllo con ingressi casuali sono passati (SALVATO, rango 100%) ma non cambiano il verdetto di famiglia. R22e e' l'unica strada per cambiarlo con una prova indipendente: 6 varianti diverse dalle precedenti, **stessi cancelli, nessuna soglia modificata**.

## Passate (25) - `UBS_NOTTE/JOBS_R22E.csv`, `gen_jobs_r22e.py`
- 6 varianti NUOVE N1-N6 (seed 20261206, +-20% su 10 parametri `ST1_HL_strength_L/R`, `ST1_countback`, `ST1_MinDist_to_HL`, `ST1_UpDiff/DownDiff`, `Exit_stop`, `Exit_limit`, `Exit_TrailSL_size/Start`, >= 6 cambiati per variante; il generatore verifica che nessuna coincida con le varianti di R22d) x 4 finestre: W1 1 minuto 2013-01..2019-12, W2 1 minuto 2020-01..2026-10, T tick reali 2025-01..2026-11, H hold-out 1 minuto 2005-01..2012-12 = 24 passate.
- `D5H`: la passata mancante di R22d (variante 5, hold-out 2005-12; MT5 si era aggiornato da solo) = 1 passata. Serve solo a completare R22d; non entra nel verdetto di R22e.
- Deposito 100.000, lotto 0,1, EA `Ultimate_Breakout_EA_WSC_V9.5`, set dentro `UBS_R22_SET.zip` (gia sul Desktop).

## Cancelli (identici a R22d)
- Variante UTILIZZABILE: W1 PF >= 1,20 con >= 60 op; W2 PF >= 1,20 con >= 60 op; H PF >= 1,20 con >= 60 op; T (tick) PF >= 1,15 con >= 15 op **e >= 0,75 del PF di T del controllo di R22d (2,21 x 0,75 = 1,66)**.
- **Famiglia PROMOSSA: >= 4 varianti su 6 utilizzabili.** Se non si raggiunge: la famiglia resta non promossa e non si fa un terzo giro cambiando soglie o regole.
- Informazione (NON un cancello): varianti utilizzabili su 12 (R22d + R22e), V0 compreso a parte.

## Previsioni (probabilita)
- P1: >= 4/6 varianti utilizzabili - 35% (in R22d il cancello relativo del tick ha fatto cadere 3 varianti su 6).
- P2: almeno 2 varianti su 6 cadono per il solo cancello relativo del tick - 65%.
- P3: tutte e 6 le varianti hanno H >= 1,20 - 60% (R22d: 1,32-1,49 su 5 misurate).
- P4: la mediana di W2 delle 6 varianti sta sotto il controllo (2,13) - 80%.
- P5: D5H (V5 di R22d, hold-out) PF >= 1,20 - 80%.

## Limiti
Stesso set di terzi e stessa famiglia: le varianti sono molto correlate (0,8-0,9): non e' una seconda strategia ma un secondo campione di parametri vicini. Periodo di costruzione del set ignoto. Il cancello relativo del tick pesa su un controllo con 35 operazioni. D1 con weekend (non Friday-safe). Nessun consiglio su taglie.
