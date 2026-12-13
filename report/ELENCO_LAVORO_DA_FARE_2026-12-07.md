# ELENCO COMPLETO DEL LAVORO DA FARE (07/12/2026, sera) - Claudio: "non dobbiamo lasciare niente indietro"

Fonte: note di progetto (`CLAUDE.md`) e report. Stato "non collaudata" = riga non provata su Windows da me. Nessun consiglio su taglie.

## A. RIGHE DA LANCIARE SUL PC DI BACKTEST (un tester alla volta, principale BCM chiuso)
| # | Riga (in `report/`) | Cosa | Passate / stima | Serve sul Desktop | Zip da rimandare |
|---|---|---|---|---|---|
| 1 | `RIGA_UBS_R35A.txt` **(IN CORSO)** | varianti nostre di ndre_h, goldreaper_8006, kp_goldnew_a, liveport_d | 76 / 15-25 h | `UBS_R34_SET.zip` | `ANNO_ORO_GRADINI_UBSR35A_<data>` |
| 2 | `RIGA_UBS_R35B.txt` | varianti di goldtradepro_a_9001, Zairex_c | 38 / 8-12 h | idem | `..._UBSR35B_...` |
| 3 | `RIGA_UBS_R35C.txt` | varianti di kp_goldnew_c, goldtradepro_a v7, goldreaper_8005, daytradepro_main (Daytrade Pro escluso) | 76 / 15-25 h | idem | `..._UBSR35C_...` |
| 4 | `RIGA_UBS_R36.txt` | NasLory PROP/MEDIO/ALTO con indici in calo (2022, 2018, `NASUSD_EXT_T`) | 6 / 1-2 h | `UBS_R33_SET.zip` | `..._UBSR36_...` |
| 5 | `RIGA_UBS_R34B.txt` | set non-oro del pacchetto TMGM (Daytrade Pro EURUSD/USDJPY, nas100ea_g, US100_4, 3 XTIUSD, 3 BTC) | 24 / 4-8 h | `UBS_R34_SET.zip` | `..._UBSR34B_...` |
| 6 | `RIGA_UBS_R34C.txt` | 17 set gia misurati col preset del pacchetto TMGM | 30 / 6-10 h | idem | `..._UBSR34C_...` |
| 7 | **DA PREPARARE da me dopo R35: R37** | set PROP/MEDIO/ALTO di OGNI set utilizzabile di R34A (10) con magic/commento propri, venerdi, hard SL | da definire | nuovo zip | - |
| 8 | **IN CODA (07/12, Claudio: "sta ancora girando, metti in coda"): prova nel tester dei set nostri ReapKiraGold e MaxBotOro** (`forward_demo/REAPER_SET_NOSTRI/`, `forward_demo/GOLDBOT_SET_NOSTRI/`: PROP/MEDIO/ALTO, DD per profilo non misurato, FridayStopHour 19, nome parametro magic/commento del Reaper da verificare) | riga R38 DA PREPARARE da me; parte solo dopo R35A (un tester alla volta) | - | - | - |
| 9 | **Gold Trade Pro: FATTI i set dei 2 D1 misurati (GinoLeoPro (ex 9001), GinoLeoRush (ex V7) [ex GTP]; `forward_demo/GTP_SET_NOSTRI/`, nomi definitivi, lotti da misurare in R38); IN CODA: baseline degli altri 8 set dello zip, ; FATTI i set di Phantom (`forward_demo/PHANTOM_SET_NOSTRI/`, nome definitivo TommyPhantom, magic 990011-13, lotti/DD da misurare in R38)** (Daytrade Pro escluso/senza set) | nome da scegliere (Claudio) | - | - | - |
| 10 | `RIGA_UBS_R38.txt` **(IN CODA, dopo le righe 1-6; Claudio 07/12)**: set NOSTRI PROP/MEDIO/ALTO di ReapKiraGold, TommyPhantom, MaxBotOro (36 passate, 4 anni), GinoLeoPro/GinoLeoRush (18) e Daytrade Pro EuroNiky/YenStefy (24, nomi provvisori) | 78 / 8-14 h | `UBS_R38_SET.zip` + i 4 EA in `MQL5\Experts` | `..._UBSR38_...` |
| 11 | `RIGA_UBS_R37.txt` **(IN CODA, dopo la riga 10 = R38; Claudio 07/12)**: set NOSTRI PROP/MEDIO/ALTO v1 degli 8 set oro utilizzabili di R34A (GoldNewA, GoldNewC, NdreH, LiveportD, GoldReap06, ZairexC, GoldReap05, DtpMain; nomi PROVVISORI) | 72 / 8-14 h | `UBS_R37_SET.zip` | `..._UBSR37_...` |
| 12 | `RIGA_UBS_R39.txt` **(PRIORITA ASSOLUTA: PRIMA riga da lanciare appena finisce R35A; Claudio 07/12 'prima di lanciare le prossime righe dobbiamo vedere sul NAS come va'; le righe 2-11 aspettano il suo risultato)**: PILOTA unicita dei trade su NasLory: controllo + 12 varianti STRUTTURALI (pivot, countback, timeframe H2/H4, offset), 1 finestra a 1 minuto, misura PF e ingressi in comune con l'originale (obiettivo <= 30%) | 13 / 1-2 h | `UBS_R33_SET.zip` (gia sul Desktop) | `..._UBSR39_...` |
Se un file esce troppo grande: riga che divide lo zip in 2 (`report/` o in chat). Se compare "PIN DI ZERI" la riga e quella vecchia: usare il file ripubblicato (commit 2d15384d).

## B. RIGHE E INSTALLAZIONI GIA PRONTE, DA LANCIARE O CONTROLLARE (non collaudate; stato di molte da riconfermare)
1. `RIGA_INSTALLA_FESTIVI_GUARD.txt` (FestiviGuard v1.03): installa e compila; aggiungere nell'input i magic NasLory 985011-985013; prova dal vivo con `InpSoloLog=true`; prima festa reale 24/12/2026 19:00 server.
2. `RIGA_INSTALLA_FTMO_GUARDIAN.txt` (Guardian v1.18 a 4,7%): attaccare DOPO le 01:00 server; verificare che sia attivo sul conto.
3. `RIGA_CONTROLLA_FTMO_COMBO.txt` (sola lettura): controllo degli EA attaccati e dei preset (Zoe, Artu, ClauBigben, GoldichiClau); dopo il primo giorno screenshot di Esperti e Operazioni.
4. `RIGA_INSTALLA_GOLDICHICLAU_311.txt` (v3.11): solo con nessuna posizione aperta con il vecchio magic; poi ricaricare il set FTMO.
5. `RIGA_CONTROLLA_ORB_SET.txt` e primo giorno ORB Semi (demo BCM 50503635): screenshot dell'oro dopo le 15:35, diario CSV; poi 30-50 sessioni.
6. `RIGA_INSTALLA_NOTTE_DASHBOARD.txt`: compilato; manca lo screenshot e il controllo MAX/MIN contro il grafico a mano.
7. `RIGA_INSTALLA_LOTTO_RISCHIO.txt` (pannello lotto v1.20 con tasto UNICO): compilare e provare.
8. `RIGA_INSTALLA_POSMANAGER.txt` (ABTG_PosManager v1.00): non collaudata; dubbio Upcomers sui gestori.
9. `RIGA_BACKUP_ESSENZIALE.txt`: fatto il primo giro; restano attivita pianificata giornaliera, copia di `bases\Custom` (7,1 GB di storico personalizzato), seconda copia su F:, video live (88 GB) su disco esterno.
10. Arretrati: `RIGA_LUNA_GMT.txt` (test Luna +-1h, mai partito, serve `Luna-Set-Files.zip`), `RIGA_CHECK_TSLA.txt` (Tesla sul feed), `RIGA_ESPORTA_STORICO.txt` (storico del conto 50503392 per magic), `RIGA_EXPORT_M1_FTMO_INDICI.txt` (serve un feed FTMO valido), ManagerMediana v1.01 e `ABTG_Manager_diario.csv`, compilare `ABTG_AvvisoBulge`, errori dello scanner TradingView (screenshot).

## C. LAVORO MIO (cloud, senza PC)
1. **Set del Gold Reaper PROP/MEDIO/ALTO (richiesti ora).** Partire dai 6 set del zip `Gold-Reaper-Set-Files.zip` (gia usati: L0 = propfirm, L1 = 15%maxrisk, L2 = default). Aperti: nome del parametro magic/commento (nel set trimmato non c'e; `ST1_MagicNumber=8000` letto dai report: da verificare con i 6 file veri), Randomization 0 o 50, chiusura venerdi 19-20 (FridayStopHour), livelli (PROP = L3 Combo MaxAllowedDD 3, MEDIO = L0 9, ALTO = L1 15, che nel tester fallisce il 47-70% delle challenge). **Mi serve il zip stesso (4 KB) o i 6 file.**
2. **Altri 4 EA di Wim (Goldbot One, GTP, Phantom, Daytrade Pro):** servono i loro set (scheda "Imposta i file (ZIP)" nell'area clienti) + elenco; poi preset nostri, prova nel tester con parita col 09/11, chiusura venerdi, DD 3/6/10%, challenge e funded.
3. **R35/R34:** parser dei risultati (`ubs_r35_parse.py`), analisi contro i cancelli scritti prima, poi R37 (set PROP/MEDIO/ALTO per tutti i 10), correlazioni, giorno peggiore insieme, challenge 80k e funded annuo.
4. **R36:** a risultato arrivato, serie NasLory 2022 con flottante da HistData (verifica offset orario) e challenge con partenze nel 2022 (indici in calo).
5. **Stress "oro in calo" del funded:** rifare la tabella annua con oro in ribasso (2013-15 non ha i dati delle gambe nuove: richiede le passate R36/R35 sui set nuovi o export storici).
6. **Triage "si puo migliorare?"** per ogni candidato B o peggio che esce (regola fissa 02/12), contatore prove, soglie invariate.
7. **Live di Emiliano/Paolo:** ondata 2 mirata (notte, apertura DAX/USA, ORB), fotogrammi solo per i minuti segnalati (riga PowerShell quando pronti); 10 file vuoti e 2 illeggibili da rifare; Super Emiliano (trascrizione ferma a 04:19:34).
8. **Letture:** Telegram UBS e chat di Emiliano (prompt per Claude in Chrome gia pronti), Discord FES periodico; set di Sander (64: US30 9, NAS100 7, S&P 5, TSLA 4) e `UPDATED SETS V9.8` (UseConfirmationCandle a TRUE: test GoldJack true/false); UBS 9.99 solo con prova affiancata come R8.
9. **Strade EA nostro ancora aperte:** fade del setup notturno di Emiliano (mai testato), GoldenZoe su altri metalli (argento D1 e rame D1 categoria B), Tesla (simbolo da verificare), EURUSD portafoglio live di Wim (7 set e,f,i,k,l,m,o mai misurati), indici US500/DAX (varianti fallite in R30).
10. **EA Factory:** STEP 3 del triage (.ini/.set, ottimizzazione), lotti su altri mercati, plateau/controllo casuale nel validatore.
11. **Report settimanale:** applicare le patch (`PATCH_AGENT_STATEMENT_CSV_REALE`, `PATCH_AGENT_VERIFY`) al ramo `lavoro` (serve il tuo permesso); storico completo dei 4 conti.
12. **Routine 06:30** (report notturno `report/NOTTE_AAAA-MM-GG.md`), PDF dei ban FTMO per Massimo da aggiornare, 3 file TurboScribe vuoti.

## D. COSE CHE DEVI FARE TU / DECISIONI
1. **Scegliere i nomi** dei set nuovi PRIMA dell'uso (commento/magic non si cambiano a set attivo): prossimi i 10 di R37 (o 6 senza R35C), Reaper e gli altri EA di Wim.
2. **Decidere la Randomization** del Reaper (0 o 50) e se tenere solo L0/L3.
3. **FTMO:** risposta alla mail sul weekend in Challenge (in attesa); mail con le domande su EA di terzi, stesso EA su piu conti, simboli/server; feed FTMO nel tester (nuovo Free Trial?) per US100.cash, US30.cash, USDJPY FTMO e licenza UBS sul terminale FTMO; set `FTMO/` 21:30 mai provati sul feed FTMO.
4. **Upcomers:** conferma scritta su EA che aprono trade, perdita totale statica o trailing (HWM), regole conto LEGACY; decisione "a mano" finche non cambi idea.
5. **iFunds/Concept:** limite giornaliero ambiguo/non confermato; mail con le domande (la invii tu).
6. **Demo forward a rischio minimo 3-6 mesi** per i candidati B (ClauBigben, YenZoe, NasLory, DowCla...) prima di contarli nella flotta prop.
7. **Quali set di Wim/community** includere nella flotta prop (decisione 01/12: rivalutabili, set ottimizzati e testati da noi).
8. Dopo ogni corsa: mandarmi lo zip; se grande, dividerlo in 2.

## E. RISCHI E LIMITI APERTI (da non dimenticare)
- Quasi tutto e oro, un solo regime 2020-26 (oro in rialzo); i set di Wim/community sono in campione per l'IS di Wim 2012-23.
- Le righe nuove non sono collaudate su Windows; un tester alla volta; MT5 con aggiornamento automatico spento durante le corse.
- Zoe e Artu non leggono il Guardian; guardiano e festivi dipendono dall'installazione corretta.
- Il funded 80k simulato e lordo, un solo regime, 60 combinazioni; le combinazioni con il Max superano il 5% giornaliero senza guardiano.
- [ ] PETROLIO con storico lungo: serve altro broker/feed (VPS: solo 2026, 3,5 mesi; BCM USOIL dal 2024-09). Oil14 pista debole. (Claudio 13/12)
