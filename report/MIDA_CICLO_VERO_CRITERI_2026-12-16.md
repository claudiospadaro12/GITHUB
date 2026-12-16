# Midas con il CICLO VERO: criteri e previsioni scritti PRIMA (16/12/2026)

**Perche:** nei test 06:30-09:00 e 07:00-09:00 il ciclo era una ricostruzione mia (4 stocastici pesati meno SMA(9), segno uguale al vero nel 92-93% dei casi, ampiezza 1,37x). Ora abbiamo il ciclo VERO dell'indicatore `PL_CICLO_HTF_V08_8` (SHA256 937C9326...) esportato dal tester BCM: `CICLOLUNGO_20261216_203251.zip`, XAUUSD M15 (64.078 barre), M5 (192.226), M1 (823.664), dal 02/01/2018 al 12/11/2026, SOLO nelle ore 04:00-11:00 server BCM (M1 dalle 05:00). Domanda: **il vantaggio lordo (circa +0,05R per operazione, PF lordo 1,1-1,4 con 100/42/18 operazioni) sopravvive col ciclo vero, o era un prodotto della ricostruzione?** Nessuna soglia cambia.

## 1. Allineamento degli orari (fatto per primo, prima di leggere qualunque risultato)
BCM = UTC+1 fisso; FTMO = New York + 7 ore: UTC+2 con l'ora solare USA, UTC+3 con l'ora legale USA (ora legale USA dalla 2a domenica di marzo ore 07:00 UTC alla 1a domenica di novembre ore 06:00 UTC). Il tempo di ogni riga del ciclo (apertura barra, BCM) si converte in UTC (-1 h) e poi in ora FTMO; il ciclo si aggancia alle barre M1/M5/M15 dell'oro FTMO usate dal simulatore V4 (`mida_7e9.py`) per ORA DI APERTURA BARRA. Nel simulatore l'istante di decisione e la chiusura della barra M1; per M5 e M15 vale l'ultima barra CHIUSA a quell'istante (stessa regola di `mapto`). Un solo cambio rispetto a V4: `cy1`, `cy5`, `cy15` = ciclo vero al posto della ricostruzione; valori mancanti (fuori dalle ore esportate) = NaN = nessun segnale (le finestre dei test stanno tutte dentro le ore esportate, controllato dal cancello G0c).

## 2. Cancelli di validita (se uno cade, i risultati NON si giudicano)
- **G0a (orologio):** i prezzi di chiusura M15 del file BCM contro l'oro FTMO alla stessa ora mappata: mediana della differenza assoluta <= 0,5 USD e 95 percentile <= 1,5 USD; la correlazione dei rendimenti M15 con l'offset della regola deve essere superiore a quella con offset +-1 ora.
- **G0b (identita):** sulla sovrapposizione con l'export del 16/12 sera (`CICLOEXP_20261216_183304`: M15/M5 da 2025-07, M1 da 2026-06) il ciclo e uguale (differenza <= 1e-6) in >= 99% delle righe comuni.
- **G0c (copertura):** >= 98% delle barre M1 delle finestre testate hanno cy1, cy5 e cy15 non mancanti.
- **Informativo (non cancello):** concordanza di segno ricostruzione/vero per timeframe nelle finestre (atteso 92-93%).

## 3. Test (stesso simulatore V4, tutto il resto identico, nessun ritocco dopo)
Costo 0,35 USD a giro (0,12 solo come lettura informativa); prezzi standard; IS 2018-22, OOS 2023-24, HO 2025-26 aperto una volta.
Celle (le stesse di prima, finestre in ora server FTMO): **W6** = ingressi 07:30-10:00 (06:30-09:00 IT), chiusura 10:30; **S7** = 08:00-10:00 (07:00-09:00 IT), chiusura 10:30; contesto: A 07:30-08:00, B 10:00-11:00, C 08:30-10:30, D 07:30-09:30. Versioni: **V4a** (cicli M1+M5+M15 allineati, segno) = test principale; **V4c** (senza ciclo) = controllo; **HAa** (indicatori su Heikin Ashi) solo informativa. Non si ritesta il ciclo con pendenza ne altre versioni.
Il conteggio prove di Midas sale (81 + 16 celle V4a/V4c = 97; HAa informativa non contata perche non e un cancello).

## 4. Cancelli di verdetto (invariati) e criterio di sopravvivenza
- Cancelli: PF netto IS >= 1,25 e OOS >= 1,15, >= 200 operazioni in IS, >= 70% anni positivi, plateau, controllo ingressi casuali al 95 percentile. Con 100/42/18 operazioni il verdetto atteso e "non giudicabile".
- **Il vantaggio lordo "sopravvive"** se in S7 (cella principale) V4a ha PF lordo > 1,05 in IS, OOS e HO E somma R a costo zero > 0 nei tre periodi. Il ciclo "aggiunge" se lordo V4a - lordo V4c >= +0,10 in IS.
- Solo se il vantaggio sopravvive si scrive (prima di eseguirlo) il giro "si puo migliorare?": una leva alla volta (timeframe M3/M5, stop minimo piu alto, uscita 2R/3R/flip SAR, parziale si/no), scelta su IS, giudizio su OOS, HO una volta.

## 5. Previsioni (scritte prima)
- P1 G0a (orologio) passa: 90%.
- P2 G0b (identita sulla sovrapposizione) passa: 85%.
- P3 G0c (copertura) passa: 95%.
- P4 concordanza di segno ricostruzione/vero tra 88% e 96% per tutti e tre i timeframe: 75%.
- P5 S7 V4a vero: lordo IS, OOS e HO tutti > 1,05: 35%.
- P6 S7 V4a vero: lordo IS inferiore al 1,12 della ricostruzione: 55%.
- P7 il ciclo vero aggiunge >= +0,10 di lordo IS rispetto a V4c in S7: 50%.
- P8 numero di segnali V4a vero e ricostruito differisce di oltre il 15% in S7: 45%.
- P9 S7 e W6 hanno meno di 200 operazioni in IS: 95%.
- P10 nessuna cella passa i cancelli di verdetto: 96%.
- P11 il vantaggio "sopravvive" (criterio sopra) in S7: 30%.

**Limiti dichiarati:** finestre scelte guardando i dati (S7 post hoc), campione piccolo, oro in rialzo nel 2025-26, prezzi standard (la live usa Heikin Ashi), costo fisso 0,35 USD, un solo feed di prezzi per il ciclo (BCM) e un altro per le barre (FTMO). Midas resta routine manuale con diario salvo cancelli superati. Nessun consiglio su taglie.
