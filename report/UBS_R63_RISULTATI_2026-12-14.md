# UBS R63 — ScalpTommy v2 (lotti x1,45) nel tester: risultati (14/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR63_20261214_2231`; parser `backtest_pipeline/ubs_r63_parse.py`; dati `report/UBS_NOTTE/RISULTATI_R63_2026-12-14.csv`. Criteri e previsioni scritti prima: `UBS_R63_CRITERI_2026-12-14.md`. 12/12 passate valide (qualita 98 / 99 / 100%). Deposito 80.000, StartLots 3,9 / 7,8 / 13,0, venerdi 20:30 BCM + hard SL 3395.

## Risultati (DD = equity USD / 80.000)
| set | finestra | op | PF | netto | DD % | DD / obiettivo | lotto mediano | peggior giorno chiuso | weekend |
|---|---|---|---|---|---|---|---|---|---|
| PROP_F | W1 2020-23 | 632 | 1,34 | +13.286 | 2,93 | 0,98x | 3,5 | -0,40% | 2 |
| PROP_F | W2 2024-26 | 440 | 1,46 | +11.924 | 2,45 | 0,82x | 2,6 | -0,31% | 1 |
| PROP_F | T tick 2025-26 | 273 | 1,47 | +8.147 | 2,33 | 0,78x | 2,4 | -0,30% | 1 |
| MEDIO_F | W1 | 632 | 1,34 | +26.628 | 5,87 | 0,98x | 7,0 | -0,80% | 2 |
| MEDIO_F | W2 | 440 | 1,46 | +24.135 | 4,95 | 0,83x | 5,3 | -0,63% | 1 |
| MEDIO_F | T | 273 | 1,48 | +16.491 | 4,74 | 0,79x | 4,9 | -0,61% | 1 |
| ALTO_F | W1 | 632 | 1,34 | +44.527 | 9,81 | 0,98x | 11,65 | -1,34% | 2 |
| ALTO_F | W2 | 440 | 1,45 | +40.228 | 8,27 | 0,83x | 8,8 | -1,04% | 1 |
| ALTO_F | T | 273 | 1,47 | +27.452 | 7,92 | 0,79x | 8,2 | -1,02% | 1 |
| MEDIO_F21 | W1 | 638 | 1,38 | +29.989 | 5,87 | 0,98x | 7,0 | -0,80% | 2 |
| MEDIO_F21 | W2 | 443 | 1,42 | +22.736 | 4,95 | 0,83x | 5,3 | -0,63% | 1 |
| MEDIO_F21 | T | 277 | 1,42 | +15.063 | 4,74 | 0,79x | 4,9 | -0,61% | 2 |

Weekend nei set F = solo festivi: Venerdi Santo 02/04/2021, Black Friday 25/11/2022 e 28/11/2025 (casi FestiviGuard). MEDIO_F21 T: in piu il 13/06/2025 (short aperto ven 19:27, chiuso lun 00:36).

## Cancelli
1. **DD 0,7-1,3x in 9 casi: PASSA** (0,78-0,98x); ordine PROP < MEDIO < ALTO ok; linearita netto MEDIO/PROP 2,00-2,02, ALTO/MEDIO 1,67 in tutte le finestre: PASSA.
2. **Peggior giorno chiuso: PASSA** (ALTO max -1,34%, MEDIO max -0,80%).
3. **Tick PF >= 1,15 con >= 200 op: PASSA** (1,47-1,48, 273 op).
4. **Stesse entrate di R62: PASSA** (operazioni identiche 632 / 440 / 273; PF entro +-0,01; il netto sale x1,44-1,46 come il lotto).
5. **Venerdi: PASSA per i set F; FALLISCE per MEDIO_F21** (tick: PF 1,42 contro 1,48 = -0,06 oltre il limite 0,05; weekend non festivo il 13/06/2025). Causa probabile (lettura mia, coerente con l'orario di chiusura): d'estate il Dow BCM chiude prima delle 21:30 server (la posizione e rimasta aperta fino a lunedi 00:36), quindi un FridayEnd a 21:30 BCM non scatta. **Non riguarda il file FTMO**: 21:30 ora FTMO = 19:30 BCM (ora legale USA) o 20:30 BCM (solare), cioe l'orario gia provato con F (20:30, 0 casi non festivi) e con R28 su YenZoe.
6. Lotto (riportato): mediano 0,90x StartLots nel 2020-23 e 0,63-0,68x nel 2024-26 (scala col prezzo del Dow); la mia aspettativa 0,85-1,00 nel criterio era sbagliata (il 1,45 e gia in StartLots, il rapporto lotto/StartLots resta quello di R62).

**Verdetto: i set v2 PROP / MEDIO / ALTO con venerdi 20:30 passano i cancelli 1-4 e il 5 per la parte F; il cancello 5 di MEDIO_F21 cade e lo dichiaro (nessuna soglia cambiata).** DD in finestra 2020-23 ~ obiettivo (0,98x), nel 2024-26 0,78-0,83x (lotto piu piccolo a prezzo piu alto): fattore non ritoccato (nuova riga solo se Claudio la vuole).

## Previsioni
P1 12/12 valide (85%): giusta. P2 DD 0,7-1,3x nei 9 casi (75%): giusta. P3 W1 0,9-1,1x (60%): giusta (0,98). P4 linearita +-10% (75%): giusta. P5 peggior giorno ALTO <= 3% e <= 1,5% (92 / 60%): giusta. P6 tick PF MEDIO_F >= 1,40 (60%): giusta (1,48). P7 operazioni +-2% (85%): giusta. P8 weekend <= 2 nei F (80%): giusta. **P9 MEDIO_F21 neutro (70%): sbagliata. P10 DD ALTO_F in W2 e T >= 8,0% (55%): sbagliata (W2 8,27%, T 7,92%). P11 cancelli 1-5 tutti passati (55%): sbagliata (F21).** Punteggio 8/11.

## Limiti
Set di terzi (Sander), V5 scelta dopo R61; edge piccolo (PF 1,34-1,48), 12-22% delle operazioni dura < 2 minuti (18 / 12 / 22% nei F); il tester non misura slippage ne richieste/giorno; DD in USD per StartLots instabile del 20-25% fra regimi; peggior giorno solo sui chiusi; versione `FTMO/` (US30.cash, 21:30 FTMO) non provata sul feed FTMO; 3 weekend festivi coperti solo se FestiviGuard ha i magic 994011-13 (non nei default, da aggiungere a `InpMagicOro`).
Nessun consiglio su taglie: decide Claudio. Nome e magic congelati (ScalpTommy 994011-13).
