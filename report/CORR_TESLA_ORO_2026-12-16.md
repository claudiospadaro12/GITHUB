# Correlazione dei 3 EA Tesla con le gambe oro e gli EA nostri (16/12/2026)
Script `backtest_runner/simulatore/corr_tesla_oro.py`, dati `CORR_TESLA_ORO_DATI_2026-12-16.csv`. Profitti REALIZZATI al giorno di chiusura (netto con commissioni e swap, EUR) dei report del tester: Tesla = R68 MEDIO (S/I per stagione di ingresso, 1 minuto, 2021-01..2026-10); gambe oro = R25 (Cla, Max, Tommy, Lory, Niky, Emily), R27 (YenZoe), R37 (ArtuGolden, ZoeGoldie, StefyGold, GoldHarbor, MaxGold, ClauOro), tutte MEDIO con venerdi, 1 minuto 2020-26; EA nostri dagli zip di test (GoldenArtu v1.03 tick, GoldichiClau v3.10 = 1 minuto 2015-24 + tick, ClauBigben tick e HO, GoldenZoe originale HO). Corr. mensile e settimanale, IC di Fisher al 95%.

## Risultato
- **Mensile, 18 gambe x 3 Tesla = 54 coppie: massimo +0,405 (KiraTsla - ClauBigben tick, n 27, IC 0,03/0,68), minimo -0,511 (JackTsla - GoldenArtu tick, n 25, IC -0,75/-0,15). Nessuna coppia oltre +0,5; solo 5 su 54 con |rho| > 0,3.**
- **Gambe oro (12 set UBS, n 70 mesi, IC ~ +-0,23): da -0,13 a +0,29**; le piu alte con GoldHarbor (0,25-0,29, IC inferiore appena > 0). Il **paniere delle 11 gambe oro** (senza YenZoe) contro i Tesla: mensile Kira 0,16 / Artu 0,14 / Jack 0,27; settimanale 0,01-0,02.
- **Settimanale (n 109-305): tutto fra -0,14 e +0,10.**
- **YenZoe: -0,13 / -0,13 / +0,14** (n 69).
- **EA nostri:** GoldichiClau (n 70) -0,04 / 0,03 / 0,17; GoldenZoe originale HO (n 44) Kira -0,33 (IC -0,57/-0,04), Artu -0,10, Jack 0,15; GoldenArtu tick (n 25, solo 30 operazioni) Kira -0,38, Artu -0,23, Jack -0,51; ClauBigben tick (n 27) Kira +0,41 (IC 0,03/0,68), Artu 0,17, Jack -0,15; ClauBigben HO (n 45) Kira 0,30.
- Per Tesla: media delle correlazioni mensili Artu 0,06 / Kira 0,06 / Jack 0,10.

## Lettura
- I tre Tesla restano **scorrelati dall'oro e dagli EA nostri sui profitti realizzati**: vale la soglia |rho| <= 0,5 della campagna.
- Non e una prova che non si muovano insieme nei giorni peggiori (non misurato il flottante ne' il giorno peggiore insieme: Tesla ha 1 posizione per volta al massimo, ma le perdite ALTO di 227-257 azioni possono coincidere con un ribasso del Nasdaq e con DowCla/NasLory/ScalpTommy: correlazione gia misurata <= 0,16).
- Le celle con n 25-27 (GoldenArtu, ClauBigben tick) hanno IC larghi; i valori piu alti/bassi sono rumore compatibile col caso (54 coppie: attesi ~3 valori fuori da +-0,3 per solo caso).

## Limiti
Profitti realizzati, non flottante; Tesla a 1 minuto non tick (spread 13 punti nel tester contro 44 punti letti a mercato chiuso, da rileggere in sessione); EA nostri con poche operazioni (Artu 30, ClauBigben 37-55, Zoe 101); set Tesla e oro di terzi in campione; finestre diverse fra gambe (n riportato); un solo regime (oro e Nasdaq in rialzo).
