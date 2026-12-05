# UBS R22d - hangsan_JPYc (USDJPY D1): controllo + 6 varianti nostre (criteri e previsioni scritti PRIMA dei numeri, 05/12/2026)

Contesto: in R22 `hangsan_JPYc` (set community 9637059) e' l'unico dei 12 set che passa i cancelli (1 minuto 2013-19 PF 1,73 / 129 op; 2020-26 PF 2,13 / 133 op); il triage lo da' BASELINE_OK e lo STEP 4 manca solo del plateau. R22d = plateau (varianti +-20%) + tick reali 2025-26 + hold-out 2005-12.

## Passate (28)
Controllo (V0) + 6 varianti congiunte V1-V6 (`UBS_NOTTE/JOBS_R22D.csv`, `gen_jobs_r22d.py`, seed 20261205: +-20% su 10 parametri `ST1_HL_strength_L/R`, `ST1_countback`, `ST1_MinDist_to_HL`, `ST1_UpDiff/DownDiff`, `Exit_stop`, `Exit_limit`, `Exit_TrailSL_size/Start`, almeno 6 cambiati per variante; R e DownDiff cambiano poco per i passi del set). Finestre: W1 1 minuto 2013-01..2019-12, W2 1 minuto 2020-01..2026-10, T tick reali 2025-01..2026-11, H hold-out 1 minuto 2005-01..2012-12. Deposito 100.000, lotto 0,1, USDJPY.

## Cancelli (soglie non abbassate)
- Controllo valido: V0 W1 e W2 = R22 (PF 1,73 / 129 op; 2,13 / 133 op) al centesimo.
- Variante UTILIZZABILE: W1 PF >= 1,20 con >= 60 op; W2 PF >= 1,20 con >= 60 op; T (tick) PF >= 1,15 con >= 15 op e >= 0,75 del PF di T del controllo; H PF >= 1,20 con >= 60 op.
- Controllo PASSA: gli stessi 4 cancelli (T con il solo PF >= 1,15).
- Famiglia PROMOSSA (plateau): controllo passa e >= 4 varianti su 6 utilizzabili.

## Previsioni (probabilita)
- P1: il controllo riproduce R22 al centesimo - 95%.
- P2: H (hold-out 2005-12) del controllo PF >= 1,20 - 65% (i set USDJPY D1 di Wim avevano 1,46-1,75 nello stesso periodo).
- P3: T (tick 2025-26) del controllo PF >= 1,15 - 60% (la famiglia USDJPY D1 aveva mostrato un calo dal 2024).
- P4: >= 4/6 varianti utilizzabili su tutte e 4 le finestre - 50%.
- P5: la mediana di W2 delle varianti sta sotto il controllo (le varianti non migliorano, sono solo set unici) - 65%.

## Limiti
Set di terzi, periodo di costruzione non noto (possibile sovrapposizione con W1/W2: H 2005-12 e' il test piu pulito); D1 tiene posizioni nel weekend (non Friday-safe); a 1 minuto il D1 non gonfia (0,92-0,95). Nessun consiglio su taglie. Magic/commento propri solo dopo il risultato. Il simbolo e il set sono gia nello zip `UBS_R22_SET.zip` (nessun file nuovo sul Desktop).
