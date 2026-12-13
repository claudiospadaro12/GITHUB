# UBS R56 — blocchi storici A 2004-2011 e B 2012-2019 per 4 set oro del pacchetto TMGM (13/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR56_20261213_1914`, 8/8 passate valide (XAUUSD H1, 1 minuto, deposito 100.000, 0,1 lotti, qualita storico 96% in A e 98% in B). Parser `backtest_pipeline/ubs_r56_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R56_2026-12-13.csv`. Criteri e previsioni scritti prima: `UBS_R56_CRITERI_2026-12-13.md`.

| Set | A 2004-11 PF / op / DD | B 2012-19 PF / op / DD | Anni positivi A+B | T (R34C) | C (R34C) |
|---|---|---|---|---|---|
| G80388 | 2,59 / 915 / 0,59% | 1,61 / 1.130 / 1,03% | 16/16 | 3,01 | 2,19 |
| G80482 | 2,28 / 820 / 0,98% | 1,56 / 1.006 / 0,97% | 16/16 | 2,70 | 2,12 |
| G50561 | 1,66 / 859 / 1,63% | 1,27 / 1.025 / 1,17% | 16/16 | 1,79 | 1,94 |
| Zairex_longterm_O | 1,32 / 1.057 / 2,35% | 1,60 / 1.253 / 1,67% | 13/16 (2004, 2005, 2018 negativi) | 4,60 | 3,39 |

## Verdetto sui cancelli (PF >= 1,15 in A e B con >= 30 op, T e C >= 1,15, anni positivi >= 70%, DD <= 10%)
**4 set su 4 passano.** Anni positivi: 13/16 = 81% per longterm_O sui soli A+B (gli anni di C non sono nel CSV di R34C; anche nel caso peggiore resta sopra 56%, ma la soglia 70% su A+B+C per longterm_O non e verificata alla lettera).

## Identita del file con l'inventario (diagnostica)
- G80388: 2.045 operazioni contro 2.014 di R3 (+1,5%), G80482 1.826 contro 1.803 (+1,3%), G50561 1.884 contro 1.848 (+2,0%): **stesso file** dell'inventario sul 2004-2019; la differenza di R34C (tick 3,01 contro 3,33) e della finestra (2025-01..2026-11-13 contro 2025-26 intero), non del set.
- longterm_O: file del pacchetto, PF 1,32 / 1,60 coerente col 1,35-1,75 di R20 (2013-22) ma non identico all'inventario `MT5_longterm_O` (1,97 / 1,99 in R3-era): **versione diversa**, tenuta come set nuovo.

## Previsioni (4/6 giuste)
P1 tutti e 4 passano A e B (65%): giusta. P2 G50561 passa A e B (55%): giusta (B 1,27, il piu debole). P3 longterm_O >= 1,5 in A e B (60%): SBAGLIATA (A 1,32). P4 G80388 B piu debole di A (75%): giusta (1,61 contro 2,59). P5 operazioni di G80388 e G80482 entro +-10% di R3 (40%): avvenuta, quindi SBAGLIATA. P6 almeno un set cade in B (35%): non avvenuta, giusta.

## Limiti da tenere
- Tutto oro, stessa famiglia di set Wim/community (correlazione fra G80388/G80482 gia nota 0,55): **non sono scorrelati dalla flotta oro**; pesano come gambe oro.
- G80388/G80482/G80480: IS dichiarato 2023-24, quindi 2004-2019 e fuori campione vero; per longterm_O l'IS non e noto (pacchetto Zairex: tuning 2021-2024 per i set comunitari, da non assumere per questo file).
- 1 minuto a H1 gonfia il PF sui set veloci (fattore mediano 1,24, code fino a 3x): i blocchi A e B sono un limite superiore del PF vero.
- Set di terzi: nessuna promozione automatica a flotta; per i set nostri servono varianti, PROP/MEDIO/ALTO con venerdi + hard SL, nome di Claudio PRIMA dell'uso.
- G80388 e G80482 sono gia stati trattati in R19 (varianti nostre: G80482 6/6, G80388 2/6); nuovi per le varianti: G50561 e longterm_O.

## Prossimi (decide Claudio)
R57 = varianti nostre +-20% di G50561 e longterm_O (stile R35), poi set PROP/MEDIO/ALTO per i set promossi. Nessun consiglio su taglie.
