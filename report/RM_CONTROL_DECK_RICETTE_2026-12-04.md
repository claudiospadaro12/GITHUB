# RM Control Deck Pro (Roberto Mazzardi, v1.84) — ricette per le strategie di Claudio (04/12/2026)

Fonte: `RM_Control_Deck_Manuale_Operativo.PDF` (24 pagine, redatto dalle formazioni del 23 e 26/11; testo in `RM_CONTROL_DECK_MANUALE_TESTO_2026-12-04.txt`). Il Deck e un indicatore compilato del Market: NON si modifica e non si apre; si configura dal pannello IMP (pulsanti, categorie, scenari). Installato da Claudio sul demo BCM 50503635.

## Cosa il manuale NON dice (da verificare nei video o nel pannello)
- elenco completo dei "tipi di indicatore" (11.7: lungo, non riportato); se esiste un tipo per indicatori personalizzati (nostri RB_Volume, ClauBulgeSemiAuto, Breaking Band, ABTG_LottoRischio): NON risulta;
- dove il Deck salva i pulsanti/scenari (file, variabili globali): non indicato; nessun import/export documentato;
- "Cattura scenario" cattura solo i pulsanti del Deck, non altri indicatori sul grafico.

## Pulsanti da creare (IMP > Indicatori > + verde nella categoria; Pro: illimitati)
| Pulsante | Tipo / parametri | Categoria | Note (dal manuale e dalle note di progetto) |
|---|---|---|---|
| Supertrend MTF 2,5 / 3 / 3,5 | Supertrend multi-timeframe (Pro): fattori 2,5, 3,0, 3,5; TF H1, H4, D1, W1 | Supertrend | periodo ATR 10 (da confermare nel pannello: il campo del Deck puo avere un default diverso); acceso di default = anche nella pulsantiera |
| EMA 200 MTF | Multi EMA (Pro): EMA 200 su H1, H4, D1, W1 | EMA | si possono aggiungere 9, 14, 21, 50, 100 e una SMA 20 |
| Bande 20.2 | Bande di Bollinger periodo 20 dev 2 (gia preconfigurato, tasto B) | Bande | le bande del Breaking Band/Bulge NON sono dentro il Deck |
| Livelli | Livelli (tasto L): max/min/chiusura di ieri, apertura oggi; settimana scorsa (max, min, chiusura) + apertura settimana; mese scorso | Livelli | di default solo max/min ieri; accendere gli altri dalla pulsantiera |
| Open Week | stesso tipo Livelli, solo apertura settimana | Livelli | |
| Night | box orario, fuso UTC, inizio 00:00, durata 6 ore (ricetta Mazzardi) | ORB | la nostra 'notte' (22:00-08:00 ora server) e un'altra finestra: per replicarla servirebbe un secondo box (fuso e orari da scegliere) |
| ORB DAX | box orario, fuso Europa centrale, 09:00, durata 5/15/30 min | ORB | |
| ORB USA | box orario, fuso New York, 09:30, 5/15/30 min | ORB | il nostro piano: range 15 min dopo l'apertura |
| ORB Nasdaq 10 min | New York, 09:25, 5 min | ORB | ricetta Mazzardi |
| ORB oro | New York, 09:35, 5 min (= 15:35 italiane) | ORB | |
| Numeri tondi | passo 50 sull'oro (o come il manuale, 100 e 50 sul DAX) | Livelli | |
| ADR Lines | Pro/Lite | Livelli | correzione annunciata |
| Volumi | istogramma con media 20 e soglia ~1,5x | Volumi | equivale al nostro RB_Volume (MA 20, soglia 1,5x) |
| Fibonacci automatico | Pro | Fibo | Golden Zone 50-61,8%, estensione 161,8% |
| Supporti/Resistenze | Pro (in rifinitura) | Livelli | swing, forti, zone, TF H1/H4/D1/W1 |
| ADX 14, RSI, Williams %R | Oscillatori | Oscillatori | ADX soglie 20 e 25, Wilder |
| Heikin Ashi, VWAP, Pivot, Imbalance/gap | Pro per alcune funzioni | vari | |

## Scenari suggeriti (IMP > Scenari)
- **ORO**: gruppo 1, XAUUSD, M5 / M15 / H1 / H4 / D1; Supertrend, EMA 200, Livelli, volumi su M15/H1; ORB oro con tasto scorciatoia (non nello scenario).
- **INDICI**: DAX (nome del broker BCM: D30EUR) M15/H1/H4/D1 + S&P (SPXUSD) D1 + Nikkei (225JPY) D1, come lo scenario DAX dell'autore ma con i simboli BCM.
- **FOREX H1**: solo indicatori (Supertrend, EMA 200, Bande, Livelli) applicati con 'qui' al grafico corrente (scenario di soli indicatori).

## Tasti scorciatoia gia previsti dall'autore
Spazio barra, 1/2/3 Supertrend 2,5/3/3,5, B bande, L livelli, N night, O ORB mattina, I info, Q reset, F Fibonacci, S supporti/resistenze, P volume profile, H Heikin Ashi, R RSI, W Williams. Numeri sopra le lettere, non il tastierino.

## Limiti dichiarati
Funzioni 'DIS, DASH, TF, SIG, PREF1-6' con icona orologio non ancora attive; Position Manager e Target di ciclo annunciati; riconoscimento automatico dei simboli dei broker non completo (DAX, Bitcoin non gestiti).
