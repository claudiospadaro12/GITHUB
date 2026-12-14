# UBS R62 — ScalpTommy PROP/MEDIO/ALTO nel tester: risultati (14/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR62_20261214_2159`, parser `backtest_pipeline/ubs_r62_parse.py`, csv `report/UBS_NOTTE/RISULTATI_R62_2026-12-14.csv`. 15/15 passate valide (qualita 98-100%). Criteri e previsioni: `UBS_R62_CRITERI_2026-12-14.md` (scritti prima, soglie invariate).

## Tabella (deposito 80.000; W1 US30F_T 2020-23, W2 US30F_T 2024-26, T tick U30USD_T 2025-26)
| set | W1 PF/op/DD% | W2 PF/op/DD% | T PF/op/DD% | netto W1/W2/T | peggior giorno chiuso |
|---|---|---|---|---|---|
| PROP_F (2,7) | 1,34 / 632 / 2,02 | 1,46 / 440 / 1,65 | 1,48 / 273 / 1,61 | 9.106 / 8.300 / 5.645 | -0,27 / -0,21 / -0,21% |
| MEDIO_F (5,4) | 1,34 / 632 / 4,04 | 1,46 / 440 / 3,40 | 1,47 / 273 / 3,25 | 18.437 / 16.694 / 11.363 | -0,55 / -0,43 / -0,42% |
| ALTO_F (9,0) | 1,34 / 632 / 6,80 | 1,46 / 440 / 5,71 | 1,47 / 273 / 5,47 | 30.785 / 27.847 / 18.945 | -0,93 / -0,72 / -0,70% |
| MEDIO_H (solo hard SL) | 1,35 / 646 / 5,85 | 1,42 / 447 / 3,40 | 1,41 / 279 / 3,52 | 19.722 / 15.679 / 10.164 | -0,55 / -0,43 / -0,42% |
| MEDIO_N (nessuno dei due) | identico a MEDIO_H al centesimo in tutte e 3 le finestre | | | | |

## Cancelli
1. **Riproduzione di R61: FALLITO.** Operazioni identiche (646 / 447 / 279), PF W2 1,42 (1,43) e T 1,41 (1,39) ok, ma W1 1,35 contro 1,29 (+0,06 > 0,03). Il PF cambia perche i lotti sono diversi da 0,1 (vedi 2).
2. **Lotto = StartLots: FALLITO.** MEDIO (StartLots 5,4): lotto reale 3,0-8,9, mediana 4,8 (W1) / 3,6 (W2) / 3,4 (T); PROP 1,5-4,4, ALTO 5,0-14,8. Il lotto scala circa inverso al prezzo del Dow (piu grande quando e basso, 2020-22), come DowCla/NasLory. **In R61 "tutti 0,1" era un pavimento del lotto minimo (StartLots 0,1 scalato < 0,1 arrotondato a 0,1): la mia nota "lotto fisso" di R61 e ScalpTommy "lotto fisso come nei test" era sbagliata.**
3. **Hard SL neutro: PASSATO** (MEDIO_H = MEDIO_N al centesimo; il parametro e ridondante, come DowCla: gli ordini hanno gia SL/TP veri).
4. **Venerdi: PASSATO.** Operazioni 97,8 / 98,4 / 97,8%; PF F/H 0,99 / 1,03 / 1,04; netto F/H 93,5 / 106 / 112%; posizioni a cavallo del weekend in MEDIO_F: W1 2 (Venerdi Santo 02/04/2021, Black Friday 25/11/2022), W2 1 (Black Friday 28/11/2025), T 1 (stesso) = tutti festivi (FestiviGuard). Senza venerdi: 7 / 2 / 2 weekend. Il venerdi riduce il DD in W1 (4,04% contro 5,85%).
5. **DD su 80.000 0,7-1,3x l'obiettivo: FALLITO dal lato basso** (piu sicuro, lotti troppo piccoli): PROP 0,67 / 0,55 / 0,54x del 3%; MEDIO 0,67 / 0,57 / 0,54x del 6%; ALTO 0,68 / 0,57 / 0,55x del 10%. Ordine PROP < MEDIO < ALTO ok; **linearita ok** (MEDIO/PROP 2,02 / 2,01 / 2,01; ALTO/MEDIO 1,67 / 1,67 / 1,67).
6. **Peggior giorno chiuso: PASSATO** (ALTO max -0,93%, MEDIO max -0,55%; solo chiusure, flottante non misurato).
7. **Tick: PASSATO** (MEDIO_F PF 1,47 / 273 op, ALTO_F idem). Rapporto tick/1 minuto sulla stessa finestra 2025-26 non misurato qui (R61: T 1,39 con 279 op, W2 1,43).

## Previsioni (6/11)
P1 15/15 valide 85% **giusta**; P2 MEDIO_N riproduce R61 80% **sbagliata** (W1 +0,06); P3 lotto = StartLots 85% **sbagliata**; P4 hard SL neutro 70% giusta; P5 venerdi PF entro +-0,05 e op >= 97% 75% **sbagliata** (T 1,47 contro 1,41 = +0,06); P6 weekend <= 2 nei MEDIO_F e >= 3 in H/N a 1 minuto 65-70% **sbagliata** (W2 solo 2 in H/N); P7 DD 0,7-1,3x in tutti i 9 casi 80% **sbagliata** (tutti 0,54-0,68); P8 peggior giorno ALTO <= 3% 85% giusta; P9 linearita 80% giusta; P10 PF tick >= 1,25 65% giusta; P11 tutti i cancelli 45% giusta (non avvenuto).

## Lettura
- ScalpTommy regge su tutte e 3 le finestre (PF 1,34-1,48, 15/15 valide, tick 1,47 su 273 op): il set e **sicuro ma sottodimensionato**: i lotti v1 (2,7 / 5,4 / 9,0) danno solo il 54-68% del DD obiettivo. Nessun cancello di sicurezza (giorno peggiore, venerdi, hard SL) ha fallito.
- **Lotti v2 indicativi (non applicati, nuova riga per misurarli):** fattore ~1,45 sul caso peggiore (W1 = 0,67-0,68x): StartLots 3,9 / 7,8 / 13,0 danno DD W1 ~3 / 6 / 10% e W2/T ~2,4-2,6 / 4,9-5,2 / 8,1-8,3% (0,8x). Peggior giorno ALTO v2 ~1,3% chiuso. Il lotto reale resta variabile col prezzo: DD in USD per StartLots instabile del 20-25% fra regimi di prezzo.
- Limiti dichiarati: set di terzi; V5 scelta dopo i risultati R61; 12-22% delle operazioni dura meno di 2 minuti; il tester non misura slippage ne richieste/giorno; il simbolo provato (US30F_T / U30USD_T) ha punto 0,01 come US30.cash ma la versione FTMO (21:30) non e provata sul feed FTMO: controllare il lotto del primo ordine su US30.cash come per DowCla; correlazione con DowCla/NasLory <= 0,23 (14/12), con DowCla stesso mercato: giorno peggiore insieme non misurato; senza FestiviGuard 994011-13 la regola dei festivi non copre ScalpTommy.
