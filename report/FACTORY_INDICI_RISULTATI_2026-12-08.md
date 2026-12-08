# EA Factory, famiglie nuove su INDICI: risultati (08/12/2026)

Criteri e previsioni scritti PRIMA: `FACTORY_INDICI_CRITERI_2026-12-08.md` (nessuna soglia, regola o cancello cambiato dopo i numeri). Script `ea_factory/indici_famiglie.py`, verdetti `ea_factory/verdetti/INDICI_<A-E>_2026-12-08.md`, specifiche descrittive `ea_factory/specs/indici/`. Paniere D1 (Nasdaq100, Dow30, DAX, CAC40, Nikkei225, HangSeng; C solo i primi 4), IS 2004-14, OOS 2015-22, HO 2023-26, costi 0,02% + swap 5%/2%, chiusura all'ultima barra della settimana (niente weekend).

## Esiti (PF netto; n = operazioni; rango = ingressi casuali, richiesto >= 95)
| Fam. | IS | OOS | HO | n IS+OOS | Anni+ | Costi x2 | Plateau | Rango IS/OOS | Esito tribunale |
|---|---|---|---|---|---|---|---|---|---|
| A MR7V (ritorno alla media 7 gg + vol-proxy) | 1,06 | 0,96 | 0,87 | 627 | 63% | 0,95 | 38% | 64 / 54 | SCARTA |
| B REGSW (regime settimanale long/short) | 0,98 | 0,88 | 1,00 | 3.568 | 32% | 0,86 | 0% | 50 / 9 (bandiera) | SCARTA |
| C OPEX (settimana di scadenza) | 1,25 | 1,10 | 0,95 | 901 | 63% | 1,08 | 100% | 96 / 54 | SCARTA |
| D NR7 (rottura dopo compressione) | **1,28** | **1,21** | 1,04 | 4.178 | 89% | 1,16 | 100% | 100 / 100 | **PROMUOVI dai cancelli, poi INVALIDATO (sotto)** |
| E WREV (inversione relativa settimanale) | 0,95 | 1,02 | 0,86 | 1.974 | 47% | 0,92 | 0% | 49 / 84 | SCARTA |

Previsioni: PROMUOVI prevista 6% / 3% / 2% / 1% / 1% (almeno una: 10%): **uscita D, la meno probabile (1%)**. PF IS >= 1,25: A previsto 35% (no), C 12% (no: PF IS 1,25 arrotondato, sotto il cancello di pochi millesimi; cade comunque su OOS 1,10), D 8% (si). Rango casuale di C: IS 96 ma OOS 54 (previsione 10%: ok). Lordo di costi: A 1,08, B 1,02, C 1,30, D 1,35, E 1,05.

## D (NR7): superato il tribunale, ma NON e' un candidato
Il tribunale dice PROMUOVI (PF 1,28/1,21, 4.178 operazioni, 5 mercati su 6 con PF > 1, plateau 8/8, rango casuale 100/100). Controlli POST HOC (non cambiano il verdetto scritto, ma ne limitano il valore; script `ea_factory/indici_D_*.py`):
1. **Il vantaggio e' sottile:** R medio netto 0,045; con 0,03 ATR di slittamento sul livello PF 1,08, con 0,05 ATR 0,97. HO 2023-26 = 1,04 (0,94 con 0,02 ATR). Fra le altre esposizioni: stesso meccanismo su TUTTI i giorni (non solo NR7) PF 1,06.
2. **Dati negoziabili: l'effetto sparisce.** Sul Dow con minuti reali FTMO `US30.cash` (sessione cash 16:30-23:00 server, 2020-26, 240 operazioni): PF 0,81 sia con il modello a barra giornaliera sia con la sequenza esatta a minuti (l'ipotesi dell'ordine di tocco e' quindi neutra). Sugli stessi giorni il D1 Yahoo da' PF 1,34. **Ibrido: Yahoo con la sola apertura sostituita da quella FTMO: PF 0,83** (massimo/minimo/chiusura FTMO: 0,78). Le aperture Yahoo (media 0,17 ATR di differenza) non sono prezzi negoziabili: i riempimenti "in gap" e la scelta del lato ne beneficiano. Lettura: l'edge della famiglia D sui D1 Yahoo e' in buona parte un artefatto dell'apertura ufficiale dell'indice.
3. Su 1990-2003 (4 mercati, aperture buone) PF 1,62, ma stesso dato Yahoo con la stessa apertura: non e' una conferma indipendente del dato.
**Conclusione:** D non va in flotta. Per usarla servirebbero minuti reali di CFD per ogni mercato del paniere (qui solo il Dow 2020-26 e Nasdaq/S&P, dove Nasdaq100 aveva gia' PF 1,00). Nota estesa alle altre famiglie: tutte le famiglie "all'apertura" qui sono sensibili alla stessa apertura Yahoo, quindi i loro PF (gia' sotto soglia) sono se mai ottimistici.

## Regola fissa 'si puo' migliorare?' (ea_triage_routine STEP 1-2, leve scelte su IS 60%, giudicate su OOS 40%)
- A (627 operazioni): SCARTA, nessuna leva porta il PF OOS a >= 1,05 (lordo +0,011 R contro costi 0,012 R).
- C (901): SCARTA, nessuna leva.
- B (3.568): formalmente PROCEDI con 'solo simboli con PF IS >= 1' (Nikkei, Nasdaq, HangSeng: PF IS 1,04 / OOS 1,08): una leva su 4, PF ben sotto i cancelli del tribunale (1,25): non promossa, nessuno STEP 3.
- E (1.974): PROCEDI con 'solo long' (IS 1,09 / OOS 1,07): e' il drift del lato long degli indici, non la regola; sotto i cancelli, non promossa.
Archivio: `ea_triage_routine/SCARTATI/Indici_{A,B,C,E}_20261208/`. D non triagiata (PROMUOVI dai cancelli).

## Contatore e limiti
Contatore `trial_counter.json`: 5 candidati nuovi (`idx_A`..`idx_E`, uno per famiglia; prove di plateau e di leva non sono candidati, 16+16+4+8+4 vicini e 4 leve x 4 famiglie elencati sopra). Il file e' scritto in concorrenza da altre sessioni (aggiornamenti persi): ho riallineato le chiavi `idx_*` in coda.
Limiti: D1 Yahoo di indici cash (non CFD), aperture non negoziabili, barre giornaliere, costi stimati, nessun tick, una sola specifica di riferimento per famiglia (nessuna griglia); A e' parente di RSI(2)/IBS (stessa conclusione); Nikkei/HangSeng con orari e festivi diversi nel paniere. Nessun feed BCM/FTMO provato. Nessun consiglio su taglie.
