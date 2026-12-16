# UBS R71 - BK_TSLA A e B: si puo migliorare? Risultati (16/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR71_20261216_1620`, parser `backtest_pipeline/ubs_r71_parse.py`, dati `UBS_NOTTE/RISULTATI_R71_2026-12-16.csv` e `LEVE_R71_RISULTATI_2026-12-16.csv`. Criteri e previsioni scritti prima: `UBS_R71_CRITERI_2026-12-16.md`.

**Validita:** 44/44 passate valide, qualita storico 97%. **Controlli riprodotti:** BKA 432 op PF 1,199 (R66: 432 / 1,20), BKB 322 op PF 1,154 (R66: 322 / 1,15). Selezione per stagione come R66 (S se ingresso in ora legale USA, I altrimenti); finestra 2021-2023 a 1 minuto su `TSLAD_T`, 80.000.

## Leve (PF selezionato per stagione, delta contro il controllo)
| Set | Leva | Parametro | Valore | Op | PF | dPF | Ritenz. op |
|---|---|---|---|---|---|---|---|
| BKA | A01 | minSize -20% | 12500 | 432 | 1,199 | 0,000 | 1,00 |
| BKA | A02 | minSize +20% | 18500 | 428 | 1,195 | -0,004 | 0,99 |
| BKA | A03 | AtrPeriod 2->1 | 1 | 482 | 1,146 | -0,053 | 1,12 |
| BKA | A04 | AtrPeriod 2->3 | 3 | 492 | 1,224 | +0,025 | 1,14 |
| BKA | A05 | DevFactor -20% | 1,2 | 723 | 1,267 | +0,068 | 1,67 |
| BKA | A06 | DevFactor +20% | 1,8 | 308 | 1,207 | +0,008 | 0,71 |
| BKA | A07 | Exit_stop -20% | 23200 | 420 | 1,176 | -0,023 | 0,97 |
| BKA | A08 | Exit_stop +20% | 34800 | 435 | 1,167 | -0,032 | 1,01 |
| BKA | A09 | Exit_limit -20% | 58400 | 432 | 1,171 | -0,028 | 1,00 |
| BKA | A10 | Exit_limit +20% | 87600 | 432 | 1,214 | +0,015 | 1,00 |
| BKB | B01 | minSize -20% | 3000 | 322 | 1,154 | 0,000 | 1,00 |
| BKB | B02 | minSize +20% | 4000 | 322 | 1,154 | 0,000 | 1,00 |
| BKB | B03 | AtrPeriod -20% | 30 | 322 | 1,187 | +0,034 | 1,00 |
| BKB | B04 | AtrPeriod +20% | 46 | 329 | 1,156 | +0,002 | 1,02 |
| BKB | B05 | DevFactor -20% | 1,2 | 548 | 1,109 | -0,044 | 1,70 |
| BKB | B06 | DevFactor +20% | 1,8 | 192 | 1,422 | +0,269 | **0,60** |
| BKB | B07 | Exit_stop -20% | 61600 | 322 | 1,221 | +0,068 | 1,00 |
| BKB | B08 | Exit_stop +20% | 92400 | 323 | 1,212 | +0,059 | 1,00 |
| BKB | B09 | Exit_limit -20% | 58400 | 331 | 1,219 | +0,065 | 1,03 |
| BKB | B10 | Exit_limit +20% | 87600 | 317 | 1,127 | -0,026 | 0,98 |

## Verdetto (regola scritta prima: candidata = dPF >= +0,10 con >= 70% delle operazioni e >= 40 op)
**0 leve candidate su 20, 0 dannose (dPF <= -0,10), 1 leva con meno del 70% delle operazioni (B06).** Nessuna adozione, nessun R72 (era previsto solo per le candidate).
- **BKB B06 (DevFactor +20%) e l'unica col dPF alto (+0,269, PF 1,42) ma con 192 operazioni contro 322 (60%):** fa meno operazioni con PF piu alto = firma classica di sovra-adattamento, e la regola scritta la esclude. Non va promossa a posteriori.
- BKA: la leva migliore e DevFactor -20% (PF 1,267, +0,068) ma con +67% di operazioni (723): e un'altra strategia (piu trade, stesso PF di cornice), non un miglioramento della stessa. Nessuna leva porta BKA stabilmente sopra 1,20 con distanza dal controllo >= 0,10.
- BKB: Exit_stop -20%/+20% e Exit_limit -20% danno tutte +0,06-0,07 (PF 1,21-1,22): **entrambe le direzioni di Exit_stop migliorano di poco = il controllo e in un piccolo avvallamento locale, non una direzione da seguire.** Sotto il +0,10 della regola.
- minSize e inerte in BKB (identico al centesimo), quasi inerte in BKA.
- Il rumore atteso era 1-3 leve sopra +0,10: se ne sono viste 0 che passano tutti i criteri (1 sopra +0,10 ma esclusa per ritenzione).

## Previsioni (scritte prima)
P1 controlli riprodotti 85% -> **giusta**. P2 >= 1 candidata BKA 55% -> sbagliata (0). P3 >= 1 candidata BKB 50% -> sbagliata (0). P4 >= 4 candidate 15% -> giusta (0). P5 dannose > candidate 55% -> sbagliata (0 contro 0). P6 >= 1 leva con < 70% operazioni 70% -> **giusta** (B06 60%). P7 le 4 leve Exit_limit cambiano il PF < 0,05 35% -> giusta (B09 +0,065). P8 >= 1 candidata passa anche B 30% -> giusta (nessuna candidata). **5 su 8.**

## Lettura
BKA e BKB restano NON promossi (PF 2021-23 1,195 e 1,15 contro 1,20: cadevano in R66 e restano uguali). **Non serve recuperarli: BK_TSLA A-D sono la stessa strategia a volatilita con parametri diversi (nota 30/11 sull'Excel Zairex), e BK C e D (KiraTsla = D) passano gia i cancelli in R66 e R68.** Aggiungerli non porterebbe un edge nuovo. Famiglia chiusa; contatore prove Tesla +44 (leve BKA/BKB). Limiti: una sola finestra (2021-23, 1 minuto), 5 parametri su 11 attivi (VolCandles, VolMaxTrades, TrailSL/TrailTP non provati), spread fisso 13 punti (misura in sessione in corso).
