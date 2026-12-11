# UBS R46 - risultati (11/12/2026, zip `ANNO_ORO_GRADINI_UBSR46_20261211_0518`, parser `backtest_pipeline/ubs_r46_parse.py`, dati `UBS_NOTTE/RISULTATI_R46_2026-12-11.csv`)
7/7 passate valide (nessuna KO), deposito 80.000. Criteri e previsioni: `UBS_R46_CRITERI_2026-12-10.md`.

| Passata | PF | Op | DD equity USD (% di 80k) | Peggior giorno |
|---|---|---|---|---|
| MaxBotOro MEDIO **v3** 2013 | 2,55 | 287 | 3.927 (4,91%) | -2,81% |
| v3 2018 | 1,15 | 299 | 4.474 (5,59%) | -2,10% |
| v3 2020 | 2,15 | 243 | 3.095 (3,87%) | -2,04% |
| v3 2025 | 2,10 | 232 | 1.946 (2,43%) | -1,55% |
| v3 tick 2025-01..2026-11 | 1,37 | 495 | 6.864 (8,58%) | -2,36% |
| MaxBotOro MEDIO v2, 1 minuto stessa finestra | 1,53 | 496 | 6.042 (7,55%) | -2,74% |
| TommyPhantom MEDIO v2, 1 minuto stessa finestra | 2,19 | 1.230 | 5.923 (7,40%) | -2,50% |

## Cancelli
1. **Linearita locale (DD v3/DD v2 fra 0,70 e 1,17): PASSA in 4/4 anni** (0,97 / 0,93 / 0,93 / 0,92: il DD segue il parametro, -6,7% di rischio = -3/-8% di DD).
2. **DD peggior anno v3 = 5,59% = 0,93x il 6%: PASSA** (esattamente la previsione).
3. **PF per anno entro +-0,15 dal v2: PASSA** (2,55/2,59, 1,15/1,15, 2,15/2,14, 2,10/2,05).
4. **Tick a finestra uguale >= 0,75: PASSA per tutti.** Phantom v2 tick 2,06 / 1 minuto 2,19 = **0,94**; MaxBotOro v2 1,39 / 1,53 = **0,91**; MaxBotOro v3 tick 1,37 / 1,53 = **0,90** e tick PF >= 1,15 con 495 op. **Il 0,68 di R45 era un artefatto della finestra** (23 mesi di tick contro il solo 2025 a 1 minuto), non un gonfiamento del 1 minuto.
5. **Weekend: 1 residuo nel 2018** (v3), 0 negli altri anni; verosimilmente il caso Black Friday del 2018 gia visto in R45 (data non riverificata). Casi FestiviGuard.

## Previsioni: 5/6 giuste
P1 (linearita 4/4, 45%) giusta come evento, ma era una previsione <50% che e' avvenuta = sbagliata; P2 85% giusta; P3 55% giusta; P4 50% giusta (0,94); P5 50% giusta (0,91); P6 80% giusta.

## Limiti
- **DD sulla finestra lunga:** su 2025-01..2026-11 (23 mesi, tick) il DD di MaxBotOro v3 e **8,58%** e di v2 7,55% (1 minuto), di Phantom v2 7,40%, sopra il 6% dell'obiettivo: i cancelli 1-3 sono per anno solare, la finestra continua e piu pesante. Per FTMO (limite 10% totale, Guardian 4,7% giornaliero) pesa il DD continuo: non e coperto dai cancelli di R46.
- La linearita di R45 contro v1 resta fallita (non riparata, dichiarato); R46 la sostituisce solo con la versione locale v2->v3.
- Set di Wim, in campione (IS 2012-2023), un solo valore v3 provato, tick solo 23 mesi con oro in rialzo.

## Conclusione
MaxBotOro MEDIO **v3** passa tutti i cancelli di R46 e il confronto tick/1 minuto a finestra uguale e sano (0,90-0,94 per i due EA): TommyPhantom v2 e MaxBotOro (v2/v3) restano utilizzabili come set nostri MEDIO. Il v3 al posto del v2 e una scelta di Claudio (cambia solo MaxRiskPerStrategy 1,5 -> 1,4; magic/commento invariati, nessuna ragione di cambiare nome). PROP e ALTO v3 non provati. Nessun consiglio su taglie.
