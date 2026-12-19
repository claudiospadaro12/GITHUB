# UBS R80 — ScalpTommy MEDIO: plateau del break-even (Exit_BE_start): criteri e previsioni (scritti PRIMA, 19/12/2026)

Contesto: R78 (18/12) ha provato Exit_BE_start 500/1000/1500/2000 su ScalpTommy MEDIO: 0/4 migliorativi col cancello stretto (il break-even taglia i vincenti: netto -2/-35%), ma il PF sale e il DD scende; il solo valore 2000 migliora netto/DD in tutte e 3 le finestre (netto/DD 7,19 / 8,18 / 4,96 contro 5,67 / 6,09 / 4,34 di C0). R80 chiede se 2000 e un punto isolato o un plateau, provando valori vicini e piu larghi: 1750, 2250, 2500, 3000, 4000 (piu il 2000 come controllo). Set: `ScalpTommy_MEDIO_F.set` (stesso zip UBS_R78_SET.zip), Exit_stop 2263, Exit_BE_extra_pips 0, 3 finestre come R78 (W1 US30F_T 1 minuto 2020-2023, W2 US30F_T 1 minuto 2024-26.11, T tick U30USD_T 2025-26.11), deposito 80.000 = 18 passate. C0 non rieseguito: valori di R78/R63 (W1 632 op PF 1,34 netto 26.628 DD 4.697; W2 440 op PF 1,46 netto 24.135 DD 3.960; T 273 op PF 1,48 netto 16.491 DD 3.796).

## Cancelli (scritti prima, soglie non modificabili dopo)
- **G0 controllo:** il 2000 di R80 riproduce il 2000 di R78 nelle 3 finestre (operazioni +-2%, PF +-0,03, netto +-3%). Se cade R80 non e giudicabile.
- **Gate A (rischio-corretto), per valore, in TUTTE e 3 le finestre:** PF >= PF(C0) - 0,05; netto/DD equity >= 1,10 x quello di C0; netto >= 75% di C0; peggior giorno chiuso non peggiore di C0.
- **Gate B (stretto di R78), riportato:** PF in W1 e T >= C0 + 0,10, PF in W2 >= C0 - 0,05, netto >= 90% in W1 e T, DD equity <= 1,1 x C0, peggior giorno non peggiore.
- **Plateau:** >= 4 dei 5 valori nuovi (esclusa la ripetizione del 2000) passano il gate A = altopiano reale; 2-3 = parziale; <= 1 = il 2000 era un picco isolato.
- **Coerenza per anno (7 anni solari 2020-2026, W1+W2 uniti):** rapporto netto / DD dei soli profitti chiusi nell anno, valore contro C0: migliora in >= 5 anni su 7.
- **Ipotesi di adozione** (non adozione): solo se plateau >= 4/5 E coerenza per anno >= 5/7 per il valore MEDIANO fra quelli che passano (non il PF massimo) E G0 ok. Anche allora nessun cambio al set vivo con posizioni aperte: solo a conto piatto, senza toccare magic ne commento (994012, `ScalpTommy MEDIO`), con la conferma di Claudio.

## Previsioni (probabilita scritte prima)
P1 G0 riproduce R78: 92%. P2 1750 e 2250 passano entrambi il gate A nelle 3 finestre: 35%. P3 >= 4/5 valori nuovi passano il gate A (altopiano): 12%. P4 >= 1 dei 5 passa il gate A: 55%. P5 >= 1 valore passa il gate B stretto: 10%. P6 il netto % di C0 in T non decresce all aumentare del valore (1750 -> 4000): 40%. P7 il PF in T di 4000 e sotto quello di 2000: 60%. P8 il valore mediano che passa ha >= 5/7 anni migliorati: 40%. P9 il DD equity in W1 dei valori >= 2500 e maggiore di quello del 2000 (3.484): 55%.

## Limiti dichiarati
Stesse finestre di R78 (non indipendenti; US30F_T prima del 2020 non usabile: FTMO 2019 su altro orologio): R80 misura regolarita (plateau) e coerenza per anno, NON e un fuori campione; il vero fuori campione e solo il forward. Un solo parametro per volta, set di terzi (V5 di R61), 1 minuto in W1/W2, il tester non misura slippage ne richieste/giorno (ogni spostamento del break-even e una modifica che conta nelle 2.000 richieste/giorno FTMO). Contatore prove ScalpTommy: 15 (R78) + 18 = 33.
