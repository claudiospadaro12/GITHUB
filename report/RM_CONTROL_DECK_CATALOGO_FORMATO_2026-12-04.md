# RM Control Deck: catalogo dei pulsanti sul VPS (04/12/2026)

File (testo, CRLF, nessuna cifratura): `C:\Users\Administrator\AppData\Roaming\MetaQuotes\Terminal\Common\Files\RMDK_Catalog.dat` (4.543 byte, modificato 26/11 21:58), scenari `RMDK_Scenarios.dat` + `RMDK_SCN_<n>_<k>.dat`. Copie nel repo: `report/RMDK_VPS_20261204/`.

## Formato osservato (non documentato dall'autore: dedotto, non garantito)
- Testata `RMDKCAT2`, poi numero pulsanti (18), un campo 0, numero categorie (7) con coppie nome/flag (SUPERTREND 1, EMA 1, BANDE 0, ORB 0, LIVELLI 0, VOLUMI 0, OSCILLATORI 0), poi di nuovo 18 e i record.
- Record (una riga per campo): categoria, nome, tipo, periodo, secondo parametro (fattore/deviazione), colore linea, codice tasto (ASCII maiuscolo: 50='2', 66='B', 86='V', 79='O', 78='N', 84='T', 76='L', 65='A', 80='P', 82='R'), stile, spessore, 3 colori, id progressivo (0..17), stringa di parametri (per tipo), 4 colori finali.
- Tipi visti: 0 media mobile, 2 bande, 5 Supertrend, 6 RSI, 9 box orario (ORB/Night), 10 ciclo, 11 VWAP, 12 livelli, 13 volume profile, 16 numeri tondi, 17 ADR, 18 volumi. I tipi Pro (Supertrend/EMA multi-timeframe, Fibonacci, S/R, Heikin Ashi, Imbalance, Pivot, ADX, Williams) NON compaiono: nessun id noto.
- Box orario: `BOX1|<anchor>|<inizio>|<durata>|<unita>|<giorni>|...`; ORB USA = `BOX1|1|09:30:00|15.00|0|5|...` (anchor 1 = New York, durata 15 minuti), NIGHT = `BOX1|0|00:00:00|6.00|1|5|...` (anchor 0 = UTC, 6 ore). Indice del fuso Europa centrale: NON noto.

## Pulsanti presenti (18)
ST 2.5 (tasto 2), EMA 9, EMA 21, EMA 200, BB 20.2 (B), VWAP (V), ORB USA (O), NIGHT (N), TONDI (T: 50, 100, 17), LEVELS (L), ADR LINES (A), VOLUMI (media 20, soglia 150%), VOLUME PROFILE (P), RSI 14 (R), CICLO, Ema 50, ST 3, ST 3.5 (questi ultimi tre aggiunti il 26/11; ST 3 e ST 3.5 senza tasto).
Scenari: SCALPING (M1, M5, M15), MULTI-TF (M15, H1, H4, D1 + extra).

## Da creare a mano (IMP > + verde): tipi Pro e varianti
ST multi-timeframe (2,5/3/3,5 su H4, D1, W1), Multi EMA (9, 21, 50, 100, 200 e 200 D1), ORB DAX (Europa centrale 09:00, 15 min), ORB oro (New York 09:35, 5 min), ORB Nasdaq (New York 09:25, 5 min), Open Week (Livelli, solo apertura settimana), Livelli settimana e mese, Fibonacci automatico, Supporti/Resistenze, ADX 14 (Wilder, soglie 20/25), Williams %R, Heikin Ashi, Imbalance/gap, Pivot. Dopo la creazione si rilegge il catalogo per verificare valori e impara id/formato dei tipi Pro.
