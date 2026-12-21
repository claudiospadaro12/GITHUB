# Midas "V6 collega fedele" (M3) - criteri e previsioni scritti PRIMA (23/12/2026)

Regole date dalla collega dopo lettura del suo codice (stesso giorno):
- Cicli: Frangente M3, Onda M15, Marea H1, tutti e tre concordi (indicatore Ciclo_HTF_V08_8). MaxBarreCiclo 2: il ciclo M3 deve aver cambiato direzione entro le ultime 2 candele chiuse (altrimenti segnale scartato, non recuperato).
- Trigger: flip del Parabolic SAR (0,02/0,2) a candela M3 chiusa; ingresso al primo tick della candela successiva. In contemporanea: SuperTrend 3,5 concorde, tre cicli concordi, ciclo M3 girato di recente, EMA 9 > 21 > 50 (long) o l'opposto (short), pendenza EMA50 concorde, EMA200 solo direzionale su M3 (long con chiusura sopra, short sotto), spread e distanza stop rispettati.
- Gestione: stop = SAR + margine 0,10; fisso fino a 1R; 50% a 1R; niente break-even; resto con trailing sul SAR +-0,10; chiusura del resto a inversione confermata del SAR (a candela M3 chiusa); nuovi ingressi bloccati dalle 04:00 UTC; posizioni aperte continuano; chiusura di sicurezza alle 16:00 di New York.

## Traduzione e lacune dichiarate
- Oro FTMO M1 2017.07-2026.11 aggregato a M3; orologio server FTMO -> UTC (+2 / +3 con ora legale USA); 16:00 NY = 21:00 UTC (EST) o 20:00 UTC (EDT).
- Il CICLO e la mia ricostruzione (4 stocastici pesati meno SMA9, concordanza del segno 80-92% col vero): resta l'approssimazione piu pesante. Il ciclo vero esiste solo per M15/M5/M1 e solo nelle ore 04:00-11:00 BCM: non copre 00-04 UTC.
- "Spread e distanza stop rispettati": soglie NON note; uso tetto 4 USD e minimo 0,5 USD (scalati col prezzo/3650, come V4/V5); sensibilita con USD fissi.
- Costo 0,35 USD/oncia a giro (spread + commissione 7 USD/lotto); sensibilita 0,20 e 0,70. Nessuno slippage.
- Esclusione del 03/07/2026 solo nella replica della sua finestra (11/02-17/12/2026).
- 3 celle (V6a fedele; V6b ciclo cambiato entro 3 barre; V6c senza pila EMA 9/21/50 per capire quale filtro conta): contatore prove Midas 100 -> 103.

## Cancelli (soglie invariate)
G1 n IS+OOS >= 200 (altrimenti NON GIUDICABILE); G2 PF netto IS 2017.07-2022 >= 1,25 e OOS 2023-24 >= 1,15; G3 >= meta degli anni positivi; G4 controllo ingressi casuali a stato uguale, rango >= 95; G5 PF a costo x2 >= 1,10. HO 2025-26 solo riportato.

## Previsioni
P1 La replica della finestra 2026 da 8-30 operazioni: 65%. P2 PF netto replicato >= 1,3: 40%. P3 V6a passa G2: 6%. P4 n IS+OOS < 200: 55%. P5 HO migliore di IS: 65%. P6 almeno meta degli anni positivi: 15%. P7 V6a meglio di V5 (IS PF netto > 0,77): 55%.
