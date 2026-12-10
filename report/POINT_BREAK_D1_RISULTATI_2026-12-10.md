# Point Break (Bertacchi) in D1 - risultati (10/12/2026)
Criteri e previsioni scritti prima: `POINT_BREAK_CRITERI_2026-12-10.md`. Script `backtest_runner/simulatore/point_break_d1.py`, dati `POINT_BREAK_D1_RISULTATI_DATI_2026-12-10.csv`. 33 mercati D1 (Yahoo, futures continui), long+short, pooled; PF in R netto di costi (0,05% + 3%/anno finanziamento; cripto 0,2%).

| cella | n IS | PF IS (lordo) | n OOS | PF OOS (lordo) | PF HO | costi x2 | anni+ | setup saltati R/R<1 | rango casuale |
|---|---|---|---|---|---|---|---|---|---|
| A k3 senza stoc | 3.067 | 0,82 (0,92) | 1.313 | 0,99 (1,11) | 0,86 | 0,78 | 19% | 61% | 42 |
| A k3 stoc | 2.185 | 0,84 (0,94) | 964 | 1,00 (1,12) | 0,92 | 0,79 | 32% | 58% | 58 |
| A k5 senza | 856 | 0,79 (0,88) | 412 | 0,93 (1,04) | 0,81 | 0,74 | 37% | 85% | 18 |
| A k5 stoc | 620 | 0,74 (0,84) | 301 | 0,92 (1,03) | 0,77 | 0,71 | 35% | 83% | 9 |
| B (M) k3 senza | 87 | 0,55 | 46 | 1,27 | 1,82 (12 op) | 0,68 | 36% | 97% | 19 |
| B k3 stoc | 72 | 0,59 | 40 | 1,11 | 1,60 (12 op) | 0,67 | 36% | 97% | 20 |
| B k5 senza | 11 | 1,78 | 10 | 1,73 | - | 1,58 | 59% | 99% | 92 |
| B k5 stoc | 9 | 3,49 | 10 | 1,73 | - | 2,13 | 67% | 99% | 98 |

**Esito: 0 celle su 8 passano i cancelli (PF IS >= 1,25, OOS >= 1,15, n >= 200, anni positivi >= 60%, costi x2 >= 1,10, rango casuale >= 95).** Il PF lordo della montagna (A) e' sotto 1 in campione (0,84-0,94) e appena sopra in OOS (1,03-1,12): nessun vantaggio, i costi lo rendono negativo. Il rango casuale (42-58 per A k3) dice che il segnale non batte entrate casuali con le stesse distanze. Le celle B k5 con PF alto hanno 19-21 operazioni: non giudicabili (n < 200), nessuna promozione. Nessuna cella con PF IS >= 1,10 e n >= 200: il triage 'si puo migliorare?' non ha leve da provare. Contatore prove +8.

**Previsioni: 6 su 7 giuste** (P1 no, P2 si, P3 filtro stocastico non migliora in modo coerente: +0,02 / -0,04 / +0,04 sulle celle con campione; P4 SBAGLIATA: PF lordo IS 0,84-0,94, sotto l'intervallo 0,95-1,10; P5 B non migliore di A; P6 rango mediano 31; P7 setup saltati 58-99%).

**Limiti:** traduzione meccanica con lacune (pivot sulle chiusure, ruolo dello stocastico ipotizzato, buffer dello stop, bersaglio = banda centrale con R/R >= 1 che scarta la maggior parte dei setup, M richiede una valle di 1 ATR); i pattern del corso sono riconosciuti a occhio e potrebbero essere piu selettivi. Un test fedele richiederebbe le regole discrezionali del corso, quindi Point Break resta come strumento da diario e non come EA. Dati Yahoo continui (rollover non perfetto).
