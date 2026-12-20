# R84 (in coda): Luna AI Pro 1.60 e Stability Pro V2.0 a tick reali con i criteri attuali (20/12/2026)

**Correzione di una mia nota:** il test Luna +-1h NON era "mai partito": e stato eseguito il 18/11 (`CRITERI_LUNA_GMT_2026-11-18.md`, 6 passate a barre, 4.000 EUR, 2018/2022/2025): **DIPENDENZA FORTE dall'orario** (offset 2: netto < 85% del riferimento in 3 anni su 3; offset 0 in 2 su 3), non fragile (netto > 0 in tutte). Quel test era a barre; R84 lo rifa a tick reali sulla finestra lunga.

## Cosa e gia noto (non si rifa)
- Luna 4DD: barre 12 anni DD 22,7%, 10/12 anni +, 2013-14 in perdita, costi in zona grigia; **tick 2025 a 4.000 EUR: 434 op, +197 EUR, PF 1,39, DD 3,4% (a barre 790 op, +1.130, PF 2,96): SENSIBILE** (`RISULTATI_FOREX_TICK_2026-11-08.md`).
- Stability Pro low: barre 12/12 anni +, DD 18,6%; **tick 2025 a 4.000 EUR: 425 op, +482 EUR, PF 1,72, DD 17,4%: ROBUSTO**; medium-low DD ~36% nel 2025 (zona grigia); high scartato.
- Stability = **griglia** (AUDCAD, AUDNZD, NZDCAD) dello stesso sviluppatore di Apex: i prop con divieto esplicito di griglia (Upcomers: grid e martingala vietati) la escludono; FTMO/Concept/iFunds non la nominano ne la permettono: da chiedere, NON e un cancello di questo test. Luna: scalper notturno a limit, nessuna griglia dichiarata.

## Cosa manca (e cosa misura R84)
Finestra a tick reali **2025-01-01 -> 2026-11-13** (23 mesi; i tick BCM partono dal 10/07/2024; 2026 mai visto a tick), deposito **80.000** (DD in % comparabile con gli altri EA; a 4.000 pesa il lotto minimo), venerdi/weekend, DD e peggior giorno secondo i criteri della flotta, piu una passata al deposito del **conto reale (1.409 EUR)**. EURUSD M5 con OneChartSetup, set invariati del venditore (`Luna_4%DD.set`; `stability pro low risk set.set` e `stability pro medium-low risk set.set`), solo tester sul terminale principale BCM (chiuso), 11 passate (stima 3-5 ore, non misurata):

| Job | EA / set | Modello | Deposito | Orario Luna (GMT_Offset) |
|---|---|---|---|---|
| LT1 | Luna_4%DD | tick | 80.000 | 1 (riferimento) |
| LT0 / LT2 | Luna_4%DD | tick | 80.000 | 0 / 2 |
| LM1 | Luna_4%DD | 1 minuto | 80.000 | 1 |
| LC4 | Luna_4%DD, solo 2025 | tick | 4.000 | 1 (riproduzione) |
| LR1 | Luna_4%DD | tick | 1.409 | 1 |
| SLT | Stability low | tick | 80.000 | - |
| SMT | Stability medium-low | tick | 80.000 | - |
| SLM | Stability low | 1 minuto | 80.000 | - |
| SLC | Stability low, solo 2025 | tick | 4.000 | - (riproduzione) |
| SLR | Stability low | tick | 1.409 | - |

## Cancelli (scritti prima dei numeri; soglie non cambiate)
- **C0 validita:** qualita storico >= 90%; riproduzione: LC4 entro +-10% delle operazioni di 434 e PF 1,39 +-0,15; SLC entro +-10% di 425 operazioni e di +482 EUR (+-25%). Se C0 fallisce, il resto e informativo.
- **C1:** PF tick >= 1,15 con >= 100 operazioni (LT1; SLT; SMT).
- **C2:** rapporto PF tick / PF 1 minuto >= 0,75 (LT1/LM1; SLT/SLM).
- **C3:** DD equity <= 8% di 80.000 e peggior giorno chiuso <= 4%.
- **C4:** mesi positivi >= 60% (>= 14 su 23).
- **C5 (Friday-safe, per il funded Standard):** 0 posizioni a cavallo del sabato, esclusi i festivi dichiarati. Se fallisce: utilizzabile solo in Challenge/Verification (weekend ammesso da FTMO, 08/12), non nel funded Standard.
- **C6 (solo Luna, orario):** LT0 e LT2 con netto >= 85% di LT1 e DD <= 115%: altrimenti "DIPENDENZA FORTE" (come il 18/11).
- **C7 (reale 1.409):** netto > 0 e DD equity <= 986 EUR (70% del saldo, accettato da Claudio); informativo, il lotto minimo 0,01 distorce.
- Esito: **PASSA** se C0-C5 per quel set; altrimenti "TESTATO CON QUESTI LIMITI" con i cancelli falliti. La categoria B resta una decisione di Claudio. Dopo: set PROP/MEDIO/ALTO propri, nome e magic scelti da Claudio PRIMA dell'uso, solo se passa.

## Previsioni (scritte prima)
- P1 LT1 passa C1: 55%. P2 LC4 riproduce (C0): 70%. P3 LT1/LM1 >= 0,75: 20% (nel 2025 a 4.000 il rapporto era 0,47).
- P4 Luna DD <= 8% (C3): 85%. P5 Luna mesi positivi >= 14/23: 50%. P6 Luna 0 weekend: 75%. P7 Luna "DIPENDENZA FORTE" a tick: 70%.
- P8 SLT passa C1: 80%. P9 SLT DD <= 8% di 80.000: 15% (a 4.000 era 17,4%: la griglia scala col saldo). P10 SLT 0 weekend: 10%. P11 DD di SMT > DD di SLT: 95%. P12 SLC riproduce: 70%. P13 SLT/SLM >= 0,75: 80%.
- P14 LR1 passa C7: 65%.

## Limiti dichiarati
Finestra di 23 mesi con regimi di cambio specifici; un solo broker/feed (BCM, orologio GMT+1 fisso: la finestra di Luna "GMT+2 con ora legale" in BCM e l'offset 1, verificato dal 18/11); .ex5 di terzi, scatola nera (non si apre, non si clona); il lotto di entrambi dipende dal saldo (LotsizeStep / AutoLotsizeRisk): a 80.000 e a 1.409 i lotti non sono quelli del 4.000; Luna con AutoGMT spento solo nel tester. Contatore prove (Luna/Stability) +11.
