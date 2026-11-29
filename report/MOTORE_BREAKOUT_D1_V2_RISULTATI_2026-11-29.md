# Motore di breakout giornaliero NOSTRO, famiglia 2: risultati (29/11/2026)
Criteri e addendum: `MOTORE_BREAKOUT_D1_V2_CRITERI_2026-11-29.md`. Script: `backtest_runner/simulatore/motore_breakout_d1_v2.py` (griglia), `_val.py` (plateau), `_null.py` (controllo casuale), `_ho.py` (hold-out + stress costi). Dati: `MOTORE_BREAKOUT_D1_V2_GRIGLIA/PLATEAU_NULL/HOLDOUT_2026-11-29.csv`. Oro M1 FTMO 2004-26, un trade al giorno, uscita a fine giornata o SL/TP, costo 0,35 USD.

## Esito (contatore prove 108 + 64 = 172)
| Cancello | Esito |
|---|---|
| IS 2004-14 PF >= 1,30 e OOS 2015-22 >= 1,20, >= 100 op, anni+ >= 60% | **45 / 64 celle** (PF IS mediano 1,59, OOS 1,34) |
| Plateau (>= 70% vicini PF IS >= 1,10) | 45 / 45 |
| Controllo casuale CORRETTO (stessi giorni, minuto e direzione casuali, 100 ripetizioni, rango >= 95) | **45 / 45 a rango 100** (PF casuale mediano 1,03, 95 percentile 1,15-1,45; reale 1,4-2,4) |
| Hold-out 2023-26 (aperto UNA volta sulle 45) | **41 / 45 con PF >= 1,20** (mediano 1,66; le 4 sotto: N10 filtro con SL 1,0, PF 1,07) |
Il primo controllo casuale era degenere (rango 40-61, non informativo): corretto prima di vedere il secondo risultato, dichiarato nell'addendum.

## Cosa fa la differenza
Filtro 'range di ieri < 0,8 ATR14' (compressione): PF IS mediano 1,33 senza, 2,00 con (previsione P4 giusta). Break-even: 1,59 senza, 1,58 con (neutro; P5 'peggiora' SBAGLIATA). Livello: pivot forza 3 (mediana PF IS 1,95) > pivot 2 > N10 > N20. Previsioni P1 25%, P2 12%, P3 7%: tutte e tre realizzate (probabilita' mie molto basse: sorpresa, quindi sotto verifica sotto).

## Cella di riferimento (scelta DOPO, post hoc, perche' resiste meglio ai costi): P3, filtro compressione, SL 1,0 ATR, TP 3R, senza BE
346 operazioni in 23 anni (~15/anno), media +0,15 R, R totale +50,9, DD massimo 5,2 R, serie perdente massima 9. PF IS 2,04 / OOS 1,70 / HO 2,39 (con riempimento al gap realistico: stop riempito all'apertura se questa supera il livello). Anni positivi 20 su 23; hold-out long PF 1,89 (30 op) e short 3,40 (25 op): non e' il solo rialzo dell'oro. Stress costi: con 1,0 USD per operazione PF 1,62 / 1,46 / 2,21; con 2,0 USD PF IS 1,2 / OOS 1,1 / HO 1,9. Gap realistico: PF IS 2,17 -> 2,04 (P3), 1,42 -> 1,31 (P2 non filtrato).

## Limiti (da dichiarare)
1. **Un solo mercato (oro FTMO) e una sola fonte dati M1**; nessun fuori campione su altro feed. 172 prove: la cella di riferimento ha media +0,147 R, dev. standard 0,59, 346 operazioni -> **t = 4,6** (oltre la soglia 3 di Harvey-Liu-Zhu, ma la cella e' scelta post hoc fra 45 correlate: il vero test e' un altro mercato/feed).
2. Simulatore a barre da 1 minuto: ordine SL/TP nella stessa barra (SL vince), nessuno slippage dello stop se non nello stress; **non e' ancora un EA provato nel tester a tick** (come CPI M5: i tick hanno smentito il minuto).
3. Poche operazioni (~15 all'anno): per una prop a +10% i tempi sono lunghi; la stima vera richiede il simulatore challenge.
4. Il filtro e la scelta della cella sono post hoc dopo la famiglia 1; l'hold-out e' stato aperto una volta e NON si ritocca nulla.
5. Correlazione con GoldenZoe/GoldJack (entrambe oro): non misurata.

## Prossimi passi (in ordine, tutti in sola lettura/tester, nessun consiglio su taglie)
(a) t-statistica e IC sulla cella di riferimento; (b) trasferibilita' senza cambiare parametri su Nasdaq/S&P M1 2010-26 e DAX/Dow (ATR, costo proporzionale, orologio da diagnosticare): se regge e' un secondo vero fuori campione; (c) correlazione giornaliera/mensile con GoldenZoe e GoldJack; (d) EA nostro `ABTG_*` in MQL5 (ordini OCO con SL/TP in ATR) e prova a tick reali BCM 2024-26 (riga per il PC); (e) simulatore challenge 80.000.
