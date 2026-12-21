# UBS R91S - sonda: perche i primi set petrolio di R91 hanno 0 operazioni (criteri e previsioni scritti PRIMA)

Claudio 23/12: le prime passate di R91 hanno la curva piatta (0 operazioni). La riga forza USOIL in tutte e 35 le passate (verificato), quindi la causa e nei set. Questa NON e una misura di strategia: e una diagnosi.

## Cosa si fa
4 passate brevi (USOIL, H1, 1 minuto, 2025-01-01..2025-04-01, deposito 100000, lotto 0,1, Risk=0) sullo stesso set P02 (youknowho strat02):
- S1: com'e consegnato (controllo: deve riprodurre le 0 operazioni di R91).
- S2: UseMQL5Calendar=false (unica riga cambiata).
- S3: UseTradingTimeZones=false (unica riga cambiata).
- S4: tutte e due false.
Il simbolo del petrolio e storico USOIL gia usato in R51/R55 (aperto operazioni).

## Lettura (regola scritta prima)
- Se S1 > 0 operazioni: il problema non e nel set (finestra o dati): da guardare il Journal.
- Se S1 = 0 e una sola variante (S2 o S3) > 0 operazioni: quella e la causa; R91 si corregge per tutti i 35 set con quell'unico parametro, dichiarando che NON sono piu "come consegnati".
- Se S1 = 0 e solo S4 > 0: servono entrambe.
- Se tutte = 0: la causa e altrove (stop minimi, formato del set, simbolo): serve il Journal; nessuna correzione a occhio.
Nessun PF o netto giudicato in questa sonda.

## Previsioni
- P1: S1 = 0 operazioni 75%.
- P2: S3 (senza fasce) > 0 operazioni 40%.
- P3: S2 (senza calendario) > 0 operazioni 45%.
- P4: tutte e quattro = 0 operazioni 25%.
- P5: S4 > 0 operazioni 55%.
Limiti: un solo set (P02, H1) rappresenta i 35; trimestre breve; sonda non collaudata su Windows.
