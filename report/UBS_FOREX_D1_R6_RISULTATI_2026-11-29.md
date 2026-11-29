# Forex D1 di Wim: risultati R6 (hold-out 2005-12 e tick 2025-26), 29/11/2026
Criteri e previsioni: `UBS_FOREX_D1_CRITERI_2026-11-28.md`. Dati: `UBS_NOTTE/RISULTATI_R6_2026-11-29.csv`. Zip `ANNO_ORO_GRADINI_UBSR6_20261128_2319` (8/8 passate presenti, qualita storico 100% in tutte). Set a 0,1 lotti, deposito 100.000.

| Set | Simbolo | PF 2013-19 (R2) | PF 2020-26 (1 min, R1) | **Hold-out 2005-12 (1 min)** | **Tick 2025-26** |
|---|---|---|---|---|---|
| J035 storyG e345 | USDJPY | 5,11 (41 op) | 2,29 (42 op) | **1,75** (53 op, 6/8 anni +, +512) | 1,49 (**14 op**, +87) |
| J036 storyG g347 | USDJPY | 2,97 (106) | 2,00 (129) | **1,55** (172 op, 7/8, +2.135) | **0,92** (35 op, -65) |
| J030 hangsan bojpy1 | USDJPY | 1,79 (49) | 2,33 (47) | **1,46** (62 op, 5/8, +10.006, DD 4,5%) | **0,44** (12 op, -2.563, DD 4,7%) |
| J004 storyG f356 | EURUSD | 1,39 (72) | 1,35 (74) | **3,12** (78 op, 8/8, +1.225, DD 0,11%) | 1,13 (**21 op**, +42) |

**Verdetto sui criteri scritti** (hold-out PF >= 1,20, utile > 0, >= 20 op; tick PF >= 1,0):
- Hold-out 2005-12: **4/4 passano.** Tick 2025-26: passano 2 (J035, J004), falliscono J036 (0,92) e J030 (0,44).
- **J035** passa i due cancelli ma ha solo 14 operazioni nel tick (e 41 in sette anni nel 2013-19): non valutabile. **J004** (EURUSD) passa tutto: hold-out PF 3,12, 8 anni su 8 positivi, DD 0,11%; ma il tick fa +42 EUR su 21 operazioni (PF 1,13), cioe' un vantaggio quasi nullo oggi; circa 10 operazioni all'anno.
- **I set USDJPY a tick calano molto rispetto al 1 minuto 2020-26** (J036 2,00 -> 0,92, J030 2,33 -> 0,44, J035 2,29 -> 1,49): coerente con il bias del Modello 1 su USDJPY segnalato in R1, ma non separabile da un cambio di regime 2025-26. Per lo stesso motivo il PF dell'hold-out 2005-12 (a 1 minuto, senza tick prima del 2024) puo' essere gonfiato nello stesso modo: va letto come ordine, non come misura.
- Previsioni: H1 (>= 2 passano l'hold-out) SI, e tutti e 4 (previsione 20%) SI; H2 (PF 2005-12 < PF 2013-19) SI; **H3 (>= 3 su 4 con tick PF >= 1,0, previsione 70%) NO (2 su 4)**; H4 (J004 passa l'hold-out, 45%) SI.

## Lettura
Il forex D1 di Wim non da' un terzo EA forte: l'hold-out storico regge, ma nel 2025-26 i set USDJPY non guadagnano a tick e l'unico candidato pulito (J004 EURUSD) ha un vantaggio minuscolo e pochissime operazioni (10 all'anno). Eventuale uso: diversificatore a bassa frequenza (a 0,1 lotti +1.225 EUR in 8 anni nel hold-out), da dimensionare con lotti molto piu' grandi; la sua utilita' per la challenge (+10% in tempi accettabili) e' marginale. Passo successivo possibile solo su J004: perturbazioni +-20% e correlazione; non su J035 (troppo pochi dati), J036, J030.
**Limiti:** un solo feed (BCM); 21 e 14 operazioni nel tick sono poche; il bias del Modello 1 sul forex non e' misurato per il 2005-12; set di Wim/Till/utenti (fuori flotta fino a decisione di Claudio).
