# Monte Carlo della flotta con lo slippage misurato (21/12/2026)

Criteri e previsioni scritti prima: `MONTECARLO_FLOTTA_CRITERI_2026-12-21.md`. Script `backtest_runner/simulatore/montecarlo_flotta.py`, dati `MONTECARLO_FLOTTA_DATI_2026-12-21.csv` (6 gambe) e `MONTECARLO_FLOTTA_SENZA_ORO_DATI_2026-12-21.csv` (4 gambe, senza Emily e Stefy: scenario aggiunto DOPO aver visto il primo risultato, post hoc). 5.000 percorsi per cella, blocchi di 4 settimane intere dal 04/01/2021 al 31/07/2026, challenge 80k fase 1 (+10%, 5% giornaliero, 10% totale, Guardian 4,7%/9,5%), limite 600 giorni.

## 1. Flotta a 6 gambe (Emily, Stefy PROP, YenZoe, DowCla, Jack, Artu Tsla MEDIO) a lotti come testati (K=1)
| Slippage (x1 = misura live) | Passate | Fallite | Non finite | Mediana giorni (10-90 pct) | Profitto 12 mesi (5 / 50 / 95 pct) |
|---|---|---|---|---|---|
| x0 (report del tester a 1 minuto) | 99,9% | 0,1% | 0% | 101 (53-186) | +14.500 / +26.800 / +39.200 |
| x0,25 | 99,3% | 0,5% | 0,3% | 130 (64-264) | +7.600 / +19.800 / +32.500 |
| x0,5 | 94,6% | 2,7% | 2,8% | 179 (75-393) | +400 / +13.000 / +25.800 |
| x0,75 | 73,3% | 14,0% | 12,7% | 225 (88-479) | -6.400 / +6.400 / +19.400 |
| x1 | 38,9% | 43,1% | 18,0% | 227 (89-477) | -13.400 / -300 / +13.300 |
| x2 | 0,4% | 99,5% | 0,1% | - | -43.000 / -27.600 / -11.800 |

K=1,5 (lotti x1,5): a x0 99,6% in 66 giorni; a x0,5 92,6% in 108 giorni con 7,0% di fallite; a x1 47% passate e 51% fallite; il Guardian scatta in 4-9% dei percorsi.

## 2. Da dove viene il costo (netto 2021-07/2026 per gamba, EUR)
| | x0 | x0,5 | x1 | x2 |
|---|---|---|---|---|
| GoldenEmily | +48.165 | +5.521 | -37.123 | -122.410 |
| StefyGold | +16.443 | -3.729 | -23.901 | -64.244 |
| YenZoe | +17.898 | +13.623 | +9.348 | +799 |
| DowCla | +20.849 | +19.934 | +19.018 | +17.188 |
| JackTsla | +22.723 | +19.296 | +15.870 | +9.017 |
| ArtùTsla | +23.206 | +18.849 | +14.491 | +5.776 |

**Il risultato dipende quasi tutto dalle due gambe oro UBS con ordini stop (Emily e Stefy): ogni entrata paga lo slippage, il loro guadagno medio per operazione e dello stesso ordine.** Le altre 4 gambe restano positive anche a x1 (+59.000 in 5,6 anni) e a x2 (+33.000).

## 3. Fleet senza le due gambe oro UBS (4 gambe, post hoc)
x0: 99,3% in 173 giorni; x0,5: 97,5% in 201; x1: 93,5% in 226 con 0,9% di fallite e 5,7% non finite; x2: 71,8% in 289 giorni con 6,1% di fallite e 22% non finite. K=1,5: x1 94,6% in 142 giorni, 4,1% fallite, Guardian in 8,4% dei percorsi. Profitto 12 mesi a x1: 5 pct +600, mediana +10.500.

## 4. Lettura onesta
- **Quale slippage e realistico?** Il x1 e la media di 6 fill d'oro (3 nello stesso spike del 09/12, +7,94 USD/oz il peggiore), applicata a report a 1 minuto che hanno slippage zero. Il tester a tick contiene gia ~0,54 USD/oz (R81): sottraendolo il resto vale ~x0,78; con la mediana (1,7 USD/oz) ~x0,7. **L'intervallo di lavoro e quindi x0,5-0,75: 73-95% di passate, mediana 180-225 giorni invece di 101, fallite 3-14%.** Il x1 e il x2 sono scenari di stress, non stime centrali.
- **Con questa flotta lo slippage conta piu dello sizing:** passare da x0 a x0,5 raddoppia circa i giorni; K=1,5 li accorcia del 40% ma porta le fallite dal 3% al 7% (x0,5).
- **Limiti:** solo 6 gambe (mancano Zoe, Artu, ClauBigben, GoldichiClau, NasLory); oro in rialzo 2021-26; serie a chiusura (nessun flottante: il Guardian e il 5% giornaliero scatterebbero un po' prima); slippage misurato su 1-6 fill per strumento; commissioni FTMO non rifatte; un solo regime (il bootstrap non crea un ribasso). Spread Tesla: differenza di 0,17 USD/azione a giro rispetto ai 13 punti del test.
- **Cosa conferma dell'utente:** esecuzione peggiore sulle prop che erode il vantaggio. Cosa non conferma: lui parla di stop non eseguiti (non misurato da noi: i nostri stop sono stati eseguiti con slippage piccolo sull'uscita, oro 0,32 USD/oz).

## 5. Previsioni: 3 su 6
P1 giusta (60%: x1 toglie 61 punti), P2 giusta (65%: giorni 101 -> 227), P3 sbagliata (40%: a K=1,5 x1 fallisce il 51%), P4 sbagliata (35%: a x2 le passate sono 0,4%), P5 sbagliata (40%: 5 percentile a 12 mesi -13.400 a x1), P6 giusta (35%: Guardian 8% a K=1,5 x1, non 20%). Le previsioni erano troppo ottimiste sulla tenuta delle gambe oro con ordini stop.

## 6. Cosa suggerisce (nessun consiglio su taglie)
1. Il dato che manca e lo slippage vero a tick delle gambe oro: piu fill dalla challenge (oggi 6 d'oro) e la correzione di cosa il tester a tick include gia. 2. Verificare dal vivo, per ogni EA, il guadagno medio per operazione contro lo slippage medio: Emily e Stefy sono sotto osservazione. 3. Le gambe con edge piu grande per operazione (DowCla, YenZoe, Tesla) sono quelle che reggono. 4. Per l'oro, ordini limit o ingressi a mercato con tolleranza invece di stop puri sono un'ipotesi da misurare (non testata).
