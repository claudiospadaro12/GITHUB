# Confronto delle 18 operazioni della collega con i segnali V6 - criteri e previsioni (scritti PRIMA)

Dati: `MIDAS_Asia_M3_18_ingressi.csv` (18 ingressi XAUUSD M3, 21/04-11/11/2026, ora del suo server) e i nostri M1 oro (orologio FTMO).
Domande: (1) quale orologio ha il suo server; (2) in quale finestra UTC sono davvero i suoi ingressi; (3) quanti dei suoi 18 ingressi V6 li produce (stessa direzione, stesso minuto) con la finestra che avevo assunto (00:00-04:00 UTC) e con la finestra che i suoi ingressi mostrano; (4) per quelli che mancano, quale filtro di V6 non e' soddisfatto.
Soglie: nessuna del tribunale viene modificata; questo e' un controllo di fedelta' della traduzione, non un test di profitto.

## Previsioni
- P1: il suo server ha orologio UTC+1 fisso (>= 17/18 prezzi d'ingresso entro 1,0 USD dalla chiusura M1 al minuto corrispondente): 80%.
- P2: con la finestra 00:00-04:00 UTC V6a riproduce <= 3 dei suoi 18 ingressi: 85%.
- P3: con la finestra dedotta dai suoi ingressi V6a riproduce >= 9 dei 18: 20%.
- P4: il filtro piu' spesso non soddisfatto nei mancanti e' un ciclo (M3, M15 o H1): 60%.
- P5: V6a con la finestra dedotta ha PF netto >= 1,20 su 2026-04..11: 30%.
