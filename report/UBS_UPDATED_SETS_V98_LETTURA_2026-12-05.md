# UPDATED SETS UBS_V9.8.zip (Wim, 30/11/2026): lettura del 05/12/2026

Zip ricevuto da Claudio (5,73 MB), non nel repo (e' di Wim). Inventario: `UBS_UPDATED_SETS_V98_INVENTARIO_2026-12-05.csv` (361 nomi unici, parametri chiave).

## Contenuto
- 418 file .set (361 nomi unici), manuale `UBS_Manual_V9_8.pdf`, `metatrader-setfile-editor v7.8.html`, pacchetto `Volatility Breakout/EURUSD/new EURUSD VolBreakout` (6 set + backtest), `UBS live portfolio/UBS 44Strat_live portfolio.zip` (44 set + `ubs_onechart_live_MainEA_Settings.set`), cartelle `Client sets` (Till, BK, BaSa, MisterMember Xmas, StoryG, hangsan, Zairex_Community_Pack).
- Simboli (set unici): XAUUSD 119 (+12 XAUUSD+), BTCUSD 48, EURUSD 31, US30 29, TSLA.NAS 27, USDJPY 21, USTEC 20, US500 14, XAGUSD 9, XTIUSD 7, DE40 5, GBPUSD 3.

## Cosa e' NUOVO rispetto al nostro inventario (741 set distinti)
- **Solo 14 nomi nuovi: `Zairex_Community_Pack`** (12 XAUUSD+ D1/H1, 2 BTCUSD; magic 9639001-9639015): oro e Bitcoin, nessun mercato nuovo. Da abbinare ai set `e,d,g,f,h` dell'Excel di Zairex (PF 2,2-4,3) che mancavano.
- Nessun set gia' in inventario ha cambiato i parametri chiave (simbolo, lotto, SL, TP, MaxTrades).
- Rispetto allo zip ufficiale dei 294 set: 219 set uguali sui parametri in comune, 32 diversi. **Differenza sistematica: `UseConfirmationCandleA` / `UseConfirmationCandleD` passano da false a TRUE** nei set `dailya..dailyk` (oro D1, famiglia di GoldJack) e nei `goldtradepro_*`; per i Gold Phantom cambiano HistoricalMaxDD (283 -> 74), magic e commento; `scalph1_*` cambiano UseEveryTick / TrailSL.
- **Il nostro GoldJack (formato V9.0, 129 parametri) NON contiene `UseConfirmationCandleA/D`**: sulla 9.93 prende il valore predefinito. Se Wim ha messo true negli aggiornati, l'entrata attende la candela di conferma: comportamento potenzialmente diverso da quello che abbiamo testato (R5/R8). Da misurare.

## Piste per i mercati diversi dall'oro (gia' nell'inventario, mai misurate da noi)
- **EURUSD M15 Volatility Breakout** (6 set `C10 C20 C35 C37 C55 C63`, UBS Optimizer, 15/10/2026, magic 510010-510063): backtest di Wim 2004.01.01-2026.10.15, qualita 99%, deposito 100.000, lotto 0,01: PF 1,50 / 1,62 / 1,45 / 1,59 / 1,48 / 1,47; operazioni 454 / 450 / 1.168 / 361 / 1.168 / 393 (circa 16-53 all'anno). Sono dichiarati da Wim e a lotto minimo; periodo di ottimizzazione non dichiarato (probabile tutta la storia). Mercato forex, scorrelato dall'oro, ~20 anni di storia.
- **Portafoglio live di Wim (44 strategie)**: oro, Bitcoin 3, Daytrade Pro 4 (CHFJPY, EURUSD, GBPUSD, XAUUSD), **EURUSD e,f,i,k,l,m,o (7)**, GTP d/E/H, Gold a/b/c, H1 H/J/O, M5 C/H, strategy4-7, US30 vol a/b/c/g + IND_US30_3/4, NAS_VOL_M15_C/D, US100_1/4, VolUS500 a/c/g. Rivela quali set Wim considera "da live". Impostazioni: UseAutoLoader, MaxRiskPerStrategy 3%, News filter NFP/CPI/IR con chiusura aperti e pendenti, prop firm settings a 0.
- BaSa (vincitore della competizione di novembre): set oro D1/H1 (9637045-56). MisterMember (Xmas): TSLA, US30 D1 Short IU03, US30 M15 U3V12, XAGUSD H2 AGA04.

## Prossimi passi possibili (decide Claudio)
1. **R26 EURUSD VolBrk:** 6 set a 1 minuto 2004-2026 per anno + tick 2025-26, criteri scritti prima (PF >= 1,15 a tick, anni positivi, valutazione OOS pulito se possibile 2004-2011 vs 2012-26).
2. **Test GoldJack con UseConfirmationCandleA/D = true contro false** (9.93 e 9.98).
3. Estendere R22/R26 ai set EURUSD e,f,i,k,l,m,o (TF da leggere dal set).
