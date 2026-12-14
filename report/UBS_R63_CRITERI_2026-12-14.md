# UBS R63 — ScalpTommy v2 (lotti x1,45) nel tester: criteri e previsioni (scritti PRIMA, 14/12/2026)

Contesto: R62 ha mostrato che i lotti v1 (2,7 / 5,4 / 9,0) danno solo 0,54-0,68x gli obiettivi di DD 3 / 6 / 10% su 80.000, perche il lotto reale scala circa inverso al prezzo del Dow (3,0-8,9 per StartLots 5,4). Fattore dal caso peggiore (2020-23, 0,67-0,68x): 1/0,68 = 1,47; arrotondato **x1,45 -> StartLots 3,9 / 7,8 / 13,0** (set `forward_demo/SCALPTOMMY_SET_V2`, cambia SOLO StartLots, verificato col diff; magic 994011/12/13 e commento invariati). Il fattore e scelto sul caso peggiore di R62, non sull'ottimo di nessuna finestra.
Passate: 4 set x 3 finestre = 12, deposito 80.000, nessun override di StartLots (la riga forza Risk=0 e il simbolo): `PROP_F`, `MEDIO_F`, `ALTO_F` = v2 con venerdi 20:30 BCM + hard SL 3395; `MEDIO_F21` = MEDIO v2 con FridayEnd 21:30 (file FTMO letto cosi com'e). Finestre uguali a R62: W1 `US30F_T` 1 minuto 2020-01..2023-12, W2 `US30F_T` 1 minuto 2024-01..2026-11-20, T tick reali `U30USD_T` 2025-01..2026-11-13. Riferimento R62 (F a v1): ops 632 / 440 / 273; PF 1,34 / 1,46 / 1,47-1,48; DD 2,02-1,61 / 4,04-3,25 / 6,80-5,47%.

## Cancelli (soglie invariate rispetto a R62)
1. **DD su 80.000** (equity, USD/80.000) PROP/MEDIO/ALTO_F: **0,7-1,3x l'obiettivo** 3 / 6 / 10% in tutte e 3 le finestre (9 casi); ordine PROP < MEDIO < ALTO; linearita netto MEDIO/PROP = 2,0 +-10% e ALTO/MEDIO = 1,67 +-10%.
2. **Peggior giorno chiuso:** ALTO <= 3%, MEDIO <= 2% su 80.000 in tutte le finestre.
3. **Tick:** PF MEDIO_F e ALTO_F >= 1,15 con >= 200 operazioni.
4. **Stesse entrate di R62:** operazioni entro +-2% di R62 (632 / 440 / 273) in tutti i set F (i lotti non cambiano i segnali; se calano, margine o lotto massimo); PF entro +-0,05 da R62.
5. **Venerdi:** posizioni a cavallo del weekend in ogni set F <= 2 per passata (solo festivi); MEDIO_F21 contro MEDIO_F (20:30): operazioni >= 98%, PF entro +-0,05, netto >= 90%, weekend <= 2.
6. **Lotto:** il lotto reale mediano = 0,85-1,00 x StartLots v2 nelle finestre 2024-26 (stessa scala di R62: 0,55-0,67x StartLots v1 x 1,45 = 0,80-0,97); riportato, non e un cancello.
Se un cancello cade: lo dico, non si cambiano soglie; un v3 dei lotti solo con una nuova riga.

## Previsioni (probabilita scritte prima)
P1 12/12 valide: 85%. P2 DD 0,7-1,3x in tutti i 9 casi F: 75%. P3 DD 2020-23 fra 0,9 e 1,1x l'obiettivo nei 3 profili: 60%. P4 linearita +-10% in tutte le finestre: 75%. P5 peggior giorno ALTO <= 3%: 92%; <= 1,5%: 60%. P6 PF tick MEDIO_F >= 1,40: 60%. P7 operazioni entro +-2% di R62 in tutti i F: 85%. P8 weekend <= 2 in tutti i set F: 80%. P9 MEDIO_F21 neutro (cancello 5): 70%. P10 DD ALTO_F nella finestra 2024-26 (W2 e T) >= 8,0%: 55%. P11 tutti i cancelli 1-5 passati: 55%.
Limiti dichiarati: set di terzi; V5 scelta dopo i risultati R61; 12-22% delle operazioni dura meno di 2 minuti; il tester non misura slippage ne richieste/giorno; il lotto reale dipende dal prezzo (DD in USD per StartLots instabile del 20-25% fra regimi); il simbolo provato (US30F_T / U30USD_T) ha punto 0,01 come US30.cash ma la versione FTMO non e provata sul feed FTMO.
