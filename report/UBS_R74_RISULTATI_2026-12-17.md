# R74: secondo giro su F356 (EURUSD D1) e A341 (USDJPY D1), risultati (17/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR74_20261217_0801`, parser `backtest_pipeline/ubs_r74_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R74_2026-12-17.csv`. Criteri e previsioni: `UBS_R74_CRITERI_2026-12-17.md` (scritti prima). 1 minuto, deposito 100.000, 0,1 lotti, set cosi come consegnati. **6/6 passate valide, qualita storico 100%.**

| Set | Blocco | PF | Operazioni | Netto | DD equity | Anni positivi | Weekend | < 2 min |
|---|---|---|---|---|---|---|---|---|
| F356 EURUSD | A 2005-12 | 3,12 | 78 | +1.225 | 0,11% | 8/8 | 11,5% | 9,0% |
| F356 EURUSD | B 2013-19 | 1,39 | 72 | +357 | 0,23% | 5/7 | 18,1% | 4,2% |
| F356 EURUSD | C 2020-24 | 1,49 | 53 | +357 | 0,28% | 4/5 | 15,1% | 3,8% |
| A341 USDJPY | A 2005-12 | 1,42 | 195 | +2.192 | 1,87% | 5/8 | 55,9% | 1,0% |
| A341 USDJPY | B 2013-19 | 2,27 | 157 | +4.387 | 0,87% | 7/7 | 66,2% | 0,6% |
| A341 USDJPY | C 2020-24 | 1,41 | 128 | +1.409 | 1,06% | 4/5 | 48,4% | 1,6% |

(Riferimento R73, tick 2025-26: F356 PF 1,28 / 22 op; A341 PF 1,47 / 44 op.)

## Cancelli (scritti prima)
1. >= 40 operazioni per blocco: F356 78 / 72 / 53, A341 195 / 157 / 128 -> **passano entrambi**.
2. PF >= 1,20 in A e B: F356 3,12 / 1,39, A341 1,42 / 2,27 -> **passano**.
3. PF >= 1,15 in C: F356 1,49, A341 1,41 -> **passano**.
4. Anni positivi >= 60% sui 20 anni 2005-2024: F356 17/20 (85%), A341 16/20 (80%) -> **passano**.

**Esito: F356 e A341 passano TUTTI i cancelli del secondo giro = candidati al terzo giro (non promozione).** Nessuna soglia modificata.

## Previsioni: 3 giuste su 7
P1 (tutte partono, >= 40 op) 85%: **giusta**. P2 (F356 passa 2+3) 35%: **sbagliata** (e passato). P3 (A341 passa 2+3) 50%: giusta. P4 (PF di A piu basso di quello di B per entrambi) 55%: **sbagliata** (F356: A 3,12 > B 1,39). P5 (almeno uno passa tutto) 40%: **sbagliata**. P6 (A341 >= 60% anni positivi) 55%: giusta (80%). P7 (PF C di F356 >= 1,28) 35%: **sbagliata** (1,49).

## Lettura (limiti dichiarati)
- **F356 e piccolissimo in valore assoluto:** circa 10 operazioni l'anno, +357 in 7 anni a 0,1 lotti su 100.000, DD 0,1-0,3%. Il PF e sopra soglia in ogni blocco ma il PF 3,12 del 2005-12 non si ripete (1,39 / 1,49 / 1,28 a tick): decadimento dal passato lontano al presente, non il contrario. Dichiarato da Wim PF 2,12 / 60 op: oggi in linea con 1,3-1,5.
- **A341 e piu consistente** (PF 1,41-2,27, 16/20 anni positivi, 128-195 operazioni per blocco) ma **non e Friday-safe: il 48-66% delle operazioni attraversa un sabato** (R73 aveva misurato 36% sul solo 2025-26). Con la chiusura del venerdi il PF cambia in modo non misurato (YenZoe, stesso mercato, perdeva circa -5% di netto).
- **A341 e USDJPY D1 come YenZoe:** correlazione non misurata (serie di YenZoe in R27 non nel container); stesso mercato = rischio di sovrapposizione.
- **Non e fuori campione:** il periodo di ottimizzazione di Wim e ignoto (i set storyG sono del pacchetto "Client sets"); 1 minuto, non tick (sul D1 non gonfia: rapporto tick/1 minuto 0,97 in R73); nessun hard SL; set di terzi.
- Contatore campagna +6.

## Prossimi passi possibili (decide Claudio)
1. **A341:** terzo giro = varianti nostre +-20% (controllo + 6, stile R22d/R35), poi versione con chiusura del venerdi + hard SL, correlazione con YenZoe, nome tuo PRIMA dell'uso. Aspettativa: edge simile a YenZoe, quindi poca diversificazione.
2. **F356:** valore assoluto troppo piccolo per pesare nella flotta (servirebbero lotti molto piu alti per un DD apprezzabile): lo terrei solo come curiosita, non lo porterei avanti salvo richiesta.
3. Nessun consiglio su taglie.
