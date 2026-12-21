# UBS R85 - CRITERI E PREVISIONI (scritti PRIMA di lanciare, 21/12/2026)

Domanda di Claudio: Luna AI Pro e Stability Pro (R84) con LOTTO RIDOTTO e CHIUSURA DEL VENERDI. Verifica fatta sui set di R84: **nessuno dei due ha un input per chiudere il venerdi** (Luna: solo `TradeFridayEvening=0` = niente nuovi ingressi il venerdi sera; Stability: nessun input orario) e **`AutoLotsizeRisk` di Stability e un intero (1 e gia il minimo)**: non si possono usare gli input. Due emulazioni, entrambe dichiarate come APPROSSIMAZIONI:

1. **Lotto ridotto di Stability = deposito del tester ridotto** (lotti proporzionali al saldo: R84 80.000 -> lotto mediano 0,55, 4.000 -> 0,02): deposito 32.000 (~0,40x) e 20.000 (~0,25x); il DD in EUR si legge contro 80.000 (conto vero). Limiti: proporzionalita non esatta (arrotondamento al lotto, compounding su 32k invece che su 80k).
2. **Chiusura del venerdi = segmenti settimanali**: una passata per settimana (da domenica a venerdi; data finale = sabato ESCLUSO, quindi il tester gira fino a venerdi sera e chiude TUTTO a fine test; la settimana dopo l'EA riparte da capo, deposito fisso). Finestra 01/01-13/11/2026 (46 segmenti). Limiti: chiusura all'ultimo prezzo del venerdi (~23:00 server BCM, non 20:30); EA senza memoria fra settimane (per Luna la riduzione 'performance based' su 90 giorni e azzerata); deposito fisso (niente compounding); stub 01-02/01.

Passate: SX32 e SX20 (Stability low, deposito 32.000 / 20.000, tick 2025-01..2026-11.13); SW00-SW45 (Stability low, 32.000, settimanale); LW00-LW45 (Luna set 4%DD, GMT_Offset 1, 80.000, settimanale). Totale 94. Controlli senza nuove passate: Luna = deal di LT1 (R84) dal 01/01/2026; Stability = deal di SX32 dal 01/01/2026.

## Cancelli (soglie invariate; nessuna sara modificata dopo aver visto i risultati)
- **G1 (lotto, SX32)**: PF >= 1,15 con >= 100 op; DD equity / 80.000 <= 8%; rapporto DD(SX32)/DD(SLT R84) fra 0,30 e 0,50 (proporzionalita). SX20 solo informativa.
- **G2 (Friday-close, Luna)**: somma dei 46 segmenti: PF >= 1,15 con >= 100 op nel 2026 e netto >= 70% del controllo LT1-2026; operazioni a cavallo del sabato = 0 per costruzione; si riporta il costo della chiusura forzata (perdita media delle posizioni chiuse a fine segmento).
- **G3 (Friday-close, Stability SX32-equivalente)**: somma dei 46 segmenti: PF >= 1,15 con >= 100 op; netto >= 70% del controllo SX32-2026; DD combinato (stima prudente = max su settimane di [picco cumulato - cumulato iniziale + DD equity della settimana]) / 80.000 <= 8%; peggior settimana >= -3% di 80.000.
- **G4 (giorno peggiore)** su 80.000: <= 4% in G1-G3 (equity del tester).
Promozione: nessuna automatica. Se G1+G3 passano, Stability low a lotti ridotti con chiusura del venerdi diventa 'candidata B' SOLO se Claudio la vuole (griglia: Upcomers vieta grid, altri prop da chiedere).

## Previsioni
P1 SX32 DD/80.000 fra 6% e 10%: 60%. P2 rapporto DD SX32/SLT fra 0,30 e 0,50: 75%. P3 Stability weekly netto >= 70% del controllo: 40% (le griglie chiuse il venerdi realizzano perdite che a volte rientrano). P4 Stability weekly PF >= 1,15: 55%. P5 Luna weekly netto >= 70% del controllo: 65%. P6 Luna weekly PF >= 1,15: 70%. P7 peggior settimana Stability <= -3% di 80.000: 30%. P8 la somma dei segmenti Luna 2026 differisce < 15% dal controllo (assenza di memoria poco rilevante): 50%.
Regola di giudizio previsioni: probabilita < 50% e avvenuta = sbagliata; >= 50% e non avvenuta = sbagliata.

## Limiti dichiarati
Emulazioni, non il comportamento dal vivo con un EA di guardia (non testabile con un EA nero nel tester); un solo anno (2026, oro/forex con trend particolari); Luna a 1 minuto non rifatta; contatore prove campagna +94.
