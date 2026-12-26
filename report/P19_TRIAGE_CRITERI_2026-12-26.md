# P19 (petrolio USOIL H1, `ubs-xti-h1-c-fixedlotMOD02`): triage "si puo migliorare?" — CRITERI E PREVISIONI (scritti PRIMA, 26/12/2026)

**A cosa si riferisce:** regola fissa (Claudio): ogni candidato debole passa da `ea_triage_routine` STEP 1+2 prima di essere chiuso. P19 = unico set petrolio col tick PF >= 1,15 (R109), famiglia varianti NON promossa 3/6 (R110).

## Dati
- Serie A (primaria): report R109 job C19 (1 minuto, USOIL 2024-01..2026-11.13, 115 op, 0,1 lotti = 10 barili).
- Serie B (conferma, solo STEP 1/2 di controllo): T19 (tick 2025-01..2026-11.13, 105 op).
- Adattatore `adapters/wim_p19_trades.py` (stessa convenzione di `wim_r26_trades.py`: unita R = perdita media dei trade perdenti, cost_R = -(commissione+swap)/unita).

## Regole (invariate, `config/soglie.json`)
Leva scelta su IS 60%, giudicata su OOS 40%; PF OOS >= 1,05, >= 100 trade OOS, miglioramento >= 0,05, movimento lordo >= costi. Soglie NON toccate.

## Previsioni (scritte prima)
- P1: STEP 2 = SCARTA/non giudicabile per campione (OOS atteso ~46 trade < 100 su qualunque leva): 95%.
- P2: baseline = BASELINE_OK o PROCEDI sul PF (PF OOS >= 1,05 senza leva): 55%.
- P3: almeno una leva passa tutti i cancelli: 3% (il cancello dei 100 trade OOS non e raggiungibile).
- P4: la diagnosi STEP 1 mostra un'ora o un lato tossico con PF < 0,8 su >= 30 trade: 20%.
- P5: costi medi (spread/commissione) > 5% del lordo medio per operazione: 15% (commissione petrolio BCM bassa, non misurata).

Contatore leve: dichiarato dallo script. Nessuna promozione; esito solo informativo.
