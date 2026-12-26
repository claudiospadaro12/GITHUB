# Petrolio: controllo con ingressi casuali (26/12/2026)

Criteri e previsioni scritti prima: `PETROLIO_NULL_CRITERI_2026-12-26.md`. Script `backtest_runner/simulatore/oil_null.py` (+ `oil_sim.c`, `oil_data.py`; si compila con `gcc -O2 -shared -fPIC`), dati `UBS_NOTTE/PETROLIO_NULL_DATI_2026-12-26.csv`. Prezzi M1 Dukascopy 2012-2026 (bid), 300 estrazioni per controllo, 10 barili, spread 0,049. Le uscite sono un MODELLO approssimato (stop e target in % dell'ATR giornaliero, trailing dello stop; niente TrailTP, filtri notizie, MaxTrades).

## 1. Fedelta del modello (cancello FD: PF entro +-0,30 dal tester e correlazione per operazione >= 0,50)
| set | operazioni | PF tester | PF modello | correlazione | FD |
|---|---|---|---|---|---|
| P19 | 752 | 1,32 | 1,17 | 0,49 | NO (corr. 0,494) |
| P20 | 1.707 | 1,30 | 1,40 | 0,30 | NO |
| P21 | 1.321 | 1,40 | 1,51 | 0,12 | NO |
| P24 | 1.384 | 1,41 | 1,34 | 0,44 | NO |
| P35 | 485 | 1,30 | 1,15 | 0,52 | **si** |
| X2 | 1.723 | 1,41 | 1,22 | 0,21 | NO |

**Solo P35 e giudicabile.** Per gli altri 5 il modello non riproduce le singole uscite (correlazione 0,12-0,49): i numeri che seguono sono informativi, non un verdetto.

## 2. Controlli casuali
| set | PF modello (ingressi reali) | N1 giorno+verso casuali: media / 95 perc. / rango | N2 solo verso casuale: media / 95 perc. / rango |
|---|---|---|---|
| P19 | 1,17 | 0,87 / 1,02 / 99,7% | 0,82 / 0,93 / 100% |
| P20 | 1,40 | 0,81 / 0,94 / 100% | 0,83 / 0,94 / 100% |
| P21 | 1,51 | 0,95 / 1,11 / 100% | 1,01 / 1,13 / 100% |
| P24 | 1,34 | 0,96 / 1,09 / 100% | 0,95 / 1,08 / 100% |
| **P35** | **1,15** | **0,99 / 1,18 / 92,3%** | **1,04 / 1,19 / 86,7%** |
| X2 | 1,22 | 1,01 / 1,16 / 99,3% | 0,93 / 1,04 / 100% |

## 3. Verdetto (alla lettera dei criteri)
- **Nessun set e "oltre il caso" secondo il cancello scritto:** i 5 set con rango >= 95 in N1 e N2 non passano FD, quindi non hanno verdetto; **P35, l'unico giudicabile, ha rango 92% (N1) e 87% (N2), sotto il 95% richiesto: NON supera il controllo.**
- Lettura dei numeri informativi: ingressi a caso con le stesse uscite danno PF 0,8-1,0 (il costo dello spread consuma), mentre gli ingressi reali dei 5 set veloci stanno ben sopra (PF modello 1,17-1,51). La direzione scelta dal set vale piu del caso, ma N2 e un test debole: i set entrano nell'istante di una rottura, quindi il verso della rottura continua per un po e batte un verso casuale quasi per costruzione. Non dimostra che i livelli scelti abbiano valore predittivo.
- P35 (D1, 34 ore di tenuta mediana): il PF del modello (1,15) e sotto quello del tester (1,30); confrontato con il tester il rango sarebbe ~99%, ma e un confronto non previsto dai criteri e non vale come verdetto.

## 4. Previsioni
P1 FD per >= 4 set 50%: no, 1 su 6 (sbagliata). P2 P24 oltre il 95 percentile di N1 50%: si, rango 100% (giusta, senza FD). P3 P35 oltre il 95 percentile di N1 45%: no, 92% (giusta). P4 >= 4 set superano C3 30%: si numericamente (5 set), ma nessuno passa FD (sbagliata). P5 PF medio casuale N1 < 1,00 per i giudicabili 65%: P35 0,99 (giusta). P6 rango N2 < rango N1 per >= 4 set 65%: solo P35 (sbagliata). P7 P20 rango piu basso tra i giudicabili 40%: P20 non e giudicabile e ha rango 100% (giusta). **4 giuste su 7.**

## 5. Limiti
- Il modello delle uscite ignora TrailTP e i filtri; con correlazione 0,12-0,49 per operazione non riproduce 5 set su 6: serve il significato esatto di `TrailTP` (e dei filtri) per un controllo valido su tutti.
- Ingressi casuali a mercato all'apertura del minuto, i reali sono ordini stop a un livello. Un solo feed (Dukascopy), spread fisso, nessun slippage, 2020 solo da ottobre.
- **Il controllo non cambia lo stato dei set: nessuno e promosso ne in categoria B.** Il costo resta il punto debole (R111, bootstrap): P24 e P35 i piu robusti.
