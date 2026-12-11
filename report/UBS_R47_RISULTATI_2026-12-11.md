# UBS R47 - 5 set del pacchetto di Ba Sa, risultati (11/12/2026, zip `ANNO_ORO_GRADINI_UBSR47_20261211_0816`, parser `backtest_pipeline/ubs_r47_parse.py`, dati `UBS_NOTTE/RISULTATI_R47_2026-12-11.csv`)
17/17 passate valide (0 KO: `225JPY`, `225JPY_EXT`, `D30EUR_T` rispondono). Set consegnati cosi come sono, deposito 80.000, lotto fisso (JP225 1, DE40 1, EURUSD 0,1: i valori in USD/EUR sono minuscoli, contano PF e numero di operazioni). Criteri e previsioni: `UBS_R47_CRITERI_2026-12-10.md`.

| Passata | Qualita | PF | Op | Anni + | Weekend* |
|---|---|---|---|---|---|
| JP225 **C01** A (1 min 2024-26) | 99% | 1,19 | 450 | 3/3 | 23 |
| C01 T (tick 2025-26) | 100% | 1,04 | 413 | 1/2 | 21 |
| C01 X (EXT 2019-20, spread 0) | 3% | 0,89 | 218 | 0/2 | 57 |
| JP225 **C11** A | 99% | 1,27 | 273 | 2/3 | 22 |
| C11 T | 100% | 1,19 | 244 | 1/2 | 18 |
| C11 X | 3% | 1,98 | 154 | 2/2 | 18 |
| JP225 **C15** A | 99% | 1,25 | 246 | 1/3 | 23 |
| C15 T | 100% | 1,32 | 218 | 1/2 | 19 |
| C15 X | 3% | 1,79 | 130 | 2/2 | 18 |
| DE40 **C03x** W (orig.) A | 97% | 1,00 | 35 | 2/3 | 3 |
| W T | 99% | 0,87 | 31 | 1/2 | 3 |
| S (-1 h) A | 97% | 1,33 | 80 | 1/3 | 0 |
| S T | 99% | 1,36 | 70 | 1/2 | 0 |
| EURUSD **C16** E1 2004-11 | 100% | 3,00 | 276 | 6/7 | 19 |
| E2 2012-19 | 100% | 2,68 | 414 | 7/8 | 56 |
| E3 2020-26 | 99% | 4,10 | 424 | 5/7 | 44 |
| ET tick 2025-26 | 100% | 18,35 | 114 | 2/2 | 9 |
*posizioni aperte a cavallo del sabato (D1/H1 senza chiusura del venerdi).

## Cancelli
- **JP225 C11 e C15 PASSANO G1** (A PF >= 1,20 con >= 100 op; tick >= 1,15 con >= 50 op; rapporto tick/1 min 0,94 e 1,06 >= 0,75) e hanno G2 positivo (X 1,98 / 1,79, solo relativo). **C01 NO** (A 1,19, tick 1,04).
- **DE40 C03x: NON giudicabile.** Con l'orologio originale (W) PF 1,00 / 0,87 su 31-35 operazioni; con -1 ora (S) 1,33 / 1,36 su 70-80 operazioni (S fallisce G1 per il numero di operazioni 80 < 100 nel 1 minuto, il tick con 70 op e 1,36). Differenza W-S 0,33-0,49 > 0,30: **l'orologio conta**, ma 26 mesi con 31-80 operazioni non permettono di giudicare; unire W e S per stagione (regola G4) non e stato fatto: servirebbe la quota di operazioni per stagione sulle passate.
- **EURUSD C16: passa G3** (E1/E2/E3 PF 2,68-4,10 con 276-424 op, anni positivi 71-88%, tick 18,35 con 114 op). **Ma NON e un set nuovo:** confrontato col `DaytradePro_EURUSD` di Wim, 139 dei 158 parametri in comune sono IDENTICI (SL 300 / TP 100, stesso motore S/R, stop virtuali con hard SL 0); cambiano identita, magic 510016, commento e parametri di portafoglio. E' il Daytrade Pro EURUSD risalvato da Ba Sa (J008 in R9/R11: PF tick 11,7-38,9). Valgono i limiti gia noti: stop virtuali senza hard SL, 19-56 posizioni a cavallo del weekend per anno (non Friday-safe), set fuori flotta (Daytrade Pro) finche non passa i cancelli del weekend.

## Previsioni: 1 su 8 giuste
P1 almeno 1 passa (30%): avvenuto = sbagliata. P2 JP225 al massimo uno (60%): ne passano due = sbagliata. P3 X < 1,10 per >= 2 su 3 (55%): solo C01 = sbagliata. P4 W/S differiscono > 0,30 (45%): avvenuto = sbagliata. P5 EURUSD passa E1+E2+E3 (40%): avvenuto = sbagliata. P6 almeno una KO (50%): 0 KO = sbagliata. P7 rapporto tick/1 min JP225 < 0,9 (60%): mediana 0,94 = sbagliata. P8 weekend JP225 (80%): giusta (18-23 posizioni per passata).

## Limiti
- **JP225 e in gran parte IN CAMPIONE:** Ba Sa ha ottimizzato su 2021-25 (nome della sua passata); BCM ha il Nikkei nativo solo dal 26/09/2024, quindi A e T sono quasi tutti dentro il suo IS (fuori solo il 2026). X (2019-20) e fuori campione ma con qualita 3%, spread 0 e orologio non diagnosticato: solo confronto relativo, e C01 la' perde (0,89).
- **Weekend:** 18-23 posizioni a cavallo del sabato per passata (8-9% delle operazioni): non Friday-safe, non per FTMO Standard senza chiusura del venerdi; ok solo in Challenge/Verification.
- **Costi/lotto:** lotto fisso 1 su 225JPY = importi minuscoli; spread/commissioni reali pesano di piu con lotti piccoli: i PF vanno ripetuti con set nostri (lotti da profilo) prima di qualunque uso.
- Set di terzi scelti da un mese di gara, una sola finestra con indici in rialzo, un solo edge (C01/C11/C15 sono lo stesso motore).

## Cosa resta possibile (decide Claudio)
JP225 C11 e C15 sono i soli candidati nuovi: prossimi passi in ordine = varianti nostre +-20% con cancello di famiglia (stile R31), correlazione con la flotta, versione Friday-safe + hard SL, nome/magic propri PRIMA dell'uso. EURUSD C16 resta Daytrade Pro (fuori flotta). DE40: non giudicabile, nessun passo. Nessun consiglio su taglie.
