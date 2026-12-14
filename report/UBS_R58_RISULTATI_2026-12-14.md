# UBS R58 - risultati: LoryXau (G50561) e EmilyXau (longterm_O) PROP/MEDIO/ALTO nel tester (14/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR58_20261214_0917`, parser `backtest_pipeline/ubs_r58_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R58_2026-12-14.csv`. Criteri e previsioni scritti prima: `UBS_R58_CRITERI_2026-12-14.md`. **18/18 passate valide** (qualita 98% a 1 minuto, 100% a tick). XAUUSD H1, deposito 80.000, motore UBS 9.5. A = 2013-01..2015-12, B = 2020-01..2026-10 (1 minuto), T = tick 2025-01..2026-11-13.

## Tabella (PF / operazioni / DD equity su 80.000 / netto)
| Set | Profilo | A 2013-15 | B 2020-26 | Lotto reale mediano A / B (StartLots) |
|---|---|---|---|---|
| LoryXau | PROP | 1,13 / 368 / 2,45% / +1.323 | 1,95 / 819 / 1,58% / +14.168 | 0,24 / 0,15 (0,15) |
| LoryXau | MEDIO | 1,13 / 368 / 4,81% / +2.579 | 1,95 / 819 / 3,09% / +27.817 | 0,47 / 0,30 (0,29) |
| LoryXau | ALTO | 1,13 / 368 / 8,12% / +4.436 | 1,96 / 819 / 5,18% / +47.580 | 0,79 / 0,51 (0,49) |
| EmilyXau | PROP | 1,66 / 487 / 1,19% / +3.147 | 2,67 / 892 / 2,18% / +10.260 | 0,10 / 0,10 (0,10) |
| EmilyXau | MEDIO | 1,66 / 487 / 2,38% / +6.295 | 2,67 / 892 / 4,36% / +20.520 | 0,20 / 0,20 (0,20) |
| EmilyXau | ALTO | 1,66 / 487 / 4,05% / +10.702 | 2,67 / 892 / 7,41% / +34.883 | 0,34 / 0,34 (0,34) |
Controlli senza chiusura del venerdi (MEDIO_H): LoryXau A 1,20 / 376 op / +4.062, B 1,95 / 836 / +28.549; EmilyXau A 1,81 / 487 / +7.112, B 3,41 / 892 / +24.048. Tick MEDIO: LoryXau PF 1,82 / 177 op / DD 2,64% / +5.523 (R34C 1,79); EmilyXau PF 4,29 / 199 op / DD 0,87% / +7.754 (R34C 4,60).

## Cancelli (scritti prima, soglie non modificate)
1. **DD** (peggiore fra A e B) fra 0,5x e 1,6x dell'obiettivo 3/6/10%: LoryXau 0,82 / 0,80 / 0,81x (A) e 0,53 / 0,51 / 0,52x (B); EmilyXau 0,73 / 0,73 / 0,74x (B; in A 0,40x). Ordine PROP < MEDIO < ALTO rispettato. **PASSA** per entrambi (LoryXau B appena sopra 0,5).
2. **PF MEDIO >= 1,15 in A e in B:** EmilyXau 1,66 / 2,67 **PASSA**; **LoryXau A 1,13 < 1,15 = NON PASSA** (di 0,02; B 1,95).
3. **Venerdi:** 0 posizioni nel weekend fuori dalle festivita in tutti i set con venerdi: LoryXau 1 caso (31/12/2020 giovedi -> domenica), EmilyXau 2 (03/07/2014 vigilia del 4 luglio, 31/12/2020): sono casi FestiviGuard. **PASSA.** Senza venerdi (H) i weekend sono 8 + 15 (LoryXau) e 17 + 17 (EmilyXau).
4. **Tick:** PF >= 1,15 e >= 0,70 x R34C: LoryXau 1,82 (1,02x), EmilyXau 4,29 (0,93x), 177 e 199 operazioni. **PASSA.**
5. **Costo del venerdi (informativo):** LoryXau A PF -6% / netto -37%, B PF 0% / netto -3%; EmilyXau A PF -8% / netto -12%, B PF -22% / netto -15%.
6. **Peggior giorno chiuso ALTO** < 5%: LoryXau -3,73% (A) / -1,80% (B); EmilyXau -3,99% / -3,19%. Sotto il limite FTMO, senza flottante.

## Verdetto
**EmilyXau passa tutti i cancelli; LoryXau no (cancello 2, A 1,13 contro 1,15).** Nessuna soglia cambiata: LoryXau NON e promosso dalla regola scritta; tenerlo come candidato B e una decisione di Claudio (come ClauBigben, YenZoe). Nel 2013-15 (oro in calo) il vantaggio di LoryXau e quasi nullo: +2.579 in 3 anni a 6% di DD; il PF 1,13 e in linea col blocco B di R56 (1,27).

## Previsioni (7 giuste su 8)
P1 lotto reale diverso da StartLots in almeno uno (50%): **giusta**, LoryXau in A ~1,6x (lotto che scala col prezzo; in B = StartLots), EmilyXau fisso. P2 DD MEDIO B in 0,5-1,6x (60%): giusta (LoryXau 0,515). P3 LoryXau >= 1,15 in A e B (45%): giusta (non avvenuto). P4 EmilyXau (50%): giusta. **P5 il venerdi toglie < 10% di PF in entrambi (70%): sbagliata** (EmilyXau B -22%). P6 solo festivita (65%): giusta. P7 un ALTO oltre il 5% (40%): giusta (non avvenuto). P8 tick (55%): giusta.

## Limiti
Set di terzi in campione (IS Wim 2012-23; G80xxx 2023-24); tutto oro (corr. 0,4-0,5 con le altre gambe oro); LoryXau ha il lotto che scala col prezzo (2013 = 1,6x StartLots: il DD in A e in % del conto ma i lotti v1 non sono uniformi); DD a risoluzione di chiusura barra a 1 minuto; il tick copre solo 2025-26 con oro in forte rialzo; versione `FTMO/` 21:30 non provata; magic 993xxx da aggiungere a FestiviGuard prima dell'uso. Non rende i trade unici. Nessun consiglio su taglie.
