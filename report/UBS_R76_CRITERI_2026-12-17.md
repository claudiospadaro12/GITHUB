# UBS R76: pacchetto `ustec_16_smooth` di black_taurus, criteri e previsioni scritti PRIMA dei numeri

**Cosa si misura.** 16 set USTEC (Nasdaq) postati da black_taurus il 10/11/2026 nella chat UBS di Telegram, creati con "KRustEngine UBS Discovery Platform" (strumento di terzi), motore S/R (Run_Strategy 1), timeframe D1, H12, H8 x2, H6 x2, H4 x4, H2 x2, H1 x4. Formato compatto: 74 parametri nel file, gli altri prendono il default dell'EA 9.5 (non e detto che coincidano con quelli di black_taurus). Dichiarato da lui: portafoglio "ustec_smooth" PF 1,16, DD flottante circa 20%, rischio per trade % diverso per ogni set (0,18-0,40), "standard backtest con spread flottante del broker". Nessun risultato per singolo set. Mai misurato da noi. Stesso mercato di NasLory.

**Come.** Set cosi come consegnati, override solo `Risk=0`, `StartLots=0.1`, `ForceSymbol` = clone; deposito 100.000, EA UBS 9.5, principale BCM chiuso.
- **M** = 1 minuto 2024.01.01-2026.11.13 su `NASUSD_T` (storico nativo dal 26/09/2024).
- **T** = tick reali 2025.01.01-2026.11.13 su `NASUSD_T`.
- **X** = 1 minuto 2020.01.01-2022.12.31 su `NASUSD_F_T` (storico NY importato, spread fisso 1,80, qualita non verificata, set in punti non scalato al prezzo: solo confronto relativo, non e un cancello).
- Grafico: D1, H4, H1 dove il periodo e ammesso dal tester; i set H2, H6, H8, H12 girano con grafico H1 e il timeframe scritto nel set (`ST1_Timeframe`). Che l'EA legga il timeframe dal set e non dal grafico NON e verificato: lo controllo dal numero di operazioni (P3).
- 48 passate, stima 6-10 ore.

## Cancelli (per set), come R31/R50/R64
| | set lenti (P01-P06: D1, H12, H8, H6) | set veloci (P07-P16: H4, H2, H1) |
|---|---|---|
| G0 operazioni | M >= 30 e T >= 15 | M >= 100 e T >= 50 |
| G1 | PF T >= 1,15 | PF T >= 1,15 |
| G2 | PF M >= 1,20 | PF M >= 1,20 |
| G3 | PF T / PF M >= 0,75 | PF T / PF M >= 0,75 |

Un set "utilizzabile" passa G0-G3. **Pacchetto promosso se >= 4 set su 16 sono utilizzabili.** Passare = candidato al secondo giro (varianti nostre, correlazione con NasLory/DowCla, venerdi/hard SL, nome); NON promozione a flotta. X, quota di operazioni nel weekend e durata mediana sono riportati ma non sono cancelli. Nessuna soglia viene cambiata dopo i numeri.

## Previsioni (probabilita scritte prima; punteggio: <50% accaduta = sbagliata, <50% non accaduta = giusta, >=50% non accaduta = sbagliata)
- **P1** (65%): al massimo 4 set su 16 passano tutti i cancelli.
- **P2** (60%): PF mediano M dei 16 set < 1,30.
- **P3** (80%): il timeframe e quello del set: mediana delle operazioni M dei 4 set H1 (P13-P16) > 3 volte la mediana dei 6 set lenti (P01-P06).
- **P4** (40%): almeno 8 set su 16 cadono sul rapporto T/M (G3).
- **P5** (60%): PF mediano X (2020-22) < PF mediano M.
- **P6** (70%): nei set lenti (P01-P06) almeno meta delle operazioni attraversa un weekend.
- **P7** (55%): almeno un set veloce (P07-P16) ha PF M >= 1,50.
- **P8** (35%): il pacchetto e promosso (>= 4 utilizzabili).

## Limiti dichiarati
Set di terzi scelti da chi li posta (selezione), periodo di costruzione ignoto, un solo mercato in rialzo nel 2024-26, strumento KRustEngine non verificabile, formato a 74 parametri con default dell'EA (se la 9.5 ha default diversi dalla build di black_taurus i risultati non sono confrontabili con i suoi), 1 minuto che gonfia i set veloci (misurato 1,2-2,7x sui set H1/H4), tetto MaxLots 99. Nessuna decisione sulla flotta.
