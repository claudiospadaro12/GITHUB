# Stima dei tempi: GoldenArtu + EmilyXau su una FTMO 2-Step (risultati)

Data: 27/12/2026. Criteri e previsioni scritti prima: `STIMA_TEMPI_ARTU_EMILYXAU_CRITERI_2026-12-27.md`. Script `backtest_runner/simulatore/stima_tempi_artu_emily.py`, dati `STIMA_TEMPI_ARTU_EMILYXAU_DATI_2026-12-27.csv`.

## Tabella (Artu 1,0% per operazione; partenze mensili; giorni di calendario)
| Emily | Finestra | Slippage | Partenze | Complete | Fallite | Non finite | Fase 1 raggiunta | Mediana Fase 1 | Mediana totale | Rendimento annuo |
|---|---|---|---|---|---|---|---|---|---|---|
| PROP | 2020-26 | A nessuno | 65 | 41 | 0 | 24 | 65 | 890 | 1.364 | +4,2% |
| PROP | 2020-26 | M meta | 65 | 0 | 0 | 65 | 32 | 1.904 | - | +2,0% |
| PROP | 2020-26 | B medio | 65 | 0 | 0 | 65 | 0 | - | - | -0,2% |
| PROP | 2020-26 | C stress | 65 | 0 | 52 | 13 | 0 | - | - | -5,4% |
| PROP | 2013-15 | A | 18 | 0 | 0 | 18 | 4 | 678 | - | +4,0% |
| PROP | 2013-15 | B | 18 | 0 | 0 | 18 | 0 | - | - | -2,4% |
| MEDIO | 2020-26 | A | 65 | 62 | 0 | 3 | 65 | 609 | 947 | +6,1% |
| MEDIO | 2020-26 | M | 65 | 2 | 0 | 63 | 47 | 1.731 | 2.172 | +2,2% |
| MEDIO | 2020-26 | B | 65 | 0 | 41 | 24 | 0 | - | - | -1,7% |
| MEDIO | 2013-15 | A | 18 | 4 | 0 | 14 | 8 | 567 | 884 | +5,3% |
| MEDIO | 2013-15 | B | 18 | 0 | 18 | 0 | 0 | - | - | -5,3% |

(Artu 0,9% e le righe C e M del 2013-15 sono nel csv: stesso quadro.)

## Lettura
- **Nemmeno senza slippage i tempi del PDF si avvicinano.** PROP con tester pulito rende circa +4% annuo e ha bisogno di circa 3,7 anni per le due fasi (mediana 1.364 giorni). Il PDF dava 3-4 mesi (rendimento "realistico +12%").
- **Con lo slippage medio misurato (B) la coppia PROP non arriva mai al +10%** (rendimento annuo -0,2%): non fallisce, ma resta ferma. A meta slippage (M) la Fase 1 si raggiunge in 32 partenze su 65, con tempo mediano di circa 5 anni.
- **MEDIO accorcia i tempi in A (circa 2,6 anni per le due fasi), ma con slippage B fallisce nel 63% delle partenze 2020-26 e nel 100% del 2013-15** (stop definitivo del Guardian a -9,5% o -4,7% in un giorno).
- **Il "+8% / +15,6%" del PDF non e riprodotto su PROP.** Il numero piu vicino e Emily MEDIO sulla finestra tick 2025-26 (A: +7,7% annuo, B: +2,6%), cioe una finestra con oro in rialzo e senza slippage reale.
- Il guadagno annuo scende da A a B soprattutto per Emily: il suo guadagno per operazione e dello stesso ordine dello slippage (1,95 USD/oncia), mentre Artu (circa 1 operazione al mese) resta positiva.

## Previsioni
- P1 (B: meno del 10% completa la Fase 1): giusta (0 su 65).
- P2 (A: mediana Fase 1 oltre 365 giorni): giusta (890 e 678).
- P3 (nessuna combinazione con tempo totale sotto 6 mesi): giusta.
- P4 (M: meno del 50% completa le due fasi): giusta (0%).
- P5 (B: almeno il 10% fallisce): mista; falsa per PROP (0 fallite, resta ferma), vera per MEDIO (63-100%).
- P6 (MEDIO accorcia in A e fallisce di piu in B): giusta.
Esito 5 giuste, 1 mista (le previsioni erano in linea con l'aritmetica, quindi poco informative).

## Limiti
Solo profitti chiusi (nessun flottante; Emily non ha la serie intraday), rischio fisso in % di 80.000, finestra 2020-26 con oro in rialzo e 2013-15 con oro in calo, set community sul motore di terzi, partenze mensili sovrapposte (campione effettivo piccolo), Fase 2 partita il giorno dopo la Fase 1. Non e la flotta caricata: questa e la sola coppia del PDF. Nessun consiglio su taglie: decide Claudio.
