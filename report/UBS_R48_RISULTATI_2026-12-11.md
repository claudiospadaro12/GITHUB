# UBS R48 - varianti nostre di JP225 C11 e C15 (Ba Sa): risultati (11/12/2026, zip `ANNO_ORO_GRADINI_UBSR48_20261211_1110`, parser `backtest_pipeline/ubs_r48_parse.py`, dati `UBS_NOTTE/RISULTATI_R48_2026-12-11.csv`)
42/42 passate valide (0 KO; qualita 1 minuto 99%, tick 100%, X 3%). Criteri e previsioni scritti prima: `UBS_R48_CRITERI_2026-12-11.md`. Lotto fisso 1, deposito 80.000 (i valori in USD sono minuscoli: contano PF e operazioni).

**Controlli riprodotti al centesimo** (C11 A 273 op / 1,27, T 244 / 1,19; C15 A 246 / 1,25, T 218 / 1,32 = R47).

## C11 (JP225 H1) - NON promosso: 0 varianti su 6 utilizzabili
| Var | A PF/op | T PF/op | X PF/op | ingressi comuni 5 min (A/T) | weekend A/T | DD equity 80k A/T |
|---|---|---|---|---|---|---|
| V0 | 1.27/273 | 1.19/244 | 1.98/154 | 100% / 100% | 22 / 18 | 0.24% / 0.24% |
| V1 | 1.29/268 | 1.14/240 | 2.14/153 | 79% / 79% | 17 / 14 | 0.19% / 0.20% |
| V2 | 1.27/271 | 1.09/243 | 2.12/153 | 81% / 80% | 16 / 13 | 0.19% / 0.27% |
| V3 | 1.15/308 | 0.99/275 | 2.10/177 | 85% / 86% | 21 / 18 | 0.27% / 0.36% |
| V4 | 1.12/290 | 1.03/263 | 1.64/173 | 78% / 80% | 29 / 24 | 0.25% / 0.31% |
| V5 | 1.30/273 | 1.10/244 | 2.17/153 | 81% / 81% | 16 / 13 | 0.21% / 0.29% |
| V6 | 1.25/303 | 1.07/272 | 2.00/170 | 92% / 91% | 16 / 13 | 0.27% / 0.32% |

A regge (4 varianti su 6 con PF >= 1,20, mediana 1,26 contro 1,27), ma il **tick 2025-26 no**: PF 0,99-1,14 in tutte le varianti, contro 1,19 del controllo (soglia assoluta 1,15). Il PASSA di R47 per C11 era al margine (tick 1,19 contro 1,15): bastano piccoli spostamenti per perderlo. X (spread 0, qualita 3%) resta alto in tutte (1,64-2,17), ma e solo relativo.

## C15 (JP225 H1) - PROMOSSO: 5 varianti su 6 utilizzabili
| Var | A PF/op | T PF/op | X PF/op | ingressi comuni 5 min (A/T) | weekend A/T | DD equity 80k A/T |
|---|---|---|---|---|---|---|
| V0 | 1.25/246 | 1.32/218 | 1.79/130 | 100% / 100% | 23 / 19 | 0.41% / 0.27% |
| V1 | 1.39/244 | 1.18/221 | 1.93/137 | 83% / 85% | 20 / 18 | 0.19% / 0.22% |
| V2 | 1.41/281 | 1.40/249 | 1.31/141 | 85% / 87% | 18 / 16 | 0.21% / 0.19% |
| V3 | 1.43/254 | 1.36/228 | 2.41/138 | 76% / 77% | 18 / 16 | 0.18% / 0.19% |
| V4 | 1.21/288 | 1.17/261 | 2.05/172 | 80% / 82% | 28 / 24 | 0.25% / 0.28% |
| V5 | 1.16/271 | 1.11/243 | 1.93/153 | 86% / 88% | 23 / 20 | 0.38% / 0.34% |
| V6 | 1.34/252 | 1.30/225 | 2.36/132 | 83% / 85% | 19 / 16 | 0.21% / 0.21% |

V1-V4 e V6 passano A e T; V5 cade (A 1,16 e T 1,11). Mediana tick delle varianti 1,24 contro 1,32 del controllo (le varianti non migliorano il tick: miglior scarto +0,08, V2); in A la mediana sale (1,37 contro 1,25: in campione, IS di Ba Sa 2021-25). X 1,31-2,41 in tutte.

## Previsioni: 6 su 8 giuste
P1 C11 promosso (45%): non avvenuto = giusta. P2 C15 promosso (40%): avvenuto = sbagliata. P3 entrambi (25%): non avvenuto = giusta. P4 controllo riprodotto (85%): giusta. P5 mediana tick varianti sotto il controllo per entrambi (65%): avvenuto = giusta. P6 almeno una variante batte il controllo di >= 0,10 PF tick (55%): non avvenuto (C11 max -0,05, C15 max +0,08) = sbagliata. P7 mediana ingressi comuni >= 70% (75%): avvenuto (80-85%) = giusta. P8 almeno una variante con X < 1,0 (45%): non avvenuto (minimo 1,31) = giusta.

## Letture e limiti
- **Unicita:** gli ingressi del controllo ritrovati nelle varianti (stessa direzione, entro 5 minuti) sono 68-92% (mediana 81-85%): come R19/R31/R35, le varianti +-20% NON rendono i trade unici. R48 misura solo robustezza.
- **Weekend:** 13-29 posizioni a cavallo del sabato per passata (FridayEnd 23:59 del set originale): non Friday-safe. Serve la versione con chiusura del venerdi e hard SL prima di FTMO Standard.
- **In campione:** IS di Ba Sa 2021-25; BCM nativo dal 26/09/2024; X (2019-20) ha qualita 3% e spread 0. Una sola famiglia (C11/C15/C01 = stesso motore), un solo regime con Nikkei in rialzo.
- **Costo:** lotto 1 su 225JPY: il netto e minuscolo; spread/commissioni reali pesano di piu con taglie piccole.
- Non misurati: correlazione con la flotta, versione Friday-safe + hard SL, controllo con ingressi casuali.

## Cosa resta possibile (decide Claudio)
C15 e l'unico set JP225 con plateau (5/6): se lo vuoi, prossimi passi in ordine = nome tuo PRIMA dell'uso, set PROP/MEDIO/ALTO con hard SL e chiusura del venerdi (lotti da profilo, DD obiettivo 3/6/10% su 80.000), prova nel tester, correlazione con la flotta, `JP225.cash` su FTMO (contratto e tick size da leggere). C11 chiuso. Nessun consiglio su taglie.
