# R51: 3 set petrolio del pacchetto TMGM su USOIL (WTI di BCM) — risultati (12/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR51_20261212_1738`, 6/6 passate valide (qualita 99-100%), parser `backtest_pipeline/ubs_r51_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R51_2026-12-11.csv`. Criteri e previsioni scritti prima: `UBS_R51_CRITERI_2026-12-11.md`. Storico BCM del petrolio: prime operazioni 08/10/2024 (W) e 08/01-04/02/2025 (T); finestra fino al 12/11/2026. Lotto 0,1, deposito 100.000.

| Set | W 1 minuto PF / op | T tick PF / op | Rapporto T/W | DD equity | Weekend (W / T) |
|---|---|---|---|---|---|
| Oil14 V04 | 1,58 / 212 | 1,40 / 190 | 0,89 | 0,17% | 26 / 24 (12-13%) |
| youknowho strat04 | 1,24 / 60 | **1,149** / 58 | 0,93 | 0,18-0,20% | 35 / 33 (58%) |
| youknowho strat05 | 1,07 / 100 | 1,10 / 95 | 1,03 | 0,30-0,35% | 48 / 43 (45-48%) |

**Cancelli (T >= 1,15 con >= 50 op E W >= 1,20 con >= 50 op, rapporto >= 0,75, DD <= 10%):** passa solo **Oil14 V04**. strat04 cade sul tick per 0,001 (1,149, regola alla lettera: NO). strat05 cade su entrambi.

**Previsioni:** P1 (USOIL risponde, ogni set >= 1 operazione, 85%) giusta; P2 (>= 1 set utilizzabile, 25%) SBAGLIATA; P3 (set con 0 op o Invalid stops, 25%) giusta; P4 (> 10% weekend in almeno un set, 60%) giusta; P5 (rapporto >= 0,75, 60%) giusta; P6 (< 50 op a tick in un set, 45%) giusta. **5/6.**

**Cosa c'e dietro il passa di Oil14 (limiti, in ordine di peso):**
- **Quasi tutto e 2026:** PF per anno W 1,27 (ott-dic 2024) / 1,15 (2025) / 1,88 (2026); T 0,84 (2025) / 1,79 (2026). Aprile 2026 vale +182 (W) e +263 (T) su un netto di 434 / 327.
- **Senza i 3 migliori trade:** W PF 1,44, **T 1,16** (un trade da +130 vale il 40% del netto a tick). A tick e al margine.
- **Netto minuscolo:** +434 (W) e +327 (T) su 100.000 a 0,1 lotti; non dice niente sul valore a lotti di rischio.
- **Storico di 25 mesi, un solo regime:** nessun periodo con petrolio in calo duraturo; set di terzi, IS di chi li ha condivisi sconosciuto; finestra scelta da chi li ha pubblicati. Orari in ora TMGM (RNG_CheckHour 9) su BCM GMT+1 fisso.
- **Weekend:** Oil14 12-13% delle operazioni attraversa il sabato (durata mediana ~11 h, p90 ~70 h), strat04 58%: nessuna chiusura del venerdi (KillOpen false); per FTMO Standard andrebbe costruita e provata.
- Il petrolio non e tra i simboli della flotta: BCM ha USOIL/UKOIL, FTMO USOIL.cash/UKOIL.cash (contratto, swap e orari da verificare).

**Conclusione:** un solo set di tre passa i cancelli, e il vantaggio e concentrato in poche settimane del 2026. Non e un candidato forte; resta una pista aperta (R35-style: 6 varianti +-20% e prova a finestre diverse) solo se Claudio la vuole. strat04 e strat05 chiusi. Nessun consiglio su taglie.
