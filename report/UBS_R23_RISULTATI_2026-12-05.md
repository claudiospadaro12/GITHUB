# UBS R23 RISULTATI: i 18 set NOSTRI nel tester (05/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR23_20261205_0008` (36/36 passate valide, qualita storico 98%). XAUUSD 1 minuto, deposito 80.000, set con lotti nostri e nessun override. Parser `backtest_pipeline/ubs_r23_parse.py`; dati `UBS_NOTTE/RISULTATI_R23_2026-12-05.csv`. Criteri/previsioni: `UBS_R23_CRITERI_2026-12-04.md` (non modificati). Finestra A 2013-2015, finestra B 2020-2026 (continue).
**Metrica DD = drawdown equity in USD / 80.000** (come scritto nei criteri; il DD % del report e relativo all'equity del momento e nel 2020-26 e sottostimato perche il saldo cresce fino a 190k+).
## DD (% di 80.000), A / B, contro obiettivo 3 / 6 / 10 e peggior giorno chiuso (% di 80.000)
| Set | PROP | MEDIO | ALTO | peggior giorno ALTO A / B |
|---|---|---|---|---|
| K014 Till H1 | 3,8 / 3,0 | 7,7 / 6,0 | 12,9 / 10,0 | -4,9 / -2,6 |
| K015 Till H4 | 3,3 / 2,0 | 6,7 / 4,1 | 11,2 / 6,9 | -3,0 / -2,3 |
| K030 basa H1 | 5,5 / 3,0 | 11,3 / 6,0 | 18,9 / 10,1 | -4,1 / -5,0 |
| K033 MT4A H1 | 2,9 / 3,4 | 6,0 / 6,9 | 10,0 / 11,6 | -5,3 / -8,1 |
| K035 MT5_A H1 | 3,0 / 2,5 | 5,9 / 4,9 | 10,0 / 8,3 | -3,5 / -5,7 |
| K064 strategy4 H4 | 3,1 / 3,4 | 6,3 / 6,8 | 10,4 / 11,4 | -3,0 / -2,7 |
PF (A / B, uguale nei 3 profili): K014 1,51 / 2,07; K015 1,26 / 1,91; K030 1,28 / 1,96; K033 2,42 / 3,78; K035 1,66 / 3,26; K064 2,16 / 2,04. Operazioni 185-849 per finestra. Netto B (7 anni, 80k): PROP +22k...+37k, MEDIO +44k...+80k, ALTO +75k...+134k.
## Scoperta: il lotto reale NON e sempre StartLots
- **K033 e K035: lotto FISSO = StartLots** (0,25/0,51/0,86 e 0,32/0,64/1,08): il DD in USD non cresce col saldo.
- **K014, K015, K030, K064 (12 set su 18): lotto che scala col saldo e col prezzo** (es. K014 ALTO 2013: 2,19 lotti mediani, nel 2020-26 1,40; StartLots 0,87): StartLots e solo il fattore di scala. Nel nostro 80k reale il lotto parte da quello del saldo di 80k.
## Controlli
1. Lotti = StartLots: 6/18 (K033, K035), NON 16/18 -> **P1 SBAGLIATA**.
2. DD in B fra 0,5x e 1,6x dell'obiettivo: **18/18** (in A: 15/18, fuori i 3 set K030 a 1,85-1,89x). Sopra l'obiettivo in B: 9/18 -> P2 (>= 12) SBAGLIATA.
3. Ordine PROP < MEDIO < ALTO: 6/6 famiglie, in A e in B -> **P5 GIUSTA**.
4. PF >= 1,15 ovunque: si (minimo 1,26). PF di B entro +-20% del PF R20: 12/18 (K014 +29% e K033 +26% fuori) -> P4 SBAGLIATA.
5. Peggior giorno (chiusure, su 80k) <= 4%: PROP sempre (max 2,4%); MEDIO tranne K033 in B (-4,8%); **ALTO supera il 5% giornaliero FTMO in K033 (-5,3 / -8,1), K035 (-5,7) e K030 (-5,0)**: ALTO non utilizzabile senza guardiano su questi set.
6. P3 (>= 3 ALTO sopra il 10% in B): 4/6 -> GIUSTA. **Previsioni giuste: 2 su 5.**
## Lettura e limiti
- I profili PROP e MEDIO rispettano l'obiettivo in modo ragionevole; il K030 ha lotti troppo grandi di circa 1,9x (nella finestra A); K014 ALTO e 1,3x; K033/K035/K064 sono vicini all'obiettivo.
- Fattori di correzione indicativi dei lotti (obiettivo / peggior DD80 delle due finestre): K014 0,78, K015 0,89, K030 0,53, K033 0,86, K035 0,96, K064 0,88. NON applicati: decide Claudio (serviranno set v2 e una nuova prova).
- 1 minuto, set di terzi, hard SL = 0, venerdi non toccato, DD flottante insieme di piu set non misurato (provati uno alla volta, tutti oro).
