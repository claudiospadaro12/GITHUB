# UBS R32 - risultati: set nostri Nas100L (nas100_H1_L) con chiusura del venerdi (07/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR32_20261207_0854`, 7/7 passate valide (qualita 100% al minuto, 99% tick reali). Parser `backtest_pipeline/ubs_r32_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R32_2026-12-07.csv`. Criteri e previsioni: `UBS_R32_CRITERI_2026-12-07.md` (non modificati). Deposito 80.000, NASUSD_T H1.

| job | PF | op | netto | DD equity USD | DD su 80k | lotto med / max | peggior giorno* | weekend residui |
|---|---|---|---|---|---|---|---|---|
| PROP_F (1 min) | 1,56 | 184 | 9.156 | 3.148 | 3,94% | 3,4 / 4,6 | -1,36% | 1 |
| MEDIO_F (1 min) | 1,56 | 184 | 18.642 | 6.450 | 8,06% | 6,9 / 9,4 | -2,82% | 1 |
| ALTO_F (1 min) | 1,56 | 184 | 31.141 | 10.754 | 13,44% | 11,6 / 15,6 | -4,74% | 1 |
| MEDIO_H (solo hard SL) | 1,71 | 198 | 24.911 | 6.395 | 7,99% | 6,9 / 9,4 | -2,82% | 3 |
| MEDIO_F21 (venerdi 21:30) | 1,67 | 186 | 21.787 | 5.711 | 7,14% | 6,9 / 9,4 | -2,82% | 1 |
| MEDIO_H tick | 1,31 | 171 | 10.217 | 6.431 | 8,04% | 6,8 / 9,4 | -2,85% | 3 |
| MEDIO_F tick | 1,25 | 158 | 7.791 | 6.481 | 8,10% | 6,8 / 9,4 | -2,85% | 1 |

*Peggior giorno = somma delle operazioni chiuse nel giorno / 80.000 (NON include il flottante: il vero minimo intragiornaliero e piu basso).

## Cancelli
1. **Linearita + hard SL neutro: FALLISCE alla lettera.** Hard SL neutro sulle operazioni (MEDIO_H 198 op = controllo 198; tick 171 = 171). Ma PF 1,71 contro 1,64 (+0,07 > 0,05) e DD 6.395 contro 84,24 x 57 = 4.802 (x1,33, fuori +-10%). Causa: **il lotto reale NON e StartLots**: controllo sempre 0,1 lotti; MEDIO parte da 8,6 (ott. 2024) e scende a 5,7 (nov. 2026) = il lotto scala col prezzo del Nasdaq (piu alto il prezzo, meno lotti), non e un errore. Servono lotti v2 (come R23 -> R24).
2. Chiusura del venerdi: **PASSA.** 1 solo residuo = Black Friday 28/11/2025 (chiusura anticipata del Nasdaq prima delle 20:30). MEDIO_F / MEDIO_H: PF 0,91 (>= 0,80), operazioni 93% (>= 85%); il venerdi costa -25% di netto.
3. DD su 80.000: **PASSA** PROP 3,94 / MEDIO 8,06 / ALTO 13,44 = 1,31x / 1,34x / 1,34x gli obiettivi 3/6/10% (fra 0,5x e 1,6x), ordine rispettato.
4. Peggior giorno: **PASSA** (chiuso): ALTO -4,74% (< 5%, ma solo 0,26 punti di margine e senza flottante), MEDIO -2,82% (< 4%).
5. Tick MEDIO_F: **PASSA** 158 op, PF 1,25 (>= 1,15), rapporto con MEDIO_H tick 1,25/1,31 = 0,95 (>= 0,75).
6. Orario FTMO: **PASSA** MEDIO_F21 contro F 20:30: PF 1,67/1,56 (+7%), operazioni 186/184. Il set `FTMO/` con 21:30 vale sul feed BCM.

## Previsioni (4/8 giuste)
P1 sbagliata (linearita no), P2 sbagliata (lotto = 1,5 x StartLots a inizio finestra, 1,0 a fine), P3 sbagliata di poco (rapporto PF 0,91 contro 0,90 previsto), P4 giusta, P5 giusta, P6 sbagliata (4,74%), P7 giusta, P8 giusta.

## Correzione importante sul weekend di R31
Il "15-19% di operazioni nel weekend" di R31 (e la durata mediana) veniva da un accoppiamento ingresso/uscita in sequenza, sbagliato quando ci sono piu posizioni aperte insieme. Con il volume aperto realmente a cavallo del sabato: **senza chiusura del venerdi 3 weekend in 26 mesi (29/08/2025, 12/09/2025, 28/11/2025), con la chiusura 1 (festivita)**. Non e una quota dell'1-4% di operazioni calcolata a mano: e il numero di weekend con posizioni aperte. Le altre misure di weekend fatte con quel metodo (se altre) sono da ricontrollare.

## Lettura e limiti
- I set Friday-safe funzionano e costano circa -9% di PF e -25% di netto. Il set `FTMO/` 21:30 e equivalente.
- **Lotti v1 troppo alti di ~1,33x:** correzione indicativa (non applicata) PROP 2,8 -> 2,1, MEDIO 5,7 -> 4,2, ALTO 9,5 -> 7,0 (fattori 0,76 / 0,74 / 0,74 = obiettivo / DD osservato). Poiche il lotto scala col prezzo, se il Nasdaq scende i lotti salgono: il DD per lotto non e stabile (come K014..K064, R23).
- Un solo edge (varianti di R31 non indipendenti), finestra 26 mesi con indici in rialzo, tick 2025-26 PF 1,25-1,31, set di Wim, simbolo FTMO `US100.cash` e orario non verificati, flottante non incluso, correlazione mensile con DowCla fino a 0,64: non sommare Dow e Nasdaq senza simulare il giorno peggiore insieme.
- Nome provvisorio `Nas100L`: da scegliere PRIMA dell'uso (commento e magic 985011-13 non si cambiano a set attivo). Nessun consiglio su taglie.
