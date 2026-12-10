# UBS R46 - criteri e previsioni (scritti PRIMA dei risultati, 10/12/2026)

**Cosa:** seguito di R45 (`UBS_R45_RISULTATI_2026-12-10.md`: DD 1,00-1,21x l'obiettivo per tutti i 6 set, ma falliti la linearita di MaxBotOro MEDIO nel 2020 e il rapporto tick/1 minuto 0,68 per Phantom e MaxBotOro). 7 passate, deposito 80.000, XAUUSD, stima 1-2 ore, nessuna soglia cambiata.

- **MaxBotOro MEDIO v3** (`forward_demo/GOLDBOT_SET_NOSTRI_V3/MaxBotOro_MEDIO.set`): cambia SOLO `MaxRiskPerStrategy` 1,5 -> 1,4 (-6,7%; valore scelto prima, non sui risultati), magic 988012 e commento invariati. Passate: 2013, 2018, 2020, 2025 a 1 minuto (4) + tick reali 2025-01-01 -> 2026-11-13 (1).
- **Confronto a finestra UGUALE** (1 minuto 2025-01-01 -> 2026-11-13, stessi set di R45 senza modifiche): TommyPhantom MEDIO v2 (`PXML`) e MaxBotOro MEDIO v2 (`BXML`) = 2 passate. In R45 il rapporto confrontava 23 mesi di tick con il solo 2025 a 1 minuto.
- Zip `UBS_R46_SET.zip` (Phantom MEDIO v2, MaxBotOro MEDIO v2, MaxBotOro MEDIO v3). Jobs `UBS_NOTTE/JOBS_R46.csv`.

**Dichiarato:** la linearita di R45 (DD v2 / DD v1 entro +-25% del fattore) NON si ripara cambiando il valore del parametro: se il DD fosse proporzionale, rapporto e fattore scalerebbero insieme e lo scarto del 2020 (3,37 contro fattore 2,5) resterebbe. Il test nuovo e quindi **locale**: il DD segue il parametro fra v2 e v3? E' un cancello DIVERSO da quello di R45 e non lo sostituisce: la linearita di R45 resta fallita per MaxBotOro MEDIO.

## Cancelli
1. **Linearita locale:** DD v3 / DD v2 (USD, stesso anno, da `RISULTATI_R45_2026-12-10.csv`: 2013 4.059,50 / 2018 4.809,74 / 2020 3.322,69 / 2025 2.122,18) fra 0,70 e 1,17 (0,933 +-25%) in **tutti e 4** gli anni.
2. **DD peggior anno v3** fra 0,8 e 1,3 volte il 6% (su 80.000).
3. **PF per anno v3** entro +-0,15 dal v2 (2013 2,59 / 2018 1,15 / 2020 2,14 / 2025 2,05).
4. **Tick a finestra uguale:** rapporto PF tick / PF 1 minuto (2025-01 -> 2026-11) >= 0,75 per Phantom MEDIO v2 (tick `PXMT` di R45 2,06 / 1.236 op), per MaxBotOro MEDIO v2 (`BXMT` 1,39 / 495 op) e per MaxBotOro v3 (`BXV3T` contro `BXML`, PF 1 minuto del v2 usato come riferimento: il rischio non cambia il segnale); MaxBotOro v3 tick PF >= 1,15 con >= 15 operazioni.
5. **Venerdi:** 0 posizioni nel weekend (festivi esclusi, come R45).

## Previsioni (probabilita che siano GIUSTE)
- P1 Cancello 1 passa in tutti e 4 gli anni: **45%** (il lotto scala col saldo e col prezzo: il 2020 puo cambiare operazioni).
- P2 Cancello 2 (DD v3 fra 0,8x e 1,3x): **85%** (atteso circa 0,93x).
- P3 Cancello 3 (PF per anno entro +-0,15): **55%** (in R45 3 celle MaxBotOro fuori).
- P4 Rapporto tick / 1 minuto a finestra uguale >= 0,75 per Phantom MEDIO: **50%**.
- P5 Idem per MaxBotOro MEDIO v2: **50%**.
- P6 MaxBotOro v3 tick PF >= 1,15 con >= 15 op: **80%**.

## Limiti
Set di Wim (in campione), 1 minuto per i confronti, tick 23 mesi con oro in rialzo, DD chiuso+equity del report, un solo valore v3 provato. Se il cancello 4 non passa a finestra uguale, il rapporto 0,68 di R45 era un confronto reale e non un artefatto della finestra. Nessun consiglio su taglie.
