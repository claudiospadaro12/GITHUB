# Pacchetto TMGM di malek (05/12/2026) — lettura del 07/12/2026

**Che cos'e:** 38 set UBS (motore V9.93/V9.98) scelti da malek su dati TMGM 2026 a tick reali, 0,5% di rischio per operazione, tutti caricati insieme dall'AutoLoader (master set). Fonte: `2026-12-05-TMGM_HalfPercent.zip` (README PDF, `set_results.txt`, report tester HTML, autopsy HTML, master set, zip con i 38 .set). Letti README, set_results, i 38 .set; NON letti i due HTML (report e autopsy).

## Cosa dichiara
- TMGM 2026 (02/01-04/12), deposito 2.000, 1:1000: saldo 33.514, PF 2,18, 3.339 operazioni, DD equity 5,35% (chiuso 4,22%), giorno peggiore -3,47% (10/11). Oro = 65% dell'utile, Gold_Scalp_C da sola 31%.
- Dukascopy 2020-25 (versione precedente a 36 set): ogni anno positivo, PF 1,17-1,52, **DD equity 10-27% per anno**; malek stesso scrive che il 5% e il caso migliore.
- Composizione: XAUUSD 22, BTCUSD 4, XTIUSD 3, EURUSD 2, NAS100 2, US30 2, USDJPY 2, US500 1.
- Selezione fatta dall'autore su 2026 (PF >= 1,5, >= 190 USD, >= 30 operazioni): le cifre 2026 sono IN CAMPIONE per costruzione. Ammette: DTP_USDJPY e US30_1H_Scalp_B perdono su Dukascopy, Gold_Scalp_C scalper non testabile con quei tick.

## Cosa c'e di nuovo per noi
- **Set di nuovo interesse (non nel nostro inventario di 741 per nome/commento):** i 3 **XTIUSD** `Oil14_UBS91_RESEARCH_V04_CB223_NOBE`, `youknowho_strat04`, `youknowho_strat05` (H1, MaxTrades 1; stop/target 353/382, 429/464, 900/900 punti; hard SL 0); oro D1/H1 `kp_goldnew_a/c`, `kp_goldreaper_8005/8006`, `liveport_d`, `ndre_h/k`, `goldold_h1opt_longterm_d/e`, `22y2k_goldtradepro_a`; `NAS100_nas100ea_g`; `EURUSD_D1_daytradepro_main`. Il resto (G50455, G50561, G80388, G80482, longterm_O, Till H1E04/H2A10/H3V113, hangsan_1, Dow g, Scalp_B, US100_4, Reaper Aggr 5, DTP) e gia in inventario.
- **Petrolio:** nel nostro inventario ci sono 11 set XTIUSD + 7 SpotCrude + 4 USOUSD (Till XTO06/XTW07/XT207, Daily A/G), MAI misurati da noi. Il petrolio e l'unico mercato non oro/non indice/non forex del pacchetto che non abbiamo ancora provato: possibile terza famiglia scorrelata, ma serve prima verificare storico/tick di XTIUSD su BCM (UKOIL/USOIL?) e su FTMO (`USOIL.cash`).
- Cautela: 22 set su 38 sono oro (stessa famiglia che gia abbiamo con GoldenZoe/Artu/Ichimoku/6 Golden); la scelta su 2026 e un anno di oro in forte rialzo.

## Cosa NON dice
Nessun fuori campione vero, nessun dato per set, nessun controllo ingressi casuali, niente Friday-safe (lo scritto non parla di chiusura del venerdi), nessun test su FTMO. Slippage non modellato (scritto dall'autore).

## Prossimo passo proposto (decide Claudio, nulla lanciato)
R34 = misura dei 3 set XTIUSD (+ i 6 petroli di Till/SpotCrude gia in inventario) sul nostro feed, SOLO se BCM ha storico del petrolio; criteri e previsioni da scrivere prima, cancelli come R20/R30 (tick PF >= 1,15 con >= 50 op, 1 minuto PF >= 1,20, anni positivi). Prima serve una riga di sola lettura che elenca simboli e storico petrolio sui terminali del PC.
