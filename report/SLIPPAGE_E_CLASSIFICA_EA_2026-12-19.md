# Slippage sulla challenge FTMO 510359516 e classifica EA per PF (19/12/2026)

Fonte: ReportHistory-510359516.xlsx (03/12 16:00 - 18/12, fase solo EA). Script `backtest_runner/simulatore/slippage_challenge.py`, dati `SLIPPAGE_CHALLENGE_DATI_2026-12-19.csv`. Misura descrittiva, nessun cancello (nessuna previsione scritta prima).
Metodo: slippage = prezzo di esecuzione (Affari) meno prezzo dell'ordine (Ordini); positivo = peggiore per noi. Ingressi: solo ordini stop (il ticket della posizione = ticket dell'ordine). Uscite: ordini con commento [sl X]/[tp X]. Conversione in EUR con il fattore profitto/(movimento x volume x contratto) mediano per simbolo (oro 0,93, US30 0,918, US100 0,936, USDJPY 0,0057 per yen, TSLA 0,941): approssimata.

## Risultato
| Tipo | n | Somma peggiorativa (EUR) |
|---|---|---|
| Ingressi su ordini stop | 14 (13 peggiori, 1 migliore) | **+536,9** (mediana 12,1) |
| Uscite su SL (anche trailing) | 20 | +112,9 |
| Uscita su TP | 1 | -12,3 (migliore) |
| **Totale** | 35 | **+637,5 = 0,8% di 80.000 = 38% della perdita netta -1.667,5** |

Per EA (ingressi + uscite): GoldenEmily 414,5; StefyGold 88,2; YenZoe 64,8; NasLory 39,1; ScalpTommy 11,8; JackTsla 5,7; GoldenZoe 2,1; DowCla 1,9; GoldichiClau 0,3; manuale 8,9.
- Un solo ingresso pesa 243,7 EUR: Emily 09/12 22:44, buy stop 3821,37 eseguito 3829,31 (+7,94 USD/oz, massimo di una barra spike). Senza di lui gli ingressi valgono 293 EUR.
- Oro, ingressi stop: +7,94 / +2,72 / +2,33 / +1,12 / +0,67 / +0,07 USD/oz (6 casi, 3 con spike del 16/12).
- Indici USA: ingressi 0,2-3,4 punti, uscite SL 0,3-3,2 punti: 1-17 EUR a operazione.
- Le uscite su SL sono quasi tutte vicine al livello (mediana pochi euro); fanno eccezione Emily 16/12 15:10 (+1,33 USD/oz = 49,5 EUR) e 09/12 22:46.

## Lettura
- Il costo cade soprattutto sugli ordini stop di Emily e Stefy sull'oro (stessa logica, ordini a livello): media Emily 89 EUR a ingresso (mediana 55) contro un guadagno medio per operazione nel tester di circa 70 EUR (R25: +49.396 / 704); Stefy 46 EUR contro circa 22 (R37 S3MB scalato a 0,26 lotti). Campione: 4 e 2 fill, un giorno di spike: potrebbe essere un'eccezione, non una tassa fissa.
- Il tester a 1 minuto fa eseguire gli stop al livello: questo costo non e simulato. Per misurarlo servirebbero piu settimane di fill reali.
- Non e un difetto delle regole degli EA: e il costo di entrare a stop durante gli spike.

## Classifica EA per PF (dal piu alto al piu basso)
PF = PF nel test sulla finestra recente a 1 minuto (2020-26 oppure 2024-26, secondo quello che abbiamo) con costi del tester. Colonna reale = challenge dal 03/12 16:00, netto di commissioni e swap. Le finestre NON sono identiche (oro e indici in rialzo nel 2024-26): classifica indicativa.

| # | EA | PF test (1 min) | PF tick 2025-26 | Reale (n op) |
|---|---|---|---|---|
| 1 | DowCla MEDIO | 2,76 (2020-26, 295 op) | 2,00 (103 op) | 3 op, 3 vinte, +133 |
| 2 | GoldenArtu | 2,41 (2024-26, 30 op) | 2,38 | 0 operazioni |
| 3 | YenZoe MEDIO | 2,10 (2020-26, 131 op) | 2,14 (35 op) | 1 op vinta, +19 |
| 4 | GoldenZoe | 2,02 (2023-26, Python FTMO, con chiusura venerdi) | n/d | 2 op perse, -440 (PF 0,00) |
| 5 | GoldenEmily MEDIO | 2,01 (2020-26, 704 op) | 2,65 (con trailing TP) | PF 0,12 (4 op), -347 |
| 6 | StefyGold | 1,70 (2020-26, 849 op) | 2,53 (202 op) | PF 3,69 (2 op), +24 |
| 7 | NasLory MEDIO | 1,56 (2024-26, 184 op) | 1,25 (158 op) | PF 0,62 (4 op), -36 |
| 8 | JackTsla MEDIO | 1,55 (2024-26, spread test; 1,33 con spread reale) | n/d | 1 op persa, -227 |
| 9 | ScalpTommy MEDIO v2 | 1,46 (2024-26; 2020-23 1,34) | 1,47 (273 op) | 2 op perse, -344 |
| 10 | GoldichiClau v3.10 | 1,42 (2024-26, 196 op tick 1,41) | 1,41 | PF 0,26 (5 op), -449 |
| 11 | ClauBigben | 1,40 (tester 2022-26) | 1,19 (38 op) | 0 operazioni |

Con il tick l'ordine cambia: Emily 2,65 e Stefy 2,53 salgono in testa, NasLory 1,25 e ClauBigben 1,19 scendono in fondo.
Limiti: finestre diverse, set di terzi in campione, GoldenZoe da Python non da tester, reale 24 operazioni (nessuna significativita). Nessun consiglio su taglie.
