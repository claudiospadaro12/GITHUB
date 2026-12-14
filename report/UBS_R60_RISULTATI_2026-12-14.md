# R60 risultato: 4 set non-oro del portafoglio live di Sander (14/12/2026, zip `ANNO_ORO_GRADINI_UBSR60_20261214_1736`)

Parser `backtest_pipeline/ubs_r60_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R60_2026-12-14.csv`. Criteri e previsioni: `UBS_R60_CRITERI_2026-12-14.md` (scritti prima). Set cosi come consegnati, 0,1 lotti, deposito 100.000, motore UBS 9.5, qualita storico 98-100%. 16/16 passate valide.

## Risultati (PF / operazioni; DD equity in valuta del conto, a 0,1 lotti)
| Set | W1 2020-23 (1 min) | W2 2024-26 (1 min) | T tick 2025-26 | T1 1 min 2025-26 | rapporto T/T1 | Cancelli |
|---|---|---|---|---|---|---|
| US30_1H_Scalp_A | 1,21 / 237 | 1,31 / 177 | 1,19 / 118 | 1,39 / 118 | 0,86 | **PASSA** |
| US30_1H_Scalp_D | 1,26 / 750 | 1,40 / 534 | 1,30 / 345 | 1,57 / 342 | 0,83 | **PASSA** |
| UBS_US30_Daily_H_P006 | 1,28 / 301 | 1,36 / 267 | 1,21 / 165 | 1,30 / 165 | 0,93 | **PASSA** |
| UBS-USDJPY-H1-SPD | A 2013-19 1,11 / 1.026 | B 2020-26 1,14 / 973 | 0,99 / 257 | 1,07 / 256 | n/d | NO (A, B e tick sotto 1,15) |

Netto / DD (W1, W2): Scalp_A +77 / 70 e +120 / 51 (recupero ~1,1-2,4); **Scalp_D +372 / 72 e +542 / 81 (recupero 5,1-6,7)**; Daily_H +407 / 200 e +624 / 202 (2,0-3,1). Tutti con DD sotto lo 0,2% del deposito a 0,1 lotti. Anni positivi: Scalp_A 2/4, 3/3, 2/2; Scalp_D 3/4, 3/3, 2/2; Daily_H 3/4, 3/3, 1/2 (2025 -9 a tick); USDJPY SPD 6/7 e 5/7 ma 2017 e 2024 negativi e tick 2025 -144.

## Informativi (non cancelli)
- **Weekend (operazioni a cavallo del sabato):** Scalp_A 1,7%, Scalp_D 0,6-0,9%, Daily_H 6,6-7,9% (previsione >10% sbagliata), USDJPY ~0%. I set non chiudono il venerdi e non hanno hard SL: per FTMO Standard servono i set nostri (venerdi + festivi).
- **Durata sotto 2 minuti:** Scalp_A 19-29%, Scalp_D 11-18%, Daily_H 14-16% (appaiamento approssimato): pesano solo per Upcomers (tick scalping, a mano) e per le richieste/giorno FTMO.
- **1 minuto contro tick:** il 1 minuto gonfia del 7-25% (rapporto 0,83-0,93), come sui Dow di R14-R16.

## Previsioni (scritte prima)
P1 (16 passate partono, ogni set apre operazioni, 80%) giusta. P2 (USDJPY SPD da 0 operazioni/errore, 25%) giusta (non e successo). P3 (almeno 1 set passa, 25%) **sbagliata: 3 su 4 passano**. P4 (un Dow con rapporto < 0,75, 55%) sbagliata (0,83-0,93). P5 (W1 < W2 in almeno 2 Dow su 3, 55%) giusta (3/3). P6 (almeno 2 Dow con tick < 1,15, 55%) sbagliata (0). P7 (Daily_H weekend > 10%, 70%) sbagliata. P8 (USDJPY A < 1,15, 40%) sbagliata (1,11 < 1,15 e' successo con probabilita sotto 50%). **Totale 3/8.**

## Lettura e limiti
- Tre set Dow passano i cancelli scritti prima, ma sono edge piccoli (PF 1,2-1,4) di terzi, con W1 = `US30F_T` importato da FTMO (spread riempito 1,80 nel 2020-21) e tick reali solo 23 mesi. **Il migliore e Scalp_D** (750 + 534 operazioni, PF coerente 1,26-1,57 su tutti i blocchi, recupero 5-7, rapporto tick 0,83); Daily_H e il piu lento (D1, 7-8% nel weekend) e 2025 a tick -9; Scalp_A ha il recupero piu basso.
- **Stesso mercato di DowCla** (Dow M15): correlazione NON misurata e probabilmente alta; non aggiungono diversificazione dall'oro ma un secondo/terzo Dow. IS di Wim/Sander non noto.
- USDJPY SPD chiuso: edge sottile (PF 1,11-1,14), tick 0,99.
- Prossimi se Claudio vuole (nessuna promozione automatica): (1) correlazione di Scalp_D e Daily_H con DowCla/NasLory (serve R29/R33 gia nei nostri dati: da rifare con i report); (2) varianti nostre +-20% (R61) e set PROP/MEDIO/ALTO con venerdi, hard SL, lotto reale da misurare; (3) nome tuo PRIMA dell'uso. Contatore campagna +16. Nessun consiglio su taglie.
