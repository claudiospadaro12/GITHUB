# UBS Library pack 2026.11.30-1658 — lettura (04/12/2026)

Zip ricevuto in 2 pezzi (.001 + .002, 50,9 MB, testzip OK). `ubs_share.json`: versione **2026.11.30-1658**, esportato 30/11 16:58, **421 strategie, 25 collezioni**, 4.205 file (1.676 .set, 1.859 .json, 616 .xz = report HTML del tester compressi). Non nel repo (e di Wim). Estratti: `UBS_LIBRARY_PACK_20261130_CANDIDATI.csv` (421 set con IS dichiarato) e `UBS_LIBRARY_PACK_20261130_REPORT_TEST.csv` (1.750 report di test di Wim: PF, operazioni, DD, qualita, modello ohlc/ticks). 94 test nuovi del 30/11 (88 XAUUSD, 6 BTCUSD, set Zairex_*).

## Periodi IN-SAMPLE dichiarati (242 set su 421; gli altri vuoti)
- Oro D1/H1 di Wim (Various GOLD, Goldbot One, Goldtrade Pro, Gold Phantom/Reaper/Scalp, Advanced Scalper, 44strategy oro, Daytrade Pro, Volatility 'A'): **2012-2023**.
- **Set community oro H1 G80388 / G80482 / G80480: IS 2023-2024** -> il nostro test R19/R3 a 1 minuto **2004-2019 e FUORI CAMPIONE vero** (A PF 1,70-2,08 sulle varianti; Wim stesso, 2007-2026 a 1 minuto: 2,29 / 2,14 / 1,96, coerente col nostro 2,06 / 1,88 / 1,80).
- **Dow `US30_VOL_M15_a/b/c/g`: IS 2020-2023** (conferma la nota R14/R15: 2020-23 = replica; 2024-26 = fuori campione).
- Bitcoin Reaper/Scalp: 2020-2023. Indicement, ORB Master, Various NAS100: 2020-2023.
- **Daytrade Pro (EURUSD, USDJPY, ecc.): IS 2012-2023** -> il nostro hold-out R9/R10 2005-2012 e fuori campione (tranne il 2012), il tick 2025-26 pure.
- Forex clients, Indices clients, Stocks, Range Breakout clients, Xmas (in gran parte): IS vuoto = non dichiarato.

## Cosa cambia per le nostre note
- R19 (varianti G80xxx): la finestra A 2004-19 era gia fuori campione; B 2025-26 pure. Il referto va letto con questa conferma.
- Oro D1 di Wim (R2 2004-19): 2004-2011 fuori campione, 2012-19 DENTRO l'IS di Wim: R2 era parzialmente in campione; GoldJack/R5 hold-out 2023-24 e dentro l'IS (2012-23).
- Dow g: tutta la storia 2020-23 e IS; fuori campione solo 2024-26 (R13 hold-out 2024, tick 2025-26).
Nessun test nuovo lanciato; i test di Wim nel pack non sostituiscono i nostri (modello e costi suoi).
