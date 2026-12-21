# UBS R91S - sonda petrolio: risultati (23/12/2026, zip ANNO_ORO_GRADINI_UBSR91S_20261221_2057)

4/4 passate eseguite (18 s ciascuna), ognuna con 0 operazioni, qualita storico 100%, 1.379 barre, deposito 100.000 invariato.

| Passata | Calendario MQL5 | Fasce orarie | Operazioni |
|---|---|---|---|
| S1 com'e | true | true | 0 |
| S2 | false | true | 0 |
| S3 | true | false | 0 |
| S4 | false | false | 0 |

**Le varianti sono state applicate davvero** (gli input del report cambiano), e il simbolo e USOIL in tutte. **Causa trovata nel giornale, identico nelle 4 passate:** "Error: Start time must be less than end time for day 5" e "... day 6" all'avvio. Il set ha SaturdayStart/End e SundayStart/End = 00:00-00:00: l'EA rifiuta l'orario e non opera, anche con le fasce spente. Non erano ne il calendario ne le fasce.
Sullo zip di R91: 12 set su 35 (P01-P12, tutti i youknowho) hanno il fine settimana 00:00-00:00; gli altri 23 hanno 23:59 come i set dei round precedenti (R37, R60, R88). Le due prime passate piatte di R91 erano P01 e P02.

Previsioni (R91S_CRITERI): P1 S1 = 0 (75%) giusta; P2 S3 > 0 (40%) giusta (non e avvenuto); P3 S2 > 0 (45%) giusta (non e avvenuto); P4 tutte e quattro = 0 (25%) SBAGLIATA (e avvenuto); P5 S4 > 0 (55%) SBAGLIATA. **2/5.**
Prossimo: R91T (3 passate, fix 00:00 -> 00:01 su P02 e P01 + controllo P13); poi R91 con lo zip dei 12 set corretti (dichiarato: non piu "come consegnati").
