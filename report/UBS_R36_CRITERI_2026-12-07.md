# UBS R36 - NasLory v2 con indici in CALO (07/12/2026): criteri e previsioni scritti PRIMA

**Perche:** la challenge con NasLory (`CHALLENGE_NASLORY_RISULTATI_2026-12-07.md`) copre solo ott. 2024 - lug. 2026, con il Nasdaq in rialzo. Claudio ha chiesto la stessa prova con gli indici in calo ("sì prova con la finestra con indici in calo"). Le operazioni di NasLory nel 2022 non esistono: il motore UBS e chiuso, si possono avere solo dal tester.

**Passate (6, `UBS_NOTTE/JOBS_R36.csv`):** set v2 `NasLory_{PROP,MEDIO,ALTO}.set` (gli stessi di R33, nessuna modifica), simbolo **`NASUSD_EXT_T`** (storico importato, barre da 1 minuto), H1, 1 minuto, deposito 80.000, finestre **2022** (Nasdaq ~ -33%) e **2018** (ribasso del 4 trimestre, anno ~ -1%). Zip dei set `UBS_R33_SET.zip` (gia sul Desktop).

## Limiti dichiarati subito
1. `NASUSD_EXT_T` ha **spread 0 e qualita 0%** (nessun tick reale): il cancello alla lettera "qualita >= 90%" non e applicabile, il PF e **ottimistico** (R31: PF 1,67 del controllo su 2015-19 contro 1,64 su NASUSD_T con spread vero, quindi l'effetto dei costi su H1 sembra piccolo, ma non e misurato).
2. **Orologio**: i blocchi `_EXT` seguono convenzioni diverse da anno ad anno (14:30 anche in inverno; 13:30 in alcune settimane; 2018 e 2022 NON diagnosticati). Un set H1 con livelli S/R e poco sensibile, ma la chiusura del venerdi 20:30 e le barre giornaliere possono slittare di 1 ora: i residui nel weekend vanno letti con questa riserva.
3. Il lotto reale scala col **prezzo**: nel 2022 il Nasdaq e a 10-16k (contro 17-26k del 2024-26) e nel 2018 a 6-7,7k, quindi i lotti sono piu grandi e il DD in euro non e confrontabile 1:1 con R33.
4. Due soli anni, un solo edge (PROP/MEDIO/ALTO sono lo stesso set scalato), set di Wim ottimizzato su 2020-23 (il 2022 e DENTRO il suo periodo di costruzione: **non e fuori campione**; il 2018 si).

## Cancelli (soglie invariate, nessuna scelta sui numeri)
1. 6/6 passate valide, >= 40 operazioni per passata.
2. **DD su 80.000** (equity USD / 80.000) per profilo <= **1,5x** dell'obiettivo (PROP 4,5% / MEDIO 9% / ALTO 15%) in entrambi gli anni; ordine PROP < MEDIO < ALTO.
3. **PF >= 1,00 nel 2022 e nel 2018 per MEDIO** (basta non perdere in un anno di calo; nessuna soglia di bonta).
4. **Peggior giorno chiuso** ALTO <= 5% e MEDIO <= 4% (il flottante non e incluso).
5. Weekend: posizioni a cavallo del sabato <= 2 per anno e solo festivita o slittamenti d'orologio (riserva 2).

## Previsioni (prima dei numeri)
P1 PF MEDIO 2022 >= 1,00: 60%. P2 PF 2022 sotto il PF 2018: 45% (il 2022 e nel periodo di costruzione ma e un calo netto). P3 PF 2018 >= 1,00: 65%. P4 DD MEDIO 2022 > 6% (lotti piu grandi): 65%. P5 DD entro 1,5x in tutti i 6 casi: 50%. P6 peggior giorno ALTO <= 5% in entrambi gli anni: 55%. P7 ordine PROP < MEDIO < ALTO: 95%. P8 numero di operazioni 2022 > numero operazioni 2018: 55%.

## Dopo i risultati (non ancora fatto)
Se le 6 passate sono valide: (a) serie giornaliere NasLory 2022 con flottante da HistData M1 `NASUSD_M1_2022` (ora di New York, +7 h = ora FTMO; **verifica dell'offset dai prezzi di ingresso del tester contro le barre HistData prima di usarle**), (b) challenge 80k con partenze settimanali nel 2022 (gen-dic) dal saldo 77.755,5, combinata con le serie 2020-26 di base (Zoe, Artu, ClauBigben, Ichimoku), Emily, YenZoe, DowCla (se le serie coprono il 2022), guardiano 4,7%, stessa regola (0 fallite, giorno peggiore <= 3,5%, poi tempo). Limite: 12 mesi di calo, un solo regime ribassista del Nasdaq (+ il 2018 trimestrale), l'oro nel 2022 era piatto/in calo (stress per la base), nessun consiglio su taglie.
