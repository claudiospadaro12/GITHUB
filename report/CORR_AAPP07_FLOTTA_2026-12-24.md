# AAPP07 (Apple, R105) contro la flotta: correlazione dei profitti realizzati (24/12/2026)

**Cosa misura:** quanto i profitti di AAPP07 si muovono insieme a quelli delle altre gambe. Dati: report del tester a 1 minuto (`backtest_runner/simulatore/corr_aapp07.py`, csv `CORR_AAPP07_DATI_2026-12-24.csv`): AAPP07 = R105 a spread 0,05% (e 0,10%), versione A/B per ora legale USA, 185 operazioni dal 03/2017; flotta = 21 gambe MEDIO con venerdi (12 gambe oro UBS da R25/R37, YenZoe, DowCla, ScalpTommy, DowMax, NasLory, LoryDaq, Kira/Artu/JackTsla). Profitti a chiusura (netto di commissioni e swap) aggregati per mese e per settimana; intervalli al 90% (Fisher). Criteri non scritti prima: misura descrittiva, soglia di riferimento |rho| <= 0,5.

## Risultato
- **Nessuna coppia a 0,5 o piu (0 su 42 per ciascuno spread).** Mensile 32-82 mesi: massimo +0,21 (LoryDaq), minimo -0,19 (GoldHarbor), media -0,01. Settimanale 140-357 settimane: massimo +0,15 (LoryDaq), minimo -0,10, media 0,00.
- Contro la flotta sommata (2021-01..2026-08): mensile -0,02 [-0,22; 0,18], settimanale -0,01 [-0,11; 0,08]; contro le sole gambe oro -0,02 / -0,06; contro le non-oro -0,01 / +0,08.
- Con spread 0,10% stesso quadro (massimo +0,22 LoryDaq, minimo -0,21 DowMax).
- AAPP07 ha operazioni in 107 giorni (2021-26) contro 1.359 della flotta; 101 giorni in comune. Dei 52 giorni in cui AAPP07 perde, la flotta perde lo stesso giorno in 14. Il giorno peggiore di AAPP07 (-33,8 USD, 02/01/2026) cade con la flotta in guadagno.

## Letture e limiti (onesti)
- **Scorrelato si, ma anche quasi inattivo:** pochi giorni con operazioni e profitti piccoli (33 azioni, ~3.000 USD di nozionale, ~2,4 USD a operazione): una parte della correlazione bassa viene dal fatto che AAPP07 e fermo quasi sempre. Il netto di 10 anni e +470 su 80.000: nella flotta peserebbe quasi zero a questi lotti, e scalare i lotti scala anche il DD e lo slippage (che gia lo azzera: 0,1% per lato PF 0,63).
- Correlazione di profitti realizzati, non flottante; 1 minuto; AAPP07 e un set di terzi in campione dal 2018 e resta B per tua decisione (G1 e G2 non passano).
- Il confronto non misura il giorno peggiore insieme (serve l'export M1 di AAPL e dei simboli della flotta).

## Prossimi passi possibili (decide Claudio)
Nome tuo PRIMA dell'uso; set PROP/MEDIO/ALTO con lotti propri (il lotto scala col prezzo), chiusura giornaliera 15:50 NY e hard SL; specifiche AAPL sul terminale FTMO (simbolo, contratto, margine, sessione, spread reale) con una riga di sola lettura; demo forward a rischio minimo.
