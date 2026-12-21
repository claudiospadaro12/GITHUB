# MIDAS 5 Asia nel tester BCM: risultato (zip MIDAS5_20261221_215344, 21/12)

**NON GIUDICABILE: 0 operazioni in tutte le 6 corse.** Le sei corse (sonda, replica tick, replica 1 minuto, IS 2018-22, OOS 2023-24, HO 2025-26) hanno `Barre 0, Ticks 0, Operazioni 0`: nessuna e arrivata a girare.

## Causa (dal giornale del tester, riga delle 21:53:56 e 21:54:09)
- `invalid EX5 file 'Ciclo_HTF_V08_8.ex5'` -> `loading of Ciclo_HTF_V08_8 XAUUSD,M3 failed [558]` -> `cannot load custom indicator 'Ciclo_HTF_V08_8' [4802]` -> `indicator create error in 'MIDAS_5_Asia.mq5' (1,1)` (identico per la sonda `ABTG_IndProbeMidas` e per l'EA).
- Il file `Ciclo_HTF_V08_8.ex5` (61.429 byte, SHA256 34DEC524...CED2) NON e caricabile dal tester di questo terminale; `PL_CICLO_HTF_V08_8.ex5` (63.782 byte) e `supertrend.ex5` (11.282 byte) risultano caricati ("program file added"). Il supertrend non e quindi stato contraddetto, ma nemmeno verificato: la sonda si ferma all'init.
- Compilazione: la sonda 0 errori (nota del compilatore: i due indicatori aggiunti come `tester_indicator`); l'EA di lei e stato caricato (44.986 byte).

## Cancelli e previsioni
G0, G1, G2 non valutabili. Previsioni scritte prima (`MIDAS5_EA_TESTER_CRITERI_2026-12-23.md`): giuste P3 (compilano), P6, P7, P8, P9; sbagliate P4 (replica 14-22 operazioni: 0) e P5 (>= 10/18 ingressi: 0); P1 e P2 non misurate. Punteggio 5 su 7 valutabili (le 5 giuste sono tutte "niente di che" con 0 operazioni).

## Altro
- I sei `journal_*` sono lo STESSO log di tutta la giornata del tester (413 MB ciascuno, con le corse di Stability/Luna di R84-R85): la riga ha copiato il file intero 6 volte (zip da 115 MB). In una v2 va copiata solo la coda (le righe dell'ultima corsa).
- Il file della sonda (`ABTG_IND_PROBE_MIDAS.csv`) non esiste: la sonda e uscita all'init.
- Contatore prove Midas: invariato a 112 (nessuna prova eseguita).

## Strade (decide Claudio)
1. Un'altra copia di `Ciclo_HTF_V08_8.ex5` dalla collega (il nostro file e rifiutato come EX5 non valido: puo essere una build protetta o corrotta).
2. Prova con `PL_CICLO_HTF_V08_8.ex5` copiato COL NOME `Ciclo_HTF_V08_8.ex5` (dichiarato: stesso indicatore di un'altra build, non verificato; la sonda controlla i buffer e le impostazioni).
3. Chiudere qui: su 8 prove V4-V6 senza ciclo vero il risultato e sempre negativo.
