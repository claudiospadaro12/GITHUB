# Confronto delle 18 operazioni della collega con V6 - risultati (23/12/2026)
Criteri e previsioni: `MIDA_VIOLETTA_18_CONFRONTO_CRITERI_2026-12-23.md`; script `backtest_runner/simulatore/mida_violetta_confronto.py`; dettaglio `MIDA_VIOLETTA_18_CONFRONTO_RISULTATI_2026-12-23.txt`.

## Scoperta principale: la finestra oraria che avevo assunto era sbagliata di 2 ore
- Il suo server ha orologio **UTC+1 fisso** (come BCM): 18/18 prezzi d'ingresso entro 0,35 USD dalla chiusura M1 al minuto corrispondente (offset FTMO-suo 2 h in ora legale USA, 1 h in ora solare).
- I suoi 18 ingressi cadono tra **02:18 e 05:33 UTC**: 11 su 18 sono FUORI da 00:00-04:00 UTC, tutti e 18 dentro 02:00-06:00 UTC. Ipotesi (da confermare con lei): il suo blocco "04:00 UTC" e calcolato dall'ora del server con un offset da broker a +3 invece che +1, quindi la finestra reale e spostata di 2 ore in estate.
- V5 e V6 (e le prove di sensibilita al ciclo) usavano 00:00-04:00 UTC reali: **erano su una finestra diversa dalla sua**. I verdetti "0 candidate" sulla finestra 00-04 restano veri per quella finestra, ma non descrivono il suo bot.

## Riproduzione dei suoi 18 ingressi (stesso minuto, stessa direzione)
| versione | finestra 00-04 UTC | finestra 02-06 UTC |
|---|---|---|
| V6a | 4/18 | **13/18** |
| V6b | 4/18 | 13/18 |
Dei 5 non riprodotti con V6a: 2 il 21/04 (SAR non nella sua direzione nel mio calcolo), 1 il 09/10 (SAR e ciclo M15 contrari), 1 il 29/07 03:18 (ciclo M3 non girato di recente), 1 il 06/10 (ciclo M3 contrario). Il filtro piu spesso non soddisfatto e il SAR (3), non i cicli (ciclo M3/M15/recente 3 in tutto).
Esiti sugli 11 ingressi riprodotti anche come operazione: stesso segno 11/11, R quasi uguali (suo -0,49 contro -0,37); **i 7 che V6a non replica come operazione portano +5,17 R dei suoi +4,68 R totali**.

## V6a con la sua finestra (02:00-06:00 UTC), costo 0,35 USD/oncia a giro
- Suo periodo 20/04-12/11/2026: 15 operazioni, PF netto **1,01**, lordo 1,29 (suo: 18 operazioni PF 1,76 sul CSV, costo medio 0,04 USD/oncia a giro contro i miei 0,35).
- Storico: IS 2017-22 PF 0,71 (402 op), OOS 2023-24 0,63 (177), HO 2025-26 0,82 (74); lordo 0,99 / 0,88 / 1,08; anni positivi 2019 e 2026 su 10. Non e un candidato (soglie invariate).
- Il suo PF 1,76 (CSV) viene da 18 operazioni tutte tra aprile e novembre 2026; V6a nello stesso periodo ne fa 15 con PF 1,01 al mio costo (il costo e la meta del divario, il resto e la selezione fra i segnali).

## Previsioni: 2/5 giuste
P1 giusta (18/18 contro 17 richiesti); P2 sbagliata (4 invece di <= 3); P3 sbagliata (13 invece di < 9); P4 sbagliata (il filtro piu spesso mancante e il SAR); P5 giusta (PF 1,01 < 1,20).
Contatore prove Midas: 109.

## Limiti
Ciclo ricostruito (accordo sul segno 80-92% con l'indicatore vero), SAR calcolato da me (2 ingressi del 21/04 con SAR opposto), costo 0,35 USD contro lo 0,04 USD di commissione suo + spread reale, dati FTMO e non BCM, 18 operazioni.
