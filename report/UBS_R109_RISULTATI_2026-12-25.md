# R109 — petrolio P19 / P20 / P35 a tick reali e con chiusura del venerdi — RISULTATI (25/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR109_20261225_2135`, parser `backtest_pipeline/ubs_r109_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R109_2026-12-25.csv`. Criteri e previsioni scritti prima: `UBS_R109_CRITERI_2026-12-25.md`. USOIL (WTI BCM, storico dal 2024-09), 0,1 lotti (= 10 barili), deposito 100.000, motore UBS 9.5.

## Risultati per passata (PF / operazioni / netto su 100.000 / DD equity)

| set | C (1 min 2024-26) | T (tick 2025-26) | U (1 min 2025-26) | F (tick, venerdi 20:30) |
|---|---|---|---|---|
| P19 H1 | 1,96 / 115 / +135 | **1,57 / 105 / +90 / 34 (0,03%)** | 2,03 / 104 / +129 / 28 | **1,68 / 89 / +87** |
| P20 H1 | 1,34 / 250 / +90 | 1,03 / 221 / +7 | 1,32 / 224 / +78 | 1,04 / 209 / +10 |
| P35 D1 | 1,31 / 55 / +107 | **1,40 / 55 / +142 / 102 (0,10%)** | 1,31 / 55 / +107 | **1,82 / 53 / +168** |

Controlli C = R91 al centesimo (115 / 1,96; 250 / 1,34; 55 / 1,31). Qualita storico 99-100%.

## Cancelli

- **G0** 12 valide, controlli riprodotti: PASSA.
- **G1** tick PF >= 1,15 con >= 50 op (>= 20 per P35): **P19 PASSA (1,57 / 105), P35 PASSA (1,40 / 55), P20 NO (1,03)**.
- **G2** T/U >= 0,75: P19 0,77, P35 1,07 (P20 0,78 ma cade su G1).
- **G3** DD tick <= 1,5x quello a 1 minuto e <= 10%: P19 1,23x, P35 1,00x. PASSA.
- **G4** senza i 3 migliori: P19 1,48, P35 1,15 (>= 1,05). PASSA.
- **G5** venerdi: F19 85% delle operazioni di T, PF 1,68, 0 posizioni a cavallo del sabato; F35 96%, PF 1,82, 0 a cavallo. PASSA. P20 F: 95% ma PF 1,04.

**Esito: P19 e P35 passano tutti i cancelli G0-G5; P20 no.** Candidati, NON promozione.

## Cose da sapere (limiti)

- **Netto minuscolo:** +90 / +142 su 100.000 a 0,1 lotti (10 barili); guadagno medio per operazione P19 0,85 USD (circa 8,5 centesimi/barile), P35 2,59 USD (26 centesimi/barile). Spread e slippage reali sul petrolio di BCM/FTMO non misurati: pochi centesimi di slippage per operazione pesano.
- **Regime:** il 2026 pesa il 79% (P19) e l'83% (P35) del netto tick; PF 2025 T19 1,27 e T35 1,15 (positivi ma bassi), PF 2026 1,79 / 1,62. Storico USOIL solo da 2024-09: 14 mesi con operazioni. In campione di Wim e screening scelto su questa stessa finestra (R91).
- **P35 D1 senza venerdi tiene posizioni nel weekend (19 su 55); la versione F le chiude tutte e il PF sale (1,40 -> 1,82, netto 142 -> 168):** una sola finestra, non una regola.
- P19 e H1 intraday (durata mediana 0,9 h, p90 15 h; 0 weekend anche senza F); P20 (4 weekend su 221) e fragile (senza top3 0,86, 2025 PF 0,66).
- Short di P19 PF 1,71, long 1,42 (entrambi positivi); P35 long 1,71, short 1,11.
- Correlazione con la flotta non misurata in questo giro (nel report CORR_OIL14 precedente il petrolio era scorrelato; set diversi).
- Non Friday-safe come consegnati P20 e P35 (la versione F richiede `UseTradingTimeZones/KillOpen`); FestiviGuard non copre ancora il petrolio.

## Previsioni (scritte prima) — 7 giuste su 10

P1 giusta (12 valide). P2 giusta (controlli = R91). P3 **sbagliata** (45%: P19 passa). P4 giusta (P20 non passa). P5 **sbagliata** (40%: P35 passa). P6 giusta (almeno un set passa: due). P7 giusta (T/U mediano 0,78 < 0,85: 0,77 / 0,78 / 1,07). P8 **sbagliata** (nessun set H1 > 5% a cavallo: P20 1,8%, P19 0%). P9 giusta (F >= 80% in tutti: 85 / 95 / 96%). P10 giusta (2026 > 50% in 3 set su 3).

## Prossimi passi possibili (decide Claudio)

1. Varianti nostre +-20% di P19 (stile R35/R61) e controllo di robustezza; P35 solo se interessa il D1.
2. Correlazione con la flotta e giorno peggiore insieme.
3. Specifiche di USOIL/oil su FTMO (simbolo, contratto, spread, orario, swap) e storico lungo da un altro feed prima di qualunque set PROP/MEDIO/ALTO; nome suo PRIMA dell'uso.
Nessun consiglio su taglie.
