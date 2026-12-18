# Scheda di caricamento, conto REALE BCM 10105439 (18/12/2026)

Profilo P3, 17 set. Un grafico NUOVO per ogni riga: simbolo e periodo della tabella, poi EA, scheda Input > Carica > file `<Nome>_REALE.set` (gia in MQL5\Presets dopo la riga `RIGA_PREPARA_REALE`), OK, Algo Trading acceso (sorriso sul grafico). Magic mai uguali, mai cambiati a set attivo. Set provati nel tester con deposito 1.409 (R77): 16 su 17 aprono il lotto scritto; il Reaper ha lotto dinamico.

EA da usare: **Ultimate_Breakout_EA_FES_V9.99** (motore UBS, cartella WIM) per le prime 15 righe; **The Gold Reaper MT5** e **Goldbot One MT5** (Market) per le ultime 2.

| # | Set (file) | Simbolo | Periodo | EA | Magic | Lotto |
|---|---|---|---|---|---|---|
| 1 | GoldenCla_REALE.set | XAUUSD | H1 | UBS | 982012 | 0,01 |
| 2 | GoldenLory_REALE.set | XAUUSD | H1 | UBS | 982042 | 0,01 |
| 3 | GoldenTommy_REALE.set | XAUUSD | H4 | UBS | 982032 | 0,01 |
| 4 | GoldenNiky_REALE.set | XAUUSD | H4 | UBS | 982052 | 0,01 |
| 5 | GoldenMax_REALE.set | XAUUSD | H1 | UBS | 982022 | 0,02 |
| 6 | GoldenEmily_REALE.set | XAUUSD | H1 | UBS | 982062 | 0,02 |
| 7 | StefyGold_REALE.set | XAUUSD | H1 | UBS | 992032 | 0,01 |
| 8 | MaxGold_REALE.set | XAUUSD | H1 | UBS | 992052 | 0,01 |
| 9 | ArtuGolden_REALE.set | XAUUSD | D1 | UBS | 992012 | 0,01 |
| 10 | ZoeGoldie_REALE.set | XAUUSD | D1 | UBS | 992022 | 0,01 |
| 11 | GoldHarbor_REALE.set | XAUUSD | D1 | UBS | 992042 | 0,01 |
| 12 | ClauOro_REALE.set | XAUUSD | D1 | UBS | 992062 | 0,01 |
| 13 | GinoLeoPro_REALE.set | XAUUSD | D1 | UBS | 989012 | 0,02 |
| 14 | YenZoe_REALE.set | USDJPY | D1 | UBS | 983012 | 0,14 |
| 15 | DowCla_REALE.set | U30USD | M15 | UBS | 984012 | 0,20 |
| 16 | MaxBotOro_REALE.set | XAUUSD | D1 | Goldbot One MT5 | 988012 | 0,01 |
| 17 | ReapKiraGold_REALE.set | XAUUSD | H1 | The Gold Reaper MT5 | 987012 | dinamico 0,01-0,03 |

## Prima di cominciare
1. Terminale reale: Strumenti > Opzioni > Expert Advisor: consenti trading algoritmico e aggiungi tra gli URL consentiti `https://www.tradewithwim.com` e `https://forexeasolutions.services` (la riga `RIGA_PREPARA_REALE` dice se ci sono gia).
2. Motore UBS: la riga lo copia dal tuo terminale FTMO se manca; la licenza UBS e legata al numero di conto (fino a 10 attivazioni per EA): il 10105439 ne usa una. Reaper e Goldbot: Market > Acquistati > Installa (non si copiano).
3. Apri una volta i grafici di XAUUSD, USDJPY e U30USD per scaricare lo storico.

## Ordine consigliato
Righe 1-13 (lotto fisso sull'oro), poi 14-15 (YenZoe, DowCla), poi 16, per ultimo 17 (Reaper, lotto dinamico). Dopo ogni gruppo di 3-4 set controlla che il giornale non dia errori (Invalid stops, not enough money, URL non consentito).

## Dopo il primo ordine di ogni set
Confronta il Volume in Operazioni con la colonna Lotto. Se non coincide, ferma quel set (stacca l'EA a conto piatto) e dimmelo: lo correggo e rifaccio solo quello. Poi chiudi e riapri il terminale una volta (salva i profili) e lancia `RIGA_CONTROLLA_REALE`.

## Limiti dichiarati
Provato solo nel tester BCM (1 minuto, profitti chiusi, 2020 e 2025 con oro in rialzo); nessun flottante, nessuna commissione; DD reale probabilmente piu alto di quello simulato (349 / 516 EUR a saldo chiuso, limite tuo 986). Venerdi: FridayEnd 20:30 server BCM nei set UBS; Reaper FridayStopHour 19. Nessun consiglio su taglie: decidi tu.
