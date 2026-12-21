# UBS R91T - sonda 2: orari del fine settimana dei set youknowho (criteri e previsioni scritti PRIMA)

## Cosa ha mostrato la sonda R91S (zip del 21/12)
Le 4 passate (set P02 com'e, senza calendario, senza fasce, senza entrambi) danno TUTTE 0 operazioni. Il giornale e identico in tutte e quattro: "Error: Start time must be less than end time for day 5" e "... day 6" subito all'avvio. Quindi non sono il calendario ne le fasce: sono sabato e domenica con inizio 00:00 e fine 00:00 (orario non valido per l'EA), che ferma l'EA all'avvio anche con le fasce spente.
Verifica sullo zip R91: 12 set su 35 hanno SaturdayEnd=SundayEnd=00:00 = P01-P12 (tutti i youknowho). Gli altri 23 hanno 23:59 e i set dei round precedenti (R37, R60, R88) usano 23:59. Le prime passate piatte di R91 erano P01 e P02.

## Cosa si fa (R91T)
3 passate brevi come R91S (USOIL, 1 minuto, 2025-01-01..2025-04-01, deposito 100000, lotto 0,1, Risk=0):
- T1: P02 (H1) con UNICA modifica SaturdayEnd e SundayEnd da 00:00 a 00:01 (resta sostanzialmente chiuso nel fine settimana, come voleva l'autore).
- T2: P01 (D1), stessa modifica.
- T3: P13 (H4, gia con 23:59) com'e: controllo che il resto del pacchetto funziona.
Poi, se T1 e T2 aprono operazioni, i 12 set youknowho di R91 vengono corretti con la stessa unica modifica (dichiarato: non piu "come consegnati") e R91 si rilancia con lo zip aggiornato.

## Previsioni
- P1: T1 > 0 operazioni 70%.
- P2: T2 > 0 operazioni 50% (un D1 in un trimestre puo avere poche operazioni).
- P3: T3 > 0 operazioni 55%.
- P4: il giornale non mostra piu l'errore day 5/6 in T1 e T2 80%.
Limiti: trimestre breve, nessun giudizio su PF; sonda non collaudata su Windows.
