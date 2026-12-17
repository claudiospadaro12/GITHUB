# UBS R77 - risultati (17/12/2026): i 17 set del profilo P3 nel tester con deposito 1.409

Zip `ANNO_ORO_GRADINI_UBSR77_20261217_2202`, 34/34 passate valide (XAUUSD 1 minuto 2020 e 2025; YenZoe USDJPY; DowCla US30F_T/U30USD_T). Parser `backtest_pipeline/ubs_r77_parse.py`, confronto `ubs_r77_cmp.py`, dati `report/UBS_NOTTE/RISULTATI_R77_2026-12-17.csv`. Criteri e previsioni: `UBS_R77_CRITERI_2026-12-17.md` (nessuna soglia cambiata).

## Cancelli per set
- **G1 lotto: 16 set su 17 aprono ESATTAMENTE il lotto scritto (100% delle operazioni)**: Golden x6, ArtuGolden, ZoeGoldie, StefyGold, GoldHarbor, MaxGold, ClauOro 0,01 (Max/Emily 0,02), YenZoe 0,14, DowCla 0,20 (su US30F_T e U30USD_T), GinoLeoPro 0,02, MaxBotOro 0,01. **FALLISCE solo ReapKiraGold**: nonostante `Risk=0` e `StartLots=0,02` usa un lotto suo che scala col saldo: 2020 0,02 (68%), 0,03 (21%), 0,01 (11%); 2025 sempre 0,01.
- **G2 operazioni: PASSA** (UBS: 96-100% del test a 80.000; Reaper 438/458 e 475/491; MaxBotOro 242/243 e 225/232; GinoLeoPro non confrontabile per anno).
- **G3 rifiuti per margine: FALLISCE solo il Reaper 2020 (1 ordine sell stop 0,03 rifiutato il 30/04/2020)**; gli altri 33 report nessuno. "Market closed" solo per Reaper e MaxBotOro (ordini di fine sessione, gia noto).
- **G4 PF >= 1,15:** sotto soglia nel 2020 Emily 1,02, StefyGold 0,82, ClauOro 1,13 (stesse operazioni del test a 80.000: informativo); tutti gli altri >= 1,23 (PF 2025 1,35-12,3).

## Insieme (somma giornaliera dei profitti chiusi, conto 1.409,28)
| | 2020 | 2025 |
|---|---|---|
| tutti i 17 set: netto / DD chiuso / giorno peggiore | +2.422 / 349 / -237 | +6.500 / 516 / -210 |
| senza Reaper | +2.021 / 254 / -161 | +5.070 / 346 / -147 |
| senza Reaper e GinoLeoPro | +1.739 / 217 / -140 | +4.694 / 305 / -147 |
| solo set UBS nostri (senza Wim) | +1.130 / 223 / -140 | +3.965 / 274 / -147 |
Somma dei DD dei singoli set: 1.130 (2020) e 1.589 (2025) contro 349 e 516 insieme: i set non perdono quasi mai nello stesso momento (saldo mai sotto 1.260).

- **G5:** 2020 349 = 0,91x la simulazione (382) OK; **2025 516 = 0,60x la simulazione (855): sotto la fascia 0,7-1,4x = formalmente NON passa, ma dal lato sicuro** (la simulazione scalava i report a 80.000 e sovrastimava i set di Wim che hanno lotto dinamico). Entrambi molto sotto il limite 986.
- **G6:** giorno peggiore -237 e -210 EUR (<= 400) OK.

## Previsioni: 6 su 8
P1 (>=15 set col lotto) giusta; P2 (Reaper 0,02, 40%) giusta (non e 0,02 fisso); P3 (MaxBotOro 0,01) giusta; P4 (DowCla 0,2) giusta; P5 (YenZoe 0,14) giusta; P6 (G2) giusta; P7 (DD 2025 fra 600 e 1.100, 50%) SBAGLIATA (516); P8 (nessun rifiuto margine, 80%) SBAGLIATA (1 rifiuto Reaper).

## Lettura e limiti
- I 16 set con lotto fisso funzionano col deposito 1.409 esattamente come simulato: sono pronti per il conto reale come set (da caricare uno alla volta, un solo magic ciascuno).
- ReapKiraGold NON e a lotto fisso: va tolto dal profilo o accettato con lotto dinamico (0,01-0,03; nel tester e il maggior contributo al DD: 246 e 291 EUR da solo). Senza Reaper il DD insieme scende a 254 / 346.
- Limiti: saldo chiuso, NESSUN flottante (il DD reale e piu alto, ordine di 1,5-2x), commissioni non incluse, 1 minuto (non tick), 2 anni soli con oro in rialzo (2020/2025), tutti i set oro correlati 0,4-0,6, set di terzi in campione, rischio di gap del lunedi. Il margine per tutti i set aperti insieme sul conto reale: circa 261 EUR (19%) per i 14 set oro a 0,01 + quelli piu grandi, da rileggere.
- Nessun consiglio su taglie: decide Claudio.
