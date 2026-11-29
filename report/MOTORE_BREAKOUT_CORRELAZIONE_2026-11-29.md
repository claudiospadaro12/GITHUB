# Correlazione del motore di breakout nostro (oro, famiglia 2) con GoldenZoe e GoldJack (29/11/2026)
Serie: cella di riferimento (P3, filtro compressione, SL 1,0 ATR, TP 3R, gap realistico, costo 0,35) in R per operazione, datata al giorno; GoldenZoe ricostruito in R (datato all'uscita, `ubs_corr_terzo_ea_goldenzoe.py`); GoldJack = set n. 4 da R4 (2004-12, 2025-26) e R5 (hold-out 2023-24), in euro. Correlazione di Pearson su somme per mese e per settimana (la scala non conta). Soglia di progetto |rho| <= 0,5.

| Periodo | Riferimento vs GoldenZoe (mensile) | IC 95% | Famiglia 45 celle vs GoldenZoe | Riferimento vs GoldJack (mensile / settimanale) |
|---|---|---|---|---|
| 2004-26 (266 mesi) | **0,03** | -0,09 / 0,14 | 0,18 | n.d. |
| 2004-12 | 0,04 | -0,15 / 0,23 | 0,17 | 0,12 / 0,08 |
| 2013-22 | 0,07 | -0,11 / 0,25 | 0,23 | n.d. (nessun dato GoldJack) |
| 2023-26 | -0,14 | -0,41 / 0,14 | 0,11 | HO 2023-24: -0,28 (24 mesi) / 0,00; 2025-26: 0,00 / 0,11 |
Settimanale riferimento vs GoldenZoe: 0,02 (22 anni), 0,05 / 0,03 / -0,01 per periodo. Rendimento giornaliero dell'oro contro R del breakout: 0,01 (non e' un trend travestito). Somma R del breakout nei mesi con GoldenZoe in perdita (113): +6,4; con GoldenZoe in guadagno (112): +27,3; mesi senza chiusure GoldenZoe (41): +17,1: **non perde nei mesi in cui perde GoldenZoe, ma guadagna meno** (non e' una copertura, e' indipendente).

## Lettura
1. **Scorrelato dai due EA oro** (|rho| <= 0,14 su tutta la griglia di periodi; i campioni 2023-26 e HO sono piccoli: 22-46 mesi, IC larghi). Anche la famiglia di 45 celle sta sotto 0,25.
2. Spiegazione plausibile: GoldenZoe e un trend H4 long che tiene giorni, GoldJack e un set a pochi minuti su livelli diversi, il breakout nostro entra solo dopo un giorno compresso e esce a fine giornata: eventi diversi nel tempo. Ma tutti e tre sono sull'oro: **il rischio comune e' il mercato** (un mese di oro impazzito colpisce tutti), che la correlazione dei profitti realizzati non mostra; il DD flottante insieme non e' stato misurato.
3. Il difetto resta quello del trasferimento: vantaggio non riprodotto su indici; PF a un solo mercato e a 1 minuto (non tick); ~15 operazioni all'anno, quindi contributo piccolo alla challenge.
## Limiti
Correlazione dei profitti a chiusura, non del flottante; GoldenZoe e' una ricostruzione H4 (non il suo log reale); per GoldJack mancano 2013-22. Una sola finestra storica per il breakout (oro 2004-26).
## Prossimo
EA MQL5 nostro e prova a tick reali BCM 2024-26 (riga per il PC), poi simulatore challenge 80.000 con i tre candidati e correlazione sul flottante.
