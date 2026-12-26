# Petrolio: calibrazione di TrailTP e delle unita del trailing, controllo con ingressi casuali v2 (26/12/2026)

Criteri e previsioni scritti prima nell'ADDENDUM di `PETROLIO_NULL_CRITERI_2026-12-26.md`. Script `backtest_runner/simulatore/oil_calib.py` + `oil_sim2.c`, dati `UBS_NOTTE/PETROLIO_NULL_V2_CALIBRAZIONE_2026-12-26.csv` e `PETROLIO_NULL_V2_VALIDAZIONE_2026-12-26.csv`.

## 1. Calibrazione sui blocchi a-b-c (2012-2020), correlazione per operazione media su 6 set
| unita del trailing SL | TrailTP: non modellato (T0) | T1 (in perdita, stesse unita) | T2 (in perdita, x 0,01 USD) |
|---|---|---|---|
| U1 % ATR | 0,387 | 0,389 | **0,400** |
| U2 valore x 0,01 USD | 0,387 | 0,399 | 0,399 |
| U3 valore x 0,001 USD | 0,240 | 0,155 | 0,238 |
| U4 % della distanza dello stop | 0,364 | 0,364 | 0,377 |
Scelta (regola scritta): **U1 + T2**, a un soffio da U2 + T1 e U2 + T2 (0,399). Nessuna combinazione supera 0,40: **il modello non spiega ancora le uscite reali** (la mediana di durata resta molto piu lunga della reale: P21 1.009 minuti contro 51, P24 885 contro ~410, P19 202 contro 84).

## 2. Validazione sui blocchi d e k (2021-2026), cancello FD (PF entro +-0,30 e correlazione >= 0,50)
| set | n | PF tester | PF modello | correlazione | FD |
|---|---|---|---|---|---|
| P19 | 366 | 1,37 | 1,20 | 0,494 | NO |
| P20 | 750 | 1,21 | 1,08 | 0,343 | NO |
| P21 | 594 | 1,28 | 1,19 | 0,286 | NO |
| P24 | 607 | 1,47 | 1,24 | 0,500 | NO (corr. 0,4996 sotto 0,50 per un soffio; PF modello 1,24 contro 1,47) |
| P35 | 219 | 1,09 | 0,94 | 0,559 | si |
| X2 | 750 | 1,50 | 1,16 | 0,300 | NO |
In validazione FD passa per **1 set su 6** (P35), con qualsiasi delle 12 combinazioni al massimo 2 (U4 + T2: P24 e P35).

## 3. Verdetto
**Il controllo con ingressi casuali NON e eseguibile con i dati attuali** (regola scritta: se nessuna combinazione porta almeno 3 set su 6 a FD in validazione, si dichiara non eseguibile e si chiede il manuale UBS). Quindi non si rifanno N1 e N2 e non c'e nuovo verdetto: resta quello del primo giro (nessun set oltre il caso; P35, l'unico giudicabile, rango 92% / 87%).
Previsioni: P8 la combinazione scelta modella TrailTP (T2) 60%: si (giusta); P9 FD per >= 4 set in validazione 40%: no, 1 (giusta); P10 e P11 non valutabili (controlli non rifatti).

## 4. Cosa serve per procedere
Le uscite reali sono molto piu rapide del mio modello: manca un meccanismo di uscita che non conosco (nei set P21 c'e `Exit_HL_trailingSL_timeframe` = M1 con countback 0; ci sono i filtri `NFP/IR/CPI` che chiudono pendenti, `Exit_Timing`, le candele di conferma, stop virtuali con ritardo). Strade:
1. **Il manuale UBS** (`ultimate-breakout-manual_2.pdf`, 40 pagine, V9.8, letto il 30/11 ma non nel repo): sezioni sulle uscite (Exit_Timing, TrailSL, TrailTP, HL trailing) e unita dei parametri.
2. **Una prova nel tester su un solo set** (P21 o P19 a 1 minuto 2024-26 su `USOILD_T`) con TrailSL, TrailTP e HL-trailing spenti uno alla volta, per vedere quale cambia la durata e il profitto. Riga da preparare.
Nessun set e promosso ne in categoria B.
