# UBS R22d - hangsan_JPYc (USDJPY D1): controllo + 6 varianti nostre, risultati (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR22D_20261205_2251`, 28 passate lanciate, **27 valide**; parser `backtest_pipeline/ubs_r22d_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R22D_2026-12-06.csv`. Criteri e previsioni scritti prima: `UBS_R22D_CRITERI_2026-12-05.md` (soglie non toccate).

**Passata mancante: V5H** (hold-out 2005-12 della variante 5). Il giornale mostra che alle 22:40 il terminale BCM si e' AGGIORNATO da solo (LiveUpdate, build 6380) e si e' riavviato: report non prodotto. E' una misura mancante, non un esito di mercato. Non cambia il verdetto (V5 e' gia' fuori per il tick, vedi sotto).

## Controllo (V0) = R22 al centesimo
W1 2013-19 PF 1,73 / 129 op / +21.219 (R22: 1,73 / 129), W2 2020-26 PF 2,13 / 133 op / +26.946 (R22: 2,13 / 133): riproduzione OK. Tick 2025-26: PF 2,21 su 35 op (+7.193, DD 2,2%); hold-out 2005-12: PF 1,37 su 177 op (+17.647, DD 6,7%, 5 anni su 8 positivi). **Il controllo passa i 4 cancelli.**

## Varianti (PF / operazioni; W1 = 1 minuto 2013-19, W2 = 2020-26, T = tick reali 2025-01..2026-11, H = hold-out 1 minuto 2005-12)
| set | W1 | W2 | T | H | cancelli |
|---|---|---|---|---|---|
| V0 controllo | 1,73 / 129 | 2,13 / 133 | 2,21 / 35 | 1,37 / 177 | passa |
| V1 | 2,00 / 139 | 1,72 / 146 | 1,78 / 39 | 1,32 / 184 | **utilizzabile** |
| V2 | 2,12 / 144 | 1,41 / 152 | 1,44 / 41 | 1,49 / 193 | no: T 1,44 < 0,75 x 2,21 = 1,66 |
| V3 | 2,27 / 115 | 2,00 / 126 | 1,96 / 34 | 1,44 / 166 | **utilizzabile** |
| V4 | 2,20 / 142 | 1,37 / 154 | 1,27 / 41 | 1,42 / 191 | no: T 1,27 < 1,66 |
| V5 | 2,22 / 136 | 1,27 / 141 | 1,42 / 38 | non misurata | no: T 1,42 < 1,66 (H mancante) |
| V6 | 2,03 / 121 | 1,70 / 126 | 2,58 / 32 | 1,38 / 164 | **utilizzabile** |

DD equity massimo 7,35% su 100.000 a 0,1 lotti (tutte le passate); qualita storico 99-100%.

## Verdetto secondo le regole scritte prima
- **Famiglia NON promossa: 3 varianti utilizzabili su 6 (V1, V3, V6), servono >= 4.**
- Lettura di sensibilita (NON e' il verdetto, soglie invariate): il cancello relativo del tick (>= 0,75 del PF del controllo) pesa contro un controllo con 35 operazioni in 23 mesi. Con la sola soglia assoluta T >= 1,15 anche V2 e V4 supererebbero il tick e sarebbero 5 su 6 (V5 senza H misurato). Nessuna variante scende sotto 1,27 al tick e sotto 1,32 nell'hold-out.
- Previsioni: P1 controllo = R22 giusta; P2 H del controllo >= 1,20 giusta (1,37); P3 T del controllo >= 1,15 giusta (2,21); **P4 (>= 4/6 utilizzabili) sbagliata (3/6)**; P5 mediana W2 delle varianti sotto il controllo giusta (1,56 contro 2,13).

## Letture e limiti
- PF per periodo: 2005-12 circa 1,3-1,5, 2013-19 1,7-2,3, 2020-26 1,3-2,1: il vantaggio c'e' in tutte e tre le finestre ma e' piu' basso nel periodo piu' lontano; il periodo di costruzione del set (community) non e' noto, quindi H non e' certificato fuori campione.
- Le varianti sono set DIVERSI della stessa strategia (correlazione fra loro non misurata, probabilmente alta).
- 2025-26 a tick: 32-41 operazioni per variante, poche. USDJPY D1: posizioni di giorni e weekend, NON compatibile con FTMO Standard senza un controllo del venerdi (non misurato).
- 1 minuto sul D1 non gonfia (R7: 0,95), quindi W1/W2/H sono affidabili come ordine di grandezza.
- Nessun consiglio su taglie.

Prossimi possibili (decide Claudio): correlazione di hangsan_JPYc e delle 3 varianti con la flotta; hard SL / chiusura del venerdi se serve per FTMO Standard; set con magic/commento propri solo dopo.
