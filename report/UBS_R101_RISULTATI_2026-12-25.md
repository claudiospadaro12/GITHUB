# UBS R101 RISULTATO: DowCla MEDIO con StartLots 3 contro 4 (25/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR101_20261225_1923`, parser `backtest_pipeline/ubs_r101_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R101_2026-12-24.csv`. Criteri e previsioni scritti prima in `UBS_R101_CRITERI_2026-12-24.md`. 4/4 passate valide (qualita 98% a 1 minuto, 100% a tick).

| Passata | Op | PF | Netto | DD equity su 80k | Peggior giorno | Lotto min/mediano/max |
|---|---|---|---|---|---|---|
| L4W (StartLots 4, 1 minuto 2020-26) | 295 | 2,76 | +26.510 | 6,79% | -2,83% | 2,2 / 3,2 / 6,4 |
| L3W (StartLots 3) | 295 | 2,77 | +19.847 | 4,97% | -2,09% | 1,6 / 2,4 / 4,8 |
| L4T (tick 2025-26) | 103 | 2,00 | +6.524 | 4,35% | -2,61% | 2,2 / 2,5 / 3,2 |
| L3T | 103 | 2,01 | +4.893 | 3,21% | -1,90% | 1,6 / 1,8 / 2,4 |

## Cancelli
- G0 controllo = R29 (295 op PF 2,76 +26.510; tick 103 op PF 2,00 +6.524): **passa al centesimo**.
- G1 operazioni uguali (295/295, 103/103): **passa**.
- G2 PF +-0,08: differenza +0,01 in W e T: **passa**.
- G3 netto L3/L4: W 0,749, T 0,750 (banda 0,65-0,85): **passa**.
- G4 DD L3/L4: W 0,731, T 0,739 (banda 0,65-0,85): **passa**.
- G5 peggior giorno L3 <= L4 e <= 2,5% in W: -2,09% contro -2,83%: **passa**.
- G6 weekend: stessi residui di L4 (W: 02/04/2021 e 02/04/2026 = Venerdi Santo; T: 02/04/2026), solo festivi noti: **passa**.
- Lotto mediano L3/L4: W 0,75, T 0,72 (atteso 0,72-0,78): **passa**.

## Previsioni
P1-P7 giuste, P8 (tutti i cancelli G1-G5 passano, 45%) **sbagliata**: e avvenuta. **7/8.**

## Lettura
Con StartLots 3 il tester si comporta come 0,75x: stesse operazioni e stesso PF, netto, DD e giorno peggiore scalano di circa 0,75. **Nessun trade evitato o invertito**: e solo un riscalamento lineare, come per PROP/MEDIO/ALTO. StartLots 3 e quindi un'opzione provata per DowCla MEDIO (DD su 80k 4,97% in 2020-26, 3,21% a tick).

## Limiti e prossimo passo
- Il cambio su un set vivo si fa solo a conto piatto, senza toccare magic e commento (984012), e la decisione e di Claudio. Un set FTMO `DowCla_MEDIO_FTMO` con StartLots 3 non e ancora preparato (riga di preparazione da fare solo su richiesta).
- Risultato tester a 1 minuto/tick, un solo regime (Dow in rialzo), nessuno slippage; il rapporto 0,75 vale per i profitti chiusi. Nessun consiglio su taglie.
