# ORO: stress test del laterale + hedge sui trade perdenti - risultati (23/12/2026)

Criteri e previsioni scritti PRIMA in `report/ORO_LATERALE_HEDGE_CRITERI_2026-12-23.md`. Script: `backtest_runner/simulatore/oro_lat_common.py`, `oro_laterale.py`, `oro_filtri.py`, `oro_hedge.py`. Dati: M1 oro FTMO 2004-2026.11.18 (+ file di dicembre fino al 18/12), liste dei trade dai report del tester (12 gambe UBS MEDIO con venerdi, 2020-26, 6.026 trade; GoldenZoe, GoldichiClau, GoldenArtu dai loro report), dati reali del conto 510359516 al 21/12.

## 1 Il laterale nel tester (regime = ER20 sul solo prezzo; terzili 0,134 / 0,302)
- **Le gambe UBS oro non soffrono il laterale: nessuna ha PF < 1,00 e tutte e 12 hanno PF_lat >= 1,10.** Pool delle 12 gambe: laterale PF 2,18 (2.545 op), direzionale 2,12 (2.163 op). PF_lat < PF_dir solo in 4 gambe su 15 (ClauOro, Lory/Goldie/Hbr sono ~pari).
- Per gamba (PF laterale / direzionale): ArtuGolden 2,03 / 1,86, ClauOro 1,35 / 1,22, GoldHarbor 2,07 / 2,39, GoldenCla 2,62 / 3,00, GoldenEmily 2,27 / 1,98, GoldenLory 1,93 / 2,23, GoldenMax 4,25 / 3,25, GoldenNiky 2,21 / 2,17, GoldenTommy 2,34 / 1,97, MaxGold 2,34 / 1,71, StefyGold 2,01 / 1,90, ZoeGoldie 2,08 / 2,64; nostri: GoldenZoe (45 / 64 op) 2,09 / 1,37, GoldichiClau 1,39 / 1,36, GoldenArtu (13 op, n/g). Tabella completa in `ORO_LATERALE_PF_PER_REGIME_2026-12-23.csv` (n, PF, netto, win rate, DD, serie massima di perdite, media vincente/perdente).
- **Serie massima di perdite consecutive**: piu lunga nel laterale solo in 5 gambe su 15 (ArtuGolden 10 contro 5, GoldHarbor 9 contro 4, GoldichiClau 8 contro 9 [piu lunga nel direzionale], ZoeGoldie 7 contro 3). Nessun effetto sistematico.
- Anno per anno (pool UBS, PF laterale): 2,15 / 1,53 / 1,85 / 3,79 / 1,46 / 5,65 / 1,66 (2020-26): mai sotto 1,4.
- **Lettura:** il laterale D1 (ER20 basso) NON e' il punto debole dei set nel tester; il laterale di dicembre e' di tipo diverso (range giornaliero ~102 USD, ER D1 0,05-0,06 dal 17/12, ma ~15 giorni a 0,11-0,17). Tre cose in piu non misurabili nel tester: lo slippage reale (misurato 1,95 USD/oz sugli ingressi: vedi `SLIPPAGE_RIESECUZIONE_*`, divora il margine di Emily/Stefy/Cla ecc.), i trade con stop trascinato dal trailing TP (-379 il 16/12), e il numero di gambe tutte in perdita lo stesso giorno (stesso mercato).

## 2 Dicembre sul conto reale (15 trade oro dalle ABTG_DEALS, 02-21/12)
Regime d'ingresso: 8 laterali (netto -1.143, 25% vincenti), 5 intermedi (-595), 2 direzionali (-659, 0/2). **Il conto ha perso in tutti i regimi: non e' una prova del laterale** (campione di 15 trade). Il 16/11-18/12 il tester non ha dati (i report finiscono al 30/10): serve R98 a tick per vedere cosa avrebbero fatto i set nel periodo; non preparata.

## 3 Filtri anti-laterale (overlay sul pool di 12 gambe, IS 2020-23, OOS 2024-26; PF base IS 1,87 / OOS 2,22)
| Filtro | IS PF | OOS PF | op tolte | netto | esito |
|---|---|---|---|---|---|
| F1 ER20 >= 0,10 | 1,69 | 2,17 | 28% | 65% | NO |
| F1 ER20 >= 0,15 | 1,67 | 2,25 | 41% | 56% | NO |
| F1 ER20 >= 0,20 | 1,67 | 2,15 | 52% | 43% | NO |
| F1 ER20 >= 0,25 | 1,73 | 2,35 | 60% | 40% | NO |
| F2 stop dopo 3/4/5 perdite, 1 o 5 giorni | 1,86-1,88 | 2,22-2,25 | 0-4% | 97-100% | NO (non batte il casuale) |
| F3 niente ore 21, 11, 8 (FTMO, scelte in IS) | 2,01 | 2,30 | 10% | 96% | passa la lettera, NON adottato |
- **F1 (ER minimo) danneggia:** toglie il 28-60% dei trade e tutto il guadagno in proporzione, PF IS sotto la base: il filtro non seleziona i trade peggiori (coerente col punto 1). **F2 non muove nulla** (le serie lunghe sono rare nel pool).
- **F3 passa il cancello scritto (IS +0,14, OOS +0,08, netto 96%, sopra il 90 percentile dei casuali) ma e' fragile:** le 3 ore sono scelte fra 24 sul campione IS (selezione non corretta nel controllo); **l'ora 21 vale PF 0,69 in IS e 2,64 in OOS (2026: PF 108)** e 4 gambe su 12 la perdono; il vantaggio OOS viene dalle ore 8 e 11 (PF 1,2-1,5, non negative). Non adottato: nessun fuori campione. Resta un'ipotesi da riprovare solo con dati nuovi.
- ATR minimo non provato (range di dicembre ampio). Contatore prove: F1 4 + F2 6 + F3 1 = 11.

## 4 Hedge (pool 12 gambe UBS, 6.026 trade; PF base IS 1,82 / OOS 2,12; netto 204k / 226k; peggior giorno -4.699 / -5.417 pooled)
Trigger = chiusura M5 oltre il prezzo d'ingresso contro la posizione di d x stop (A) o d x ATR H1 (B); hedge opposto di k volte il lotto, slippage 1,95 USD/oz in entrata, 0,32 in uscita, spread+commissione 0,35.
| Variante | IS PF | OOS PF | netto IS/OOS | DD OOS | peggior giorno OOS |
|---|---|---|---|---|---|
| base (nessun hedge) | 1,82 | 2,12 | 204k / 226k | 19.168 | -5.417 |
| A 0,4 x stop, 1:1 | 1,46 | 1,38 | 137k / 98k | 26.759 | -5.789 |
| A 0,6 x stop, 1:1 | 1,59 | 1,53 | 164k / 129k | 25.141 | -7.082 |
| A 0,4, 1,5x | 1,31 | 1,10 | 104k / 34k | 33.911 | -9.683 |
| A 0,4, 2x | 1,19 | 0,93 | 71k / -30k | 50.475 | -15.987 |
| B 1,0 x ATR, 1:1 | 1,14 | 1,45 | 51k / 124k | 41.741 | -7.269 |
| B 0,5 x ATR, 1:1 | 0,84 | 1,13 | -70k / 41k | 39.928 | -6.859 |
| B, 1,5x / 2x | 0,54-0,94 | 0,72-1,22 | negativo in IS | 62-152k | -9,8k / -13,6k |
| **controllo: stop stretto a 0,6 x stop** | 1,66 | 1,75 | 173k / 151k | 18.897 | -5.161 |
- **Nessun hedge migliora PF, DD o peggior giorno in IS e OOS.** Con 1:1 il PF scende da 1,82-2,12 a 1,4-1,6 (A) e peggio con ATR (B apre un hedge su quasi ogni trade); con 1,5x e 2x il DD e il peggior giorno **raddoppiano o triplicano** (effetto martingala: il secondo falso segnale costa il doppio) e a 2x l'OOS va in perdita. Il **controllo 'stop stretto equivalente' fa meglio dell'hedge** in tutte le celle (stessa idea senza il costo della seconda posizione) ma resta sotto la base per PF e netto (1,66 contro 1,82) e il peggior giorno non migliora in modo stabile.
- **Slippage dimezzato o azzerato non cambia il verdetto:** hedge 1:1 A 0,6 x stop a slippage 0,98: IS 1,63 / OOS 1,59; a slippage 0: 1,67 / 1,65: sempre sotto il base 1,82 / 2,12.
- Se fosse permesso, l'hedge non e' proponibile comunque: Upcomers vieta il hedging (T&C 5.2.7) e il grid/martingala (1,5x e 2x); The Concept 12.24 vieta posizioni opposte coordinate fra conti (non nello stesso conto); la regola FTMO sull'hedging non e' stata verificata sul testo. Contatore prove hedge: 24 + 4 controlli + 2 sensibilita' = 30.

## 5 Verdetto per le prop
- **Laterale D1: nessun intervento da fare nel tester; nessun filtro adottato** (F1 danneggia, F2 inutile, F3 fragile). **Hedge: non adottato** (peggiora PF, DD e peggior giorno).
- Se l'obiettivo e' proteggere la challenge in un mese come dicembre, gli strumenti restano quelli che gia' abbiamo: dimensione del rischio (set PROP/MEDIO), numero di gambe sull'oro insieme (stesso mercato: nel 2025-26 il rischio e' il costo dell'esecuzione, non il regime) e il Guardian a 4,7%; la ritirata R76 e' una scelta di Claudio.
- Mancano: il periodo 16/11-18/12 a tick (R98), il flottante nel pool (DD sul chiuso), un controllo per gamba dell'hedge (qui solo pool), il filtro 'chop orario' (ER su H1) mai definito.

## Previsioni (esito)
P1 sbagliata (PF_lat < PF_dir in solo 4/15; pronosticato 85%); P2 sbagliata (Zoe 2,09, Goldichi 1,39); P3 sbagliata (12/12 gambe reggono; 40%); P4 sbagliata (5/15); P5 giusta (F1 non utile); P6 giusta; P7 giusta (a livello di pool); P8 sbagliata (il peggior giorno non migliora in modo stabile); P9 giusta (a livello di pool); P10 giusta (nessuna variante passa); P11 giusta (il controllo 'stop stretto' batte l'hedge). **6 giuste su 11.** Hedge valutato a livello di pool delle 12 gambe, non per gamba (dichiarato).

## Limiti
Liste dei trade da report a 1 minuto (nessun tick), trade BCM con prezzi FTMO allineati in UTC (rumore fino a 2-3 USD nel 2020-24, offset DST non verificato), nessun flottante, hedge simulato senza rifare le decisioni dell'EA, regime D1 poco legato a trade di mediana 30 minuti, 12 gambe sullo stesso mercato (correlate 0,4-0,6), set di Wim in campione.
