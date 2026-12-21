# Monte Carlo con oro NON in rialzo (criteri e previsioni scritti PRIMA, 21/12/2026)

**Cosa si misura:** lo stesso Monte Carlo del 21/12 (bootstrap a blocchi di 4 settimane, 5.000 percorsi, Fase 1 80k, Guardian 4,7% / 9,5%, serie a chiusura, report a 1 minuto = slippage del tester zero, quindi si applica x * reale: ingresso oro 2,5 / uscita SL 0,3 USD/oz, indici 1,3 / 1,2 punti, JPY, Tesla come prima) su due finestre in cui l'oro NON sale:
- **F1 = 2021-01..2022-12** (oro -4% nel 2021, ~0% nel 2022; 24 mesi): 7 gambe MEDIO (Emily R25 T12B, Stefy PROP R37 S3PB, YenZoe R27 MEDIOFW2, DowCla R29 MEDIOF60, ScalpTommy R63 MEDIOFW1, Jack e Artu R68 A).
- **F2 = 2013-01..2015-12** (oro -28%, -2%, -10%; 36 mesi): solo le gambe che hanno 2013-15 nel tester: Emily (R25 T12A), Stefy PROP (R37 S3PA), YenZoe (R27 MEDIOFW1 filtrato). DowCla, ScalpTommy, Jack, Artu NON esistono in quel periodo.
Scenari x = 0, 0,55, 1,0, 2,0.

## Previsioni (probabilita' dichiarata)
- P1 (60%): F1 a x1 passate < 70%.
- P2 (65%): F2 a x0 passate < 50%.
- P3 (70%): F1 a x1 fallite > 5%.
- P4 (60%): ScalpTommy ha netto > 0 a x1 in F1.
- P5 (65%): in F2 a x1 le fallite superano le passate.

## Limiti dichiarati prima
Lo slippage reale e' misurato con oro a 3.600-4.000 e in un regime di alta volatilita': su prezzi 1.200-1.800 (F2) in USD/oz costante e' probabilmente PESSIMISTICO (stima, non misura); F2 senza le gambe non-oro; ~6 / ~9 blocchi indipendenti; nessun flottante; set ottimizzati dal fornitore su periodi che includono queste finestre (in campione). Nessun consiglio su taglie.
