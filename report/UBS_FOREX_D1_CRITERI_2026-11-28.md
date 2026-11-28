# Forex D1 di Wim (UBS): regola di scelta, criteri e previsioni, scritti PRIMA dei prossimi numeri (28/11/2026)
Richiesta di Claudio: cercare un EA su un mercato diverso dall'oro con lo stesso metodo di GoldJack. Set di Wim e utenti: ricerca, fuori dalla flotta prop finche Claudio non decide.

## Cosa sappiamo gia' (R1/R1b/R2, nessun numero nuovo)
29 set forex D1 su BCM a 1 minuto: 2013-19 (R2) 25/29 reggono, PF mediano 1,59; 2020-26 (R1/R1b) rapporto col PF dichiarato 0,80. **Concentrazione:** 15 su 29 sono USDJPY, 8 EURUSD, il resto 1-2 per simbolo. **9 set sono di Daytrade Pro: ESCLUSI** (decisione 25/11). Correlazione mensile 2013-19 fra i 29 set: media 0,09 (13 strategie effettive su 29), fra i simboli 0,05; somma dei set forex contro GoldenZoe 0,18 (massimo GBPJPY 0,31); settimanale vs GoldenZoe tra -0,12 e 0,13 (26/11).
**Avvertenze note:** (a) il Modello 1 (1 minuto) su USDJPY ha lotto non fisso e costi diversi: R1 diceva "bias del Modello 1, NON edge" (PF nostro/Excel mediano 1,25); il netto in EUR dei set USDJPY (fino a 21.000 EUR a 0,1 lotti) NON e' credibile in valore assoluto, solo il PF come ordinamento; (b) Wim potrebbe aver ottimizzato su 2013+: il 2013-19 non e' fuori campione.

## Regola di scelta (scritta DOPO aver visto la tabella R2/R1, come per GoldJack)
Pool: i 20 set non Daytrade Pro. Cancelli: PF >= 1,20 sia nel 2013-19 (R2) sia nel 2020-26 (R1), >= 20 operazioni in entrambi, anni positivi >= 60% (2013-19). Punteggio = minimo dei due PF. **Passano 13 su 20 (12 USDJPY, 1 EURUSD).** Ordine: **J035** USDJPY storyG e345 (2,29; 41/42 op; PF dichiarato Wim 0,91), **J036** USDJPY storyG g347 (2,00; 106/129 op, 7 anni su 7 positivi), **J030** USDJPY hangsan bojpy1 (1,79; 49/47 op, DD 4,2% a 0,1 lotti), poi per diversificare il migliore di un altro simbolo: **J004** EURUSD storyG f356 (1,35; 72/74 op). Questi 4 vanno in R6.
**Nota di cautela:** J035 ha solo 41 operazioni in 7 anni (6 all'anno) e il PF dichiarato da Wim e' 0,91: il suo punteggio 2,29 e' fragile.

## R6 (8 passate sul PC, `report/RIGA_UBS_R6.txt`)
Per i 4 set: **hold-out 2005-01-01 -> 2012-12-31 a 1 minuto** (storico BCM forex dal 2005 per copertura 25/11; prima del 2013, aperto una volta) e **tick reali 2025-01-01 -> 2026-10-31** (modello 4). Verdetto per set: hold-out PF >= 1,20, utile > 0, >= 20 operazioni (e qualita dello storico >= 90%, altrimenti la passata e' invalida e si dichiara); tick PF >= 1,0.
Se almeno un set passa: R7 = perturbazioni +-20% (un parametro alla volta) sul primo che passa, correlazione con GoldenZoe/GoldJack/Dow sulla sovrapposizione 2025-26, DD per lotto e scelta di un solo set (un posto; opzionalmente un secondo di altro simbolo se |rho| <= 0,5).

## Previsioni (scritte ora)
- H1: almeno 2 dei 4 passano l'hold-out 2005-12: 55%; tutti e 4: 20%.
- H2: PF mediano 2005-12 dei 4 inferiore al PF mediano 2013-19 (2,3): 80%.
- H3: tick 2025-26 PF >= 1,0 per almeno 3 dei 4: 70%; PF a tick inferiore al PF a 1 minuto 2020-26 per almeno 3 dei 4: 65% (bias del modello a 1 minuto).
- H4: il set EURUSD (J004) passa l'hold-out: 45%.

## Limiti
Un solo feed (BCM); il 2005-12 include la crisi 2008 ma anche spread/swap storici diversi; set di terzi; pool dominato da USDJPY (poco diversificato fra simboli); la regola e' scritta dopo aver visto R2.
