# Archivio Telegram "My new set files" - lettura del 17/12/2026 (sola lettura, nessun test)

Fonte: 5 parti (101 MB) = 1 zip con 386 file; 49 zip annidati aperti. Rar/7z (4 file: ubs-xti-h1 MODS, Zairex_Community_Pack x2, youknowho .7z) NON aperti (nessun unrar/7z nel container).
Totale 1.415 set (.set), 864 md5 distinti, 245 report HTML con tabella (MT5 o UBS Optimizer).

## Confronto con `UBS_INVENTARIO/master_inventory.csv`
- Per firma (simbolo normalizzato, TF, Run_Strategy, Exit_stop, Exit_limit): 283 firme con simbolo, 49 non presenti, di cui NASTRI FALSI gia' misurati da noi (JP225 C01/C11/C15 = R47/R48, DE40 C03x = R47, BTC C02/C04/C07 = pacchetto Ba Sa, TSLA 'Archivio' = BK_TSLA in altre unita').
- 774 set senza ForceSymbol (libreria ordinata `UBS_SETS_ORDERED` 2025-10): 239 su 310 gia' per nome; i 71 senza nome sono forex Daytrade Pro (chfjpy, usdcad, audusd, eurnzd, eurjpy...): fuori flotta.
- **Davvero nuovi (per nome e firma): `ustec_16_smooth` 16 set USTEC H1-D1 (Momentum/Harvester/Runner), `youknowho_XTIUSD` strat 1-19 (13 non misurati; R51 ne ha misurati 3), ETH 3 (BaSa ETH risk per strategy), Zairex oro 3 (MT4A, longterm_C, goldtrade_F).** Nessun nuovo set non-oro scorrelato con file e numeri che regga da solo.

## Report di terzi utili come confronto (non prove nostre)
- **1ohlc contro tick reali, XAUUSD H1 2020-26 (23 coppie): PF tick/1 minuto mediano 0,82 (0,73-0,93)**: conferma esterna che il 1 minuto gonfia i set H1 sull'oro (nostre misure R1b/R26/R47 vanno nella stessa direzione).
- **EURUSD VolBreakout Darwinex 2018-2026: C10 1,22 / C20 1,37 / C37 1,37 / C63 1,27 / C35 1,25 / C55 1,05**; sul 2025-26 a tick C10 1,67 (25 op), C20 1,10: coerente con R26/R26b (C10 e C37 migliori, edge in calo).
- **DAX M15 ORB a/c/f, 2018-09/2025: PF 1,79 / 1,73 / 1,29 (677 / 668 / 1.745 op, DD <1%); 2025 tick a 2,59 / 1,66 / 1,41.** Nostro R30 sul BCM (2024-26): DAX_M15_a tick 1,07, c 0,98: differenza grossa, da capire (feed/orologio broker o finestra 2026 debole). Non e' un test nostro.
- **US500 Daily a/f 2018-2025: PF 1,49 / 1,86 (481 / 549 op); 2025 tick 1,31 / 1,38 (54 / 58 op)**; US500 M15 a-g 2020-2025.01 PF 1,63-2,19; US500 H1 a 1,35. Nostro R64 `US500d` 0,99 su 2024-26.
- **US30 Daily C/H 2018-2025: PF 1,71 (340 op, DD 8,4%) / 1,42 (498 op, 6,9%)**; real ticks US30 H1 2020-26 a-h PF 1,6-5,4 ma 0,01 lotti e DD 0,13-0,24% (= scala minuscola).
- **TSLA 'Setfiles_REPORTS' 2020-08/2026: BK_TSLA A 1,37 / B 1,43 / C 1,31 / D 1,76, SR_D1 1,78, SR_H4 2,31, VOL_D1ATR 2,37 (256 op), VOL_M15 2,23**: stessa famiglia R65-R72 (SR_H4 = JackTsla). `VOL_D1ATR` non l'abbiamo misurato da solo.
- XTIUSD youknowho 20 strategie insieme: PF 1,36, 1.795 op, 2020-2026.10, 0,01 lotti (net 577): il petrolio ha storico lungo SOLO qui; su BCM USOIL e' dal 2024-09.
- Gold_scalp_H1_C: PF 2,67 (ICM-like) contro 3,98 (Vantage) nello stesso periodo = dipendenza dal broker (gia' nota).
- `XAUUSD_M5_Range_C28t6` (Range Breakout oro M5, IS 2020-23): tick 1,39 / 1 minuto 1,43 (332 op), verdetto app CAUTION; manca il .set nello zip.
- `FurukuSets.maxdd_0.01.txt`: HistoricalMaxDD a 0,01 lotti dei set P006 (NAS100_H1 A/G/L, SpotCrude_Daily A/G, US30_Daily_H, US30_M15_E).

## Cose che potremmo testare (decide Claudio, nessuna lanciata)
1. **Petrolio con storico lungo**: servono dati da un altro broker (BCM solo dal 2024-09, VPS 2026). Poi i 13 youknowho + SpotCrude Daily A/G.
2. **DAX ORB a/c con orologio corretto sul DAX vero 2018-2025**: i nostri dati DAX sono corti (vedi note); la divergenza con R30 va spiegata prima di scartare.
3. **ustec_16_smooth**: stesso mercato di NasLory (Nasdaq in rialzo) e set di terzi; priorita bassa.
4. **VOL_D1ATR su TSLA** (non misurato), poi eventuale famiglia TSLA gia' in corso.
5. I 3 Zairex oro: stessa famiglia oro, priorita bassa.
