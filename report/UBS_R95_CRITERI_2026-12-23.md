# UBS R95 — DowMax v2 (lotti x1,10) nel tester: criteri e previsioni (scritti PRIMA, 23/12/2026)

Contesto: R94 (`UBS_R94_RISULTATI_2026-12-23.md`) ha mostrato che con i lotti v1 (2,81 / 5,62 / 9,36) il DD su 80.000 e 0,85x l'obiettivo 3/6/10% nel 2020-23 ma 0,67-0,68x nel 2024-26 (il lotto reale scala col prezzo del Dow: 0,87x StartLots nel 2020-23, 0,62-0,66x dal 2024). Fattore x1,10 = compromesso dichiarato: porta il 2024-26 a ~0,75x (sopra la banda 0,7) senza spingere oltre il limite il peggior giorno ALTO del 2020-23 (-4,26% x 1,10 = -4,69%, a 0,01 punti dal 4,7%: **il cancello sul peggior giorno e al limite per costruzione**). StartLots v2 = **3,09 / 6,18 / 10,30**; set `forward_demo/DOWMAX_SET_V2` (+ `FTMO/`), cambia SOLO StartLots (verificato col confronto riga per riga contro R94); magic 996011-13 e commento invariati.

Passate: 4 set x 3 finestre = 12, deposito 80.000, lotti dei set (la riga forza solo `Risk=0` e il simbolo): `PROP_F`, `MEDIO_F`, `ALTO_F` = v2 con venerdi 20:30 BCM + hard SL 57987; `MEDIO_F21` = MEDIO v2 con FridayEnd 21:30 (file FTMO letto cosi com'e). Finestre uguali a R94: W1 `US30F_T` 1 minuto 2020-01..2023-12, W2 `US30F_T` 1 minuto 2024-01..2026-11-20, T tick reali `U30USD_T` 2025-01..2026-11-13. Stima 1-2 ore. Riferimenti R94 (set F): PROP/MEDIO/ALTO W1 80 op PF 1,67/1,68/1,68, DD 2,54/5,10/8,51%; W2 53 op PF 1,74, DD 2,02/4,08/6,82%; T 29 op PF 2,25/2,26/2,26, DD 1,07/2,20/3,70%; peggior giorno W1 -1,27/-2,54/-4,26%.

## Cancelli (soglie invariate rispetto a R94)
1. **DD su 80.000** (equity USD/80.000) PROP/MEDIO/ALTO_F in W1 e W2: **0,7-1,3x l'obiettivo** 3 / 6 / 10% (6 casi; T riportato, non cancello); ordine PROP < MEDIO < ALTO; netto MEDIO/PROP = 2,0 +-10% e ALTO/MEDIO = 1,67 +-10% in W1 e W2.
2. **Scala dai v1:** netto e DD di ogni set F entro 1,10 x R94 +-10% (cioe 0,99-1,21x) in W1 e W2 (il lotto scala linearmente; fuori banda = margine/arrotondamento del lotto).
3. **Peggior giorno chiuso su 80.000** in tutte le finestre: PROP <= 2%, MEDIO <= 3,5%, ALTO <= 4,7% (= Guardian; FTMO 5%). Se ALTO supera 4,7% lo dico e ALTO non va su FTMO senza Guardian.
4. **Stesse entrate di R94:** operazioni entro +-2% di R94 in ogni set F e finestra; PF entro +-0,05 da R94.
5. **Tick:** MEDIO_F e ALTO_F T con PF >= 1,15 e >= 20 operazioni.
6. **Venerdi:** posizioni a cavallo del sabato <= 2 per passata nei set F (solo festivi); MEDIO_F21 contro MEDIO_F (20:30): operazioni >= 95%, PF >= 0,90x, netto >= 85%, weekend <= 2.
7. **Lotto:** lotto reale mediano / StartLots riportato (R94: 0,87 / 0,66 / 0,62x), non e un cancello.
Se un cancello cade: lo dico, non si cambiano soglie.

## Previsioni (probabilita scritte prima; <50% avvenuto = sbagliata, >=50% non avvenuto = sbagliata)
P1 12/12 valide: 90%. P2 DD 0,7-1,3x in tutti i 6 casi W1/W2 (cancello 1 DD): 70%. P3 linearita del netto +-10% (cancello 1): 70%. P4 scala dai v1 0,99-1,21x (cancello 2): 80%. P5 peggior giorno ALTO <= 4,7% in tutte le finestre: 45%. P6 peggior giorno PROP <= 2% e MEDIO <= 3,5%: 90%. P7 operazioni entro +-2% di R94: 85%. P8 PF entro +-0,05 da R94: 70%. P9 tick MEDIO_F e ALTO_F PF >= 1,15 con >= 20 op: 85%. P10 weekend <= 2 nei set F: 90%. P11 MEDIO_F21 passa il cancello 6: 55%. P12 tutti i cancelli 1-6 passati: 20%.
Limiti dichiarati: set di terzi, V1 scelta dopo R93 e fattore x1,10 scelto dopo R94 (regola scritta dopo i risultati: compromesso, non ottimizzazione); edge piccolo e quasi tutto 2026; 19-25% operazioni sotto i 2 minuti; il tester non misura slippage ne richieste/giorno; il simbolo provato ha punto 0,01 (come US30.cash), sul `U30USD` nativo BCM le distanze in punti varrebbero 10x; la versione FTMO (21:30, `US30.cash`) non e provata sul feed FTMO. Contatore prove Dow: R92 32 + R93 24 + R94 15 + R95 12.
