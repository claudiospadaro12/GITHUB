# 1 Step 80k con perdita massima TRAILING e Consistency 50% (27/12/2026)

Criteri e previsioni scritti prima: `CHALLENGE_1STEP_80K_CALO_CRITERI_2026-12-26.md` (ADDENDUM 3). Script `backtest_runner/simulatore/c1t_sim.c`, `c1t_drive.py`, `c1t_an.py`. Dati: `CHALLENGE_1STEP_80K_TRAILING_BEAR_OUTPUT_2026-12-27.txt`, `..._RALLY_OUTPUT_...txt`, `..._BEAR_TOP300_...csv`, `..._RALLY_TOP300_...csv`.

**Cosa e stato rifatto:** gli stessi test del 26-27/12 (calo 2021-22: 39 partenze, 227.656 varianti; rialzo 2024-26: 57 partenze, 464.090 varianti; slippage A nessuno, B medio, C 90 percentile) con le regole vere del 1 Step: perdita massima **trailing** (limite = saldo di fine giorno piu alto meno 10%, solo in salita), **Consistency 50%** per passare (giorno migliore <= meta del profitto, altrimenti si continua), giornaliero 3%, Guardian 2,8% e Guardian totale 0,5% sopra il limite.

**Controllo del simulatore:** in modalita statica riproduce il test del 27/12 (nel calo 13.300 varianti ammesse, identico; passate/fallite/aperte identiche su 4.400 casi controllati).

## Risultato in una riga
Nel **rialzo** le regole vere cambiano quasi niente (ammesse 161.171 contro 162.282, completate in C 78,4% contro 83,4%). Nel **calo** il trailing fa fallire le combinazioni piu aggressive: ammesse 11.746 contro 13.300 (-12%), e le due combinazioni "robuste" piu spinte del rialzo (R1, R2) passano da poche a molte fallite. La **migliore** combinazione del calo resta identica (97% completate in C, 159 giorni).

## Effetto di ciascuna regola (media su tutte le varianti con 0 fallite statiche in C)
| Finestra | Quota completata in C: statico | solo trailing | solo consistency | trailing + consistency | Fallite medie in TC |
|---|---|---|---|---|---|
| Calo (32.348 varianti) | 28,3% | 26,9% | 23,2% | 22,0% | 3,44 su 39 |
| Rialzo (288.379 varianti) | 96,7% | 95,9% | 96,7% | 95,9% | 0,53 su 57 |

- **Il trailing aggiunge fallite** (calo: da 0,38 a 1,65 su 39 in A, da 25,1 a 29,9 in C): un ritracciamento del 9,5% dal massimo ora ferma la sfida anche se il conto e ancora sopra il vecchio limite statico.
- **La consistency non aggiunge fallite ma ritarda o blocca i passaggi:** nel calo l'obiettivo +10% e raggiunto senza passare (consistency non rispettata) in media in 0,12 / 0,41 / 0,30 partenze su 39 (A/B/C); nel rialzo mai (0 su 57), perche i passaggi arrivano in 67-95 giorni con molti giorni piccoli e il giornaliero 3% limita il giorno migliore.

## Le combinazioni "robuste" del rialzo, nel calo (passate / non finite / fallite su 39)
| Combinazione (Zoe/Artu) | Scenario | Statico | Trailing + consistency |
|---|---|---|---|
| R1 LoryDaq P + DowCla P + DowMax M + ScalpTommy A (1,3/0,9) | A | 36/0/3 | 24/0/15 |
| | B | 31/5/3 | 15/2/22 |
| R2 LoryDaq P + DowCla P + ScalpTommy A + JackTsla P (1,3/0,9) | B | 35/4/0 | 35/4/0 |
| | C | 3/31/5 | 1/4/34 |
| R3 LoryDaq P + DowCla P + ScalpTommy M + JackTsla M + ArtuTsla P (0,9/0) | A, B, C | 33/6/0, 27/12/0, 1/38/0 | invariato |
| R4 LoryDaq P + DowCla P + ScalpTommy M + JackTsla M (0,9/0,9) | A, B, C | 39/0/0, 31/8/0, 1/38/0 | invariato |
| **Migliore del calo:** LoryDaq P + ScalpTommy A + YenZoe P + JackTsla M (0/0,9) | A, B, C | 39/0/0, 39/0/0, 38/1/0 | **invariato** (mediana 93 / 114 / 159 giorni) |

**Nel rialzo** R1-R4 e la migliore restano 57/57 passate con 0 fallite in tutti gli scenari, mediane invariate (67-95 giorni).

## Classifica con le regole vere
- **Giorno peggiore flottante <= 2,5%:** 6.983 ammesse nel calo (statico 7.473); la migliore e la stessa di prima (LoryDaq PROP + ScalpTommy ALTO + YenZoe PROP + JackTsla MEDIO, Artu 0,9: 97% completate in C, 159 giorni, DD chiuso 9,1%). Con NasLory al posto di LoryDaq: 95% in 136 giorni.
- **Giorno peggiore <= 2,0% e DD chiuso <= 5%:** 881 ammesse (uguali al statico) ma la migliore scende dal 74% (130 giorni) al **69% (194 giorni)**: NasLory MEDIO + ScalpTommy PROP + JackTsla MEDIO + ArtuTsla MEDIO (Artu 0,9). Le combinazioni piu prudenti sono quelle penalizzate di piu dal trailing e dalla consistency.
- **Rialzo:** nessun cambio di ranking (100% completate in C, 67-68 giorni la prima del tetto 2,5%).
- **Set Nasdaq nel calo (cap 2,5%):** con LoryDaq il massimo 97% completate in C, con NasLory 95%, senza Nasdaq 87%: stesso vantaggio del test precedente.

## Previsioni (scritte prima) - 2 giuste su 6
- P18 (60%): ammesse del calo in TC < 70% di S: **sbagliata** (88%).
- P19 (70%): mediana dei giorni della migliore sale >= 10%: **sbagliata** (159 contro 159).
- P20 (55%): almeno una combinazione robusta con piu fallite in B: **giusta** (R1 da 3 a 22 su 39).
- P21 (40%): la migliore resta con 0 fallite e >= 90% in C: **sbagliata** (e successo: 97%).
- P22 (65%): consistency pesa piu del trailing sulla quota completata: **giusta nel calo** (0,051 contro 0,015), invertita nel rialzo (0,000 contro 0,008); sulle fallite invece pesa solo il trailing.
- P23 (45%): nel rialzo la "prima per regola" e la "piu prudente" restano a 0 fallite e tutte passate: **sbagliata** (e successo, 57/57 in B e C).

## Lettura onesta
- Le regole vere **non cambiano il vincitore** del calo: la combinazione migliore e robusta anche al trailing perche arriva a +10% prima di accumulare un drawdown dal massimo vicino al 10%.
- **Cambiano le combinazioni spinte** (R1, R2, i profili ALTO su oro) e peggiorano il compromesso fra prudenza e tempo.
- La Consistency e quasi innocua con il giornaliero 3% e rischio diffuso su molte gambe; sarebbe un problema con poche gambe ALTO e giorni grossi.

## Limiti
- Il **tetto del limite trailing e non verificato** (nessun massimo sopra B0 considerato); Best Day misurato sull'equity di fine giorno; il giornaliero 3% dal saldo di mezzanotte CE(S)T e semplificato a 3% di B0.
- Una sola finestra di calo (15 mesi, indici in ribasso nel 2022) e una di rialzo con oro e indici in salita; 39 e 57 partenze sovrapposte; i set Nasdaq in punti non scalati al prezzo e con spread fisso; flottante dell'oro 2021-22 poco affidabile; Goldichi e ClauBigben assenti.
- Il 1 Step vero non ha taglia 80k (10k, 25k, 50k, 100k, 200k): le percentuali valgono per conti in scala. Quota d'iscrizione, split e minimo giorni non letti. Nessun consiglio su taglie.
