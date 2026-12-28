# UBS R122 — DaxA (DAX_M15_a di Wim) set nostri PROP/MEDIO/ALTO + variante K — risultati (28/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR122_20261228_0010`, parser `backtest_pipeline/ubs_r122_parse.py`, csv `report/UBS_NOTTE/RISULTATI_R122_2026-12-28.csv` e `TRADES_R122_2026-12-28.csv`. Criteri e previsioni scritti prima: `UBS_R122_CRITERI_2026-12-27.md`. **18/18 passate valide** (qualita 99% tick, 89% Dukascopy). Versione A/B scelta per data d'ingresso con l'ora legale USA (come R75/R121).

## Esito per cancello
| Cancello | Esito | Dati |
|---|---|---|
| G0 riproduzione di R75 (N, tick) | **PASSA** | 173 op (168-178), PF 1,07 |
| G1 linearita | **PASSA** | somma |profitti|+|perdite| / N = 19,5 / 39,6 / 65,9 (attesi 16/32/53 ±25%; ALTO al limite, 66 contro 66,25); PF 1,11 / 1,12 / 1,11; lotto reale = 1,22-1,25 x StartLots |
| G2 DD su 80.000 (chiuso, tick) | **PASSA** | PROP 2.672 = 1,11x, MEDIO 5.432 = 1,13x, ALTO 9.093 = 1,14x l'obiettivo; con il DD equity del report (peggiore delle due versioni, non per stagione) 1,25-1,28x; peggior giorno -0,59 / -1,22 / -2,05% |
| G3a K chiude ogni giorno a fine finestra | **SI** | 0% delle operazioni di K esce dopo la finestra (M: 65% tick, 56% 1 minuto) |
| G3b K utilizzabile come Friday-safe | **NO** | tick: netto K -726 contro +2.182 di M, PF 0,95 contro 1,12; 1 minuto: netto 46% di M, PF 1,19 contro 1,31 |
| G4 weekend (P/M/H) | **PASSA: 0** | 0 posizioni a cavallo del sabato su 173 (tick) e 622 (1 minuto) |
| G5 edge | informativo | M tick 2025-01..09 PF 2,06 (72 op); 2025-10..2026-11 PF 0,73 (101 op); 1 minuto 2019-25 PF 1,31, 6/7 anni positivi (2021 1,00, 2024 1,03, 2025 1,83) |
| **G6 segnale per la B** | **SCATTA** | **2026 (gen-nov 13), MEDIO, tick: 78 operazioni, PF 0,62, netto -4.022 (-5,0% di 80.000), 38% vincenti** contro 2025: 95 op, +6.204, 45% vincenti |

Per trimestre (MEDIO, tick): 2025 Q1-Q4 PF 1,89 / 2,85 / 1,73 / 1,19; 2026 Q1 1,25, Q2 0,97, **Q3 0,32 (27 op, -3.804)**, Q4 fino al 13/11 0,53 (11 op).

## Letture
- **Tecnicamente i set nostri funzionano:** si scalano in modo lineare, il lotto e quello atteso, nessuna posizione nel weekend (nel 1 minuto 7 su 622 restano aperte la notte, tutte perdenti: -1.449 / -2.917 / -4.846 per PROP/MEDIO/ALTO; nessuna nel tick).
- **`KillOpen=true` (K) distrugge l'edge**, come sospettato dal criterio: il guadagno sta nelle posizioni che escono dopo la finestra di ingresso. Quindi il Friday-safe di DaxA NON si ottiene cosi; in 7 anni a 1 minuto e 23 mesi a tick il set non ha comunque mai tenuto un weekend, ma e un risultato di questi dati, non una garanzia. Una guardia esterna (tipo FestiviGuard) resterebbe da progettare se si vuole la garanzia.
- **Il problema vero e il periodo recente:** da ottobre 2025 il set perde (PF 0,73 su 101 op, in linea con R75), e il 2026 e negativo in modo netto. Nei dati 2019-2025 a 1 minuto regge (1,31), ma il 2026 non e coperto da quel feed. La B era stata decisa su 2014-2025; questo e il segnale G6 scritto prima.
- Limiti: set di Wim ottimizzato 2020-23, feed Dukascopy con spread fisso, DD equity dei report non per stagione, netto in valore assoluto piccolo a 0,1 lotti; `GER40.cash` (FTMO) non ancora letto; magic 998011-13 non in FestiviGuard.

## Previsioni (9 giuste su 10)
P1 G0 85% giusta · P2 PF tick N < 1,15 90% giusta (1,07) · P3 PF 2026 < 1,00 con >= 40 op 85% giusta (0,62 su 78) · P4 K chiude ogni giorno 55% giusta · P5 K non utilizzabile 60% giusta · **P6 G2 in banda per tutti e tre 30% SBAGLIATA (1,11-1,14x, in banda)** · P7 lotto 1,0-2,0x 80% giusta (1,22-1,25) · P8 linearita 70% giusta · P9 PF L di MEDIO >= 1,20 70% giusta (1,31) · P10 0 weekend 85% giusta.

## Decisione richiesta a Claudio (G6)
Nessuna soglia cambia. La categoria B di DaxA e una tua decisione: confermarla con questo dato (2026 in perdita, PF 0,62 su 78 operazioni), sospenderla in attesa di dati, oppure toglierla. Restano comunque da fare prima di caricarlo su FTMO: specifiche di `GER40.cash`, FestiviGuard con 998011-13, nome definitivo, demo forward. Nessun consiglio su taglie.
