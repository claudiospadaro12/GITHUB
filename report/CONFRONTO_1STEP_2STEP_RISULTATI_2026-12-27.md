# Confronto FTMO 1 Step (trailing + consistency) contro FTMO 2 Step — risultati (27/12/2026)

Criteri e previsioni scritti prima e committati (`CONFRONTO_1STEP_2STEP_CRITERI_2026-12-27.md`, commit 5db5e962c). Simulatore `backtest_runner/simulatore/c2s_sim.c`
(verificato con 5 serie di prova: 12 giorni e 8 giorni con minimo 4 giorni di trading, perdita giornaliera, perdita totale), driver `c2s_drive.py`,
analisi `c2s_an.py`, output `CONFRONTO_1STEP_2STEP_{BEAR,RALLY}_OUTPUT_2026-12-27.txt`, top 300 `..._TOP300_...csv`. Nessun consiglio su taglie.

Stesse serie e varianti del test 1 Step: calo 2021-22 (39 partenze, 227.656 varianti) e rialzo 2024-26 (57 partenze, 464.090 varianti), slippage A/B/C.
2 Step: +10% poi +5%, perdita 10% statica per fase, giornaliera 5%, Guardian 4,7% / 9,5%, minimo 4 giorni per fase. 1 Step: trailing + consistency come nel test precedente.

## Risultati in breve

| Misura | Calo 2021-22 | Rialzo 2024-26 |
|---|---|---|
| Ammesse 1 Step (0 fallite in A, B, C) | 11.746 | 161.171 |
| Ammesse 2 Step (idem; rialzo: tutte le 57 partenze completate) | 24.178 (x 2,06) | 177.078 (x 1,10) |
| Ammesse in entrambe / solo 1S / solo 2S | 11.725 / 21 / 12.453 | 107.639 / 53.532 / 69.439 |
| Fallite medie per partenza (B, C) 1S TC contro 2S | 18,6 / 29,9 contro 12,9 / 26,8 su 39 | 0,71 / 9,24 contro 0,31 / 6,05 su 57 |
| Giorni mediani per passare (migliori con tetto 2,5%, C) | 1S 159 contro 2S 247 (la migliore del 1S) | 1S 68 contro 2S 110-114 |
| Rapporto giorni 2S/1S, combinazioni ammesse in entrambe (C) | 1,52 (quartili 1,29-1,72) con tetto 2,5%; 1,85 con tetto 2,0% e DD 5% | 1,62 (1,52-1,73); 1,61 (1,54-1,70) |

- **Il 2 Step fallisce meno ma impiega circa 1,6 volte i giorni.** La perdita statica e il giornaliero al 5% sono limiti piu larghi del trailing 10% e del giornaliero 3% del 1 Step. Il prezzo e il secondo passaggio (+5%), con il minimo di 4 giorni.
- **Rialzo:** tutte le combinazioni di riferimento passano 57/57 in A, B e C in entrambi i casi; la migliore del 1 Step passa in 95 giorni (C) contro 180 del 2 Step; R1 82 contro 128, R2 85 contro 131, R3 88 contro 157, R4 93 contro 162.
- **Calo, combinazioni spinte:** R1 e R2 con slippage B/C perdono molto meno in 2 Step. R1 B: 22 fallite su 39 (1S) contro 8 (2S); R2 C: 34 contro 5. Il peso e del trailing e del giornaliero al 3%.
- **Calo, la migliore del 1 Step** (Lory PROP + Tommy ALTO + Yen PROP + Jack MEDIO, Artu 0,9): 0 fallite in A, B, C anche in 2 Step. Completa in 2 Step 37/39 (A), 30/39 (B), 25/39 (C), mediana 166 / 195 / 247 giorni, contro 39 / 39 / 38 e 93 / 114 / 159 giorni del 1 Step. **Le non finite sono quasi tutte dovute all'orizzonte:** le serie del calo finiscono a fine dicembre 2022; delle 14 partenze non finite in C 9 avevano meno di 247 giorni disponibili (la mediana di completamento) e nessuna e fallita. La quota completata del 2 Step nel calo e quindi un limite inferiore.
- **Con tetto giorno peggiore 2,0% e DD chiuso 5%** (881 ammesse in entrambi): la migliore del 1 Step completa 69% in C (194 giorni); la stessa combinazione in 2 Step solo 15% in C (315 giorni) e 62% in B, di nuovo per orizzonte (serve piu di un anno).
- **Guardian:** mediana di scatti 0 in tutte le classifiche.

## Previsioni (scritte prima): 6 giuste su 6
- P24 (65%) rapporto giorni 1,3-1,8 nel rialzo: giusta (1,62).
- P25 (65%) ammesse 2S >= 1S nel calo: giusta (24.178 contro 11.746).
- P26 (80%/90%) la migliore 1S completa meno del 97% e con mediana > 159 giorni in 2S: giusta (64%, 247 giorni; ma in gran parte orizzonte).
- P27 (70%) R1 B e R2 C con meno fallite in 2S: giusta (8 contro 22 e 5 contro 34).
- P28 (35%) la migliore 2S nel calo con tetto 2,5% completa >= 97% in C: non successa (69%), giusta.
- P29 (50%) ammesse 2S rialzo >= 70% di quelle 1S: successa (110%), giusta.

## Limiti
- Fase 2 che parte il giorno dopo il passaggio della fase 1 con saldo nuovo (nella realta passano alcuni giorni); minimo giorni con proxy (giorno con profitto o minimo flottante non nullo).
- Una sola finestra di calo (15 mesi, orizzonte che taglia le partenze tardive) e una di rialzo; set di terzi in campione; nessun costo del conto, quota rimborsata, split ne taglie confrontati (1 Step ufficiale senza 80k).
- Trailing 1 Step: tetto non verificato; flottante oro 2021-22 meno affidabile; Goldichi e ClauBigben assenti; nessun funded (weekend/news) modellato.
- Nessuna indicazione su quale prendere: il confronto dice solo che il 2 Step e piu permissivo sui limiti e piu lungo nel tempo, a parita di combinazioni.
