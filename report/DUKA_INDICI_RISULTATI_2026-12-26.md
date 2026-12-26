# Dukascopy indici M1: risultato dello scarico (26/12/2026)

Zip `DUKA_INDICI_COMPLETO_20261226_155402` (ANNI.csv, RIEPILOGO.txt, LOG.txt). Scarico completo: DAX, Dow, Nasdaq 100, S&P 500, 2011/2013-2026, 16.437.684 barre M1 bid, nessun errore fermo, durata 43 minuti (15:54-16:37). Criteri V1-V5 e previsioni P1-P6 in `DUKA_INDICI_CRITERI_2026-12-26.md` (scritti prima).

## Cancelli per anno (soglie invariate)
- **Anni validi (passano V1, V2, V3):** DAX 2014 e 2019-2025; Dow 2014 e 2019-2025; Nasdaq 2014 e 2019-2025; S&P 2014 e 2019-2025. Il 2026 non e anno pieno.
- **2015, 2016, 2017 NON validi per tutti e 4 gli strumenti** (V1 e V3): 210-240 mila barre contro 330-340 mila degli anni pieni e 150-206 pause fra 3 e 30 ore: il feed ha solo la sessione di giorno (picchi ben a 19:59-20:00 UTC = chiusura). 2018 fallisce V3 (57-64 pause; righe 276-304 mila, V1 ok): metà anno con sessione limitata. 2012-2013 del Nasdaq/S&P e 2013 di DAX/Dow: parziali (V1/V2).
- **V4 orologio:** passa per tutti (DAX 12/12, Dow 12/12, Nasdaq 14/14, S&P 11/14 = 79%): i picchi sono a 07:00/08:00 UTC (DAX) e 13:30/14:30 UTC (USA), quindi il feed e in UTC come atteso (BCM = UTC+1).
- **V5 rendimenti:** coerenti con i fatti noti (2022: Dow -8,9%, Nasdaq -33%, S&P -19,6%, DAX -12,8%; 2018 DAX -18,2%); nessuna incoerenza vista, ma non ho i daily completi per un controllo anno per anno.

## Previsioni (P1-P6)
P1 giusta (75%, avvenuta). P2 SBAGLIATA (45% non prevista ma avvenuta: anni DAX/Dow falliti). P3 SBAGLIATA (40%, avvenuta: anni Nasdaq/S&P falliti). P4 giusta (60%, avvenuta). P5 non verificabile (dimensione CSV non nello zip; 16,4 milioni di righe di circa 50 byte = circa 0,8 GB, al limite). P6 SBAGLIATA (55% fra 2 e 8 ore, durata 43 minuti).

## Consequenza per il test del ribasso del Dow (criteri `DOW_STRESS_RIBASSO_CRITERI_2026-12-26.md`)
Gli anni 2015-2017 e 2018 non entrano (regola scritta): gli episodi di ribasso del Dow del 2015-16 e del 2018 restano fuori. Restano Covid 2020 e 2022 (gia dentro i report a 1 minuto di `US30F_T` 2020-26) e il 2014/2019 senza episodi da 10%. **Quindi l'unico episodio nuovo potrebbe essere l'ultimo trimestre 2018, ma 2018 fallisce V3: non entra.** Prima di decidere se l'import vale la pena servono i giorni in cui il Dow cade >= 10%: riga `RIGA_IDX_GIORNALIERO.txt` (riassunto giornaliero dei CSV, sola lettura) e, mese per mese, quanto 2018 e pieno.
