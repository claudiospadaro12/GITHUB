# Conto reale: confronto sulle gambe oro (criteri e previsioni scritti PRIMA, 22/12/2026)

Domanda di Claudio: quante gambe oro tenere sul conto reale (capitale proprio ~1.160 EUR, limite di drawdown scelto 986 EUR), visto che il 21/12 le gambe oro hanno perso insieme (-249 chiusi+flottanti contro un giorno peggiore simulato di -210/-237).

## Dati
R77 (34 report, 17 set del profilo P3 con i lotti reali, 1 minuto, deposito 1.409, anni interi 2020 e 2025; `/tmp/.../r77/rep.pkl`, risultati `report/UBS_NOTTE/RISULTATI_R77_2026-12-17.csv`). Gambe oro = i 15 set oro: GoldenCla, Tommy, Lory, Niky, Max, Emily, ArtuGolden, ZoeGoldie, StefyGold, GoldHarbor, MaxGold, ClauOro, GinoLeoPro, ReapKiraGold, MaxBotOro. YenZoe e DowCla (non oro) restano fuori dal confronto e invariate.

## Scenari (per operazione, lotto vero dal report)
- A: report del tester com'e (1 minuto: nessuno slippage).
- B: A meno lo slippage reale misurato sulla challenge: ingresso 1,95 USD/oncia su ogni ingresso (ordini stop), uscita 0,32 USD/oncia sulle chiusure `sl`; costo EUR = lotto x 93,22 x USD/oncia (valore per 1,00 di prezzo per lotto, BCM reale).
- C: A meno slippage p90 (ingresso 4,29, uscita sl 0,745).

## Metriche
Per gamba e per anno (2020, 2025) e scenario: netto, PF, DD sulla curva dei chiusi, peggior giorno, operazioni, guadagno medio per operazione contro costo medio di slippage. Correlazione dei P/L giornalieri fra gambe (2020+2025 insieme). Concorrenza: massimo numero di posizioni aperte insieme.

## Regola di scelta (scritta prima, nessun peso scelto guardando i risultati)
1. Una gamba e "da tenere" solo se nello scenario B ha netto > 0 in ENTRAMBI gli anni.
2. Fra le gambe da tenere, classifica per il minimo fra i due anni di netto B / DD B della gamba (rapporto netto/DD).
3. Portafogli di N = 3, 5, 8 gambe: le prime N della classifica, con al massimo 1 gamba per famiglia di set (Golden Cla/Max/Lory/Niky/Tommy/Emily = K0xx; ArtuGolden/ZoeGoldie/StefyGold/GoldHarbor/MaxGold/ClauOro = R37; GinoLeoPro; Reaper; MaxBotOro) se possibile; confronto con tutte e 15.
4. Cancelli di accettazione per un portafoglio (scenario B, peggior anno): DD chiuso <= 580 EUR (50% del capitale proprio attuale), peggior giorno <= 174 EUR (15%), netto > 0 in entrambi gli anni.

## Previsioni
P1 almeno 5 delle 15 gambe hanno netto B <= 0 in almeno un anno: 70%. P2 il DD scende meno che proporzionalmente riducendo le gambe (le gambe si muovono insieme): 70%. P3 le 15 gambe insieme NON passano i cancelli del punto 4 nello scenario B: 60%. P4 il portafoglio da 5 gambe passa i cancelli: 45%. P5 il portafoglio da 5 gambe tiene almeno l'80% del netto B delle 15 con meno del 60% del DD: 35%. P6 Reaper e MaxBotOro (lotto dinamico) sono nella meta bassa della classifica: 45%. P7 la correlazione giornaliera mediana fra le gambe oro e >= 0,30: 75%.

## Limiti dichiarati
Due soli anni con oro in rialzo (2020, 2025); selezione sugli stessi anni (in campione); 1 minuto; slippage da 8 ingressi reali; lotto 0,01-0,02 vicino al minimo (rischio di arrotondamento); Reaper e MaxBotOro sono EA di terzi con set nostri. Nessun consiglio su taglie: decide Claudio.
