# UBS R44 - NasLory v2 su storico Nasdaq IMPORTATO (NASUSD_F_T): criteri e previsioni scritti PRIMA

**Perche:** NasLory (nas100_H1_L, USTEC H1, set di Wim ottimizzato su 2020-23) e provato solo su ott. 2024 - lug. 2026 con il Nasdaq in rialzo (R33, challenge del 07/12). Con lo storico CSV importato (`IMPORTA_INDICI_NY`, ora New York convertita al server BCM, quindi apertura USA a 15:30/14:30 come il nativo e chiusura del venerdi 20:30 sulla stessa ora del broker) si possono provare anni in calo e laterali. Sostituisce R36 (che usava `NASUSD_EXT_T`, orologio non diagnosticato).

**Dipendenza:** la riga parte solo dopo che `IMPORTA_INDICI_NY` ha creato `NASUSD_F_T` (se il simbolo non esiste le 12 passate falliscono in pochi secondi, restano valide solo le 2 di controllo).

## Passate (14, `UBS_NOTTE/JOBS_R44.csv`)
Set v2 `NasLory_{PROP,MEDIO,ALTO}.set` (invariati, zip `UBS_R33_SET.zip`), H1, 1 minuto, deposito 80.000:
- `NASUSD_F_T`: **2013-01 -> 2015-12** (rialzo), **2018** (calo del 4 trim.), **2020-01 -> 2021-12** (crollo + rialzo), **2022** (calo ~ -33%) x PROP/MEDIO/ALTO = 12.
- **Controllo sulla sovrapposizione:** MEDIO su `NASUSD_T` (nativo, spread vero) e su `NASUSD_F_T` (importato), 2024-01 -> 2026-08 = 2. Si confrontano solo le operazioni dal 01/10/2024 al 31/07/2026 (il nativo parte il 26/09/2024).

## Limiti dichiarati subito
1. Spread **fisso** (mediana delle barre del clone nativo da 09/2024): lo storico importato non ha lo spread vero; volume = proxy dall'ampiezza della barra; nessun tick reale (1 minuto, non giudicabile come tick).
2. 2023 degradato (non usato); 2026 solo fino al 31/07.
3. Il set e di Wim, ottimizzato su 2020-23: **2020-21 e 2022 sono DENTRO il suo periodo di costruzione** (non fuori campione); 2013-15 e 2018 si.
4. Il lotto reale scala col **prezzo** (nel 2013-15 il Nasdaq e a 2.800-4.700 contro 17-26k): lotti molto piu grandi, DD in euro non confrontabile 1:1 con R33; possibili limiti di lotto massimo/margine.
5. Una sola famiglia, un solo edge: PROP/MEDIO/ALTO sono lo stesso set scalato.

## Cancelli (soglie invariate)
0. **Controllo di validita dello storico importato (PRIMA di leggere il resto):** sulle operazioni 01/10/2024-31/07/2026, F_T contro T: numero di operazioni entro +-15%, PF entro +-0,25, ingressi in comune (stessa direzione entro 5 minuti) >= 70%. Se fallisce, tutte le altre passate sono **NON GIUDICABILI come prova** e valgono solo come descrizione.
1. 14/14 passate valide; >= 40 operazioni per passata (2013-15, 2020-21: >= 80).
2. **DD su 80.000** (equity USD / 80.000) <= **1,5x** l'obiettivo (PROP 4,5% / MEDIO 9% / ALTO 15%) in ogni finestra; ordine PROP < MEDIO < ALTO.
3. **PF MEDIO >= 1,00 in ogni finestra e PF MEDIO >= 1,15 nell'insieme 2013-15 + 2018** (fuori campione di Wim).
4. **Peggior giorno chiuso** ALTO <= 5% e MEDIO <= 4%.
5. Weekend: <= 2 posizioni per anno a cavallo del sabato, solo festivita (FestiviGuard).

## Previsioni
P1 controllo validita superato: 55%. P2 PF MEDIO 2013-15 >= 1,15: 45%. P3 PF MEDIO 2018 >= 1,00: 55%. P4 PF MEDIO 2022 >= 1,00: 55% (il calo del 2022 e dentro la costruzione di Wim ma e un anno ribassista). P5 DD entro 1,5x in tutti i 12 casi: 30% (lotti molto grandi a prezzi bassi: il DD per lotto e instabile, lezione GoldJack/NasLory). P6 PF 2013-15 sotto il PF 2020-21: 65%. P7 ordine PROP < MEDIO < ALTO: 90%. P8 peggior giorno ALTO <= 5% in tutte le finestre: 40%. P9 nessuna passata con meno operazioni del minimo: 60%.

## Dopo i risultati (non ancora fatto)
Se il controllo e superato: serie giornaliere con flottante da HistData M1 e challenge 80k con partenze nel 2022 / 2018 (stessa regola: 0 fallite, giorno peggiore <= 3,5%, poi tempo). Se NasLory non regge il calo, resta un diversificatore del solo regime di rialzo: dirlo a Claudio prima di usarlo in challenge. Nessun consiglio su taglie.
