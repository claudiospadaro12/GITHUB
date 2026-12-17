# Telegram UBS Chat (export del 23/11/2026, raccolta del 17/12/2026): lettura

Sola lettura, nessun test lanciato. Fonte: `TG_SETS_20261217_152245.zip` + `TG_ALTRI_*_P1..P12.zip` + `TG_ARCHIVI_NON_APERTI_P1.zip` + `TG_17DIC_20261217_1521.zip`.

## Numeri della raccolta
- 16.528 messaggi (18 file html), allegati su disco 1.113, 50 segnalati da Telegram come non scaricati, 921 link esterni (da scaricare a mano se utili).
- 10.934 file .set trovati, 2.843 unici (byte diversi), 112 zip aperti (17 annidati). Non aperto: `youknowho_XTIUSD_community.7z` (serve 7-Zip).
- Confronto con `UBS_INVENTARIO/master_inventory.csv` per coppia (Exit_stop, Exit_limit): 479 unici con coppia assente dall'inventario. **Il numero sovrastima:** 413 hanno ForceSymbol vuoto (set di Wim senza simbolo, molti con intervalli di ottimizzazione `||` che il confronto non normalizza), tra cui 270 del pacchetto ufficiale `Ultimate_Breakout_System_Set_Files_2025-10` (gia noto in altra versione).

## Set davvero da guardare (non-oro)
| Origine | Cosa | Note |
|---|---|---|
| black_taurus, 10/11/2026 | 15 set USTEC multi-timeframe (D1, H12, H8, H6, H4, H2, H1; "Quick Harvester", "Momentum Runner", "Cycle Runner", "DeepFractal"), stop 150-400 punti | Stesso mercato di NasLory; mai misurati; tenute piu lunghe (weekend) |
| Kn Pleeeee, 30/10/2026 | 16 `youknowho_XTIUSD_strat01..19` | 3 gia misurati (R34B/R51: Oil14/strat04/strat05); 14 nuovi |
| Wim `Crude.zip` | 9 set XTIUSD DAILY | petrolio D1, mai misurati |
| Ba Sa / Sergio, 03/2026 | `ubs-xti-h1` (b,c,e,f,g,h a lotto fisso) + 3 MODS | petrolio H1, mai misurati |
| Wim `US30_Daily.zip` | 10 set Dow giornalieri | verificare contro R60 (Daily_H) |
| Peter Minus / Zairex | BK_Strat5 e BK_Strat6 (TSLA H1) | gli altri BK_TSLA gia in R65-R66 |
| Wim `combodeal.zip` | 51 set Bitcoin Scalp Pro PropFirm | BTC: swap ~30% annuo su FTMO/Upcomers, intraday da misurare |
| Zairex 09/2026 | 12 oro `XAUUSD+` e 2 BTC | oro gia coperto; famiglie note |

Petrolio: lo storico BCM `USOIL` e di soli 25 mesi (dal 09/2024) e Oil14 e rimasto pista debole (R51/R55): ogni verdetto sul petrolio resta a bassa confidenza finche non c'e uno storico lungo da altro broker.

## Report di backtest di terzi (conferme esterne, NON nostre misure)
Periodi in gran parte dentro l'IS di Wim (2020-2023); lotti minuscoli (deposito 500.000, netto di centinaia).
- NAS100 H1 (USTEC_3, tick reali 2018-2025): L PF 1,52 / 709 op (1 minuto 1,66; = NasLory), G 1,46, C 1,47, E 1,51, A (2020-25) 1,54. Conferma esterna su 8 anni con 2018-19 e 2024-25 fuori IS; il nostro R44 (storico importato) dava 2018 1,27 e 2013-15 0,78.
- US30 M15 tick reali 2023-25: c 1,58, f 1,96, h 1,62. DE40 M15 `a` tick reali 2025: 2,59 su 73 op (coincide con IC e con la nostra R75 sul 2025-01..09), poi decadimento noto.
- USTEC M15 e/g tick reali 2023-25: 1,32 / 1,24. US500 M15 a-g (Ba Sa, 2020-24): 1,63-2,19 senza tick.
- Christoph (conto Indicement, tick reali): US30 H1 S3 PF 1,25; DE40 S1 1,29; EURUSD S1 1,87 su 161 op.
- Bitcoin H1 (Wim/Herve, 2020-25, qualita 91%): PF 1,3-6,8 con lotsize step, 2024-25 tick 1,25-2,35.
- Oro D1 gold-trade-pro (Ba Sa): PF 2,45, 1.977 op, 2018-2025.

## Avvertenze
Sono report scelti da chi li posta; non sostituiscono le nostre misure ne' i cancelli. Nessun set promosso o escluso da questa lettura.
