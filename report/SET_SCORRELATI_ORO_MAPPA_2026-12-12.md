# Set scorrelati dall'oro: mappa di partenza (12/12/2026)

Richiesta di Claudio (12/12): analizzare Discord e Telegram per trovare TUTTI i set possibili scorrelati dall'oro. **Passo 1 (fatto, in cloud): cosa abbiamo gia.** Fonte `UBS_INVENTARIO/master_inventory.csv` (741 set distinti per md5, ForceSymbol del set; elenco non-oro in `SET_NON_ORO_MAPPA_DATI_2026-12-12.csv`, 528 righe). **Passo 2 (da fare sul PC di Claudio, non qui): leggere i post NUOVI di Discord (dopo il 07/12) e Telegram (dopo il 29/11) con Claude in Chrome: prompt in `PROMPT_CLAUDE_CHROME_SET_SCORRELATI_2026-12-12.txt`.**

| Mercato | Set distinti | con Excel PF | PF Excel max | Stato da noi |
|---|---|---|---|---|
| Oro | 213 | 67 | 3,01 | non e lo scopo |
| Simbolo non letto (nomi 'optimization', 'a (6)'...) | 148 | 21 | 1,63 | **da classificare** (133 dai topic Telegram) |
| Dow US30 | 43 | 22 | 5,06 | a/b/c/g misurati (DowCla da g); resto no |
| Bitcoin | 71 | 35 | 1,24 | escluso su FTMO (swap ~30%/anno); non su BCM (nessun BTC) |
| Tesla | 58 | 9 | 2,49 | **mai misurato** (simbolo da verificare su BCM/FTMO) |
| USDJPY | 40 | 19 | 1,67 | YenZoe (hangsan) fatto; altri 12 D1 di Wim misurati; 20+ non misurati |
| Nasdaq (USTEC/NAS100) | 39 | 16 | 1,63 | NasLory fatto, nas100ea_g passa, US100_4 chiuso, altri no |
| EURUSD | 36 | 21 | 5,24 | VolBrk C10/C37 (2/6), Daytrade Pro (weekend), altri no |
| Argento | 28 | 6 | 1,92 | 2 misurati (0 op 2013-19); GoldenZoe D1 argento borderline; 26 no |
| S&P500 | 23 | 13 | 1,78 | US500_M15_c no; altri no |
| Petrolio (XTI/USO/SpotCrude) | 16 | 2 | 1,22 | R51 (Oil14 passa, strat04/05 no), R55 in corso |
| DAX | 7 | 5 | 1,49 | DAX_M15_a/c no, C03x non giudicabile; Evening Coil/gap non testati |
| Altri forex (GBPUSD 3, EURJPY 3, GBPJPY 2, AUDUSD, NZDUSD, AUDJPY, CHFJPY, EURNZD, EURAUD, USDCAD) | 14 | 13 | 3,01 | gbpusd_a e Daytrade Pro misurati; resto no |
| Nikkei JP225 | 1 | 0 | n.d. | C11 / C15 (Ba Sa) misurati: C15 = ZoeNikkey |
| STOXX50 / F40 / AAPL | 3 | 0 | n.d. | mai misurati |

**Piste scorrelate piu promettenti non ancora misurate (in ordine di probabile resa):** (1) i 148 set senza simbolo (prima si classificano dal nome/dal TF, poi si misurano); (2) USDJPY e EURUSD D1 non misurati (hanno storico lungo: possibili test su 2005-2026); (3) Tesla (se il simbolo esiste); (4) S&P500 e Nasdaq (stesso motore di NasLory: poca diversificazione fra loro, ma scorrelati dall'oro); (5) set petrolio nuovi (SpotCrude 5, USOUSD 4: BCM ha `USOIL`); (6) pacchetti nuovi su Discord/Telegram (non ancora letti oltre il 07/12 e il 29/11).

**Come si giudica poi (invariato):** stessi cancelli di R30/R34 (tick e 1 minuto, plateau con varianti +-20%, weekend, DD per lotto), criteri e previsioni scritti prima, contatore prove; i set di terzi restano di terzi (varianti +-20% non sono set unici: 65-99% ingressi comuni).
Limite: le colonne "Excel PF" sono dichiarate da chi condivide, non nostre.
