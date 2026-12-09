# UBS R44 - risultato (09/12/2026): NON GIUDICABILE, 13 passate su 14 KO

Zip `ANNO_ORO_GRADINI_UBSR44_20261209_2322.zip` (PC DESKTOP-H4D7CAJ, avvio 23:17, fine 23:22; EX5 9.5 invariato prima/dopo).

## Cosa e successo
- **12 passate su `NASUSD_F_T` + CTRLF = 13 KO**: giornale "cannot select symbol in market watch", durata 18-20 s, nessun report. Il simbolo importato **non esisteva ancora** (la riga di import non era finita o non ha creato `NASUSD_F_T`): lo scenario previsto nei criteri ("se il simbolo non esiste le passate falliscono in pochi secondi").
- **Unica valida: CTRLT** (MEDIO su `NASUSD_T` nativo, 2024.01.01-2026.08.01, Modello 1): **158 operazioni, PF 1,80, +14.711 su 80.000, DD equity 5,02% (4.727), DD saldo 4,61%, qualita 100%**. Non confrontabile con R33 (184 op PF 1,56) perche la finestra finisce al 01/08/2026 e non a novembre (non verificato che sia questa la causa).

## Verdetto sui cancelli
- Cancello 0 (validita storico importato): **non valutabile** (manca CTRLF).
- Cancelli 1-5 e previsioni P1-P9: **non valutabili**. Nessuna previsione verificata.
- Nessuna conclusione su NasLory in anni in calo (2013-15, 2018, 2020-21, 2022): la domanda resta aperta.

## Prossimo passo
Verificare l'esito di `IMPORTA_INDICI_NY` (file `Desktop\ABTG_RISULTATI\IMPORT_INDICI_NY_<data>.txt`): se `NASUSD_F_T` esiste e il controllo orologio e ok, rilanciare la stessa riga `report/RIGA_UBS_R44.txt` (CTRLT si rifa in ~1 minuto). Se il simbolo non c'e, capire perche prima di rilanciare. Criteri e previsioni invariati.
