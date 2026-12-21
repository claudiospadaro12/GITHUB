# Monte Carlo sulla flotta con report a tick (criteri e previsioni scritti PRIMA, 21/12/2026)

**Cosa si misura:** rifare il Monte Carlo del 21/12 sulla finestra dei TICK REALI (2025-01-01 .. 2026-11-13, 22 mesi) con 7 gambe UBS dal tester: GoldenEmily MEDIO (R70 C0T), StefyGold (R37 S3MT, MEDIO scalato a PROP 0,23/0,45), YenZoe MEDIO (R27 MEDIOFT1), DowCla MEDIO (R29 MEDIOF60T), ScalpTommy MEDIO (R63 MEDIOFT, NUOVA gamba), JackTsla e ArtuTsla MEDIO (R68, solo 1 minuto: nessun tick). Confronto con le STESSE gambe a 1 minuto sulla stessa finestra.
**Non incluse (nessun report a tick o in container):** Zoe, Artu, ClauBigben (solo simulatori Python), GoldichiClau (tick con rischio non verificato), NasLory (R33 non nel container).

## Metodo (identico al Monte Carlo del 21/12)
Bootstrap circolare a blocchi di 4 settimane, 5.000 percorsi, challenge 80k fase 1 (target +10%, giornaliero 5%, totale 10%, Guardian 4,7% / 9,5%), serie a chiusura, tetto 600 giorni, K = 1.
**Slippage:** scala x = multiplo del reale misurato (ingresso oro 2,5, uscita SL 0,3 USD/oz; stesse costanti degli altri indici/JPY/TSLA del 21/12). Per i report A TICK si sottrae lo slippage d'ingresso che il tester ha gia' (misurato dall'ordine contro il deal, per gamba): slippage applicato = max(x * reale - tester, 0). Per i report a 1 minuto (tester = 0) si applica x * reale. Scenari x = 0, 0,55, 0,75, 1,0.

## Previsioni (probabilita' dichiarata)
- P1 (70%): a x0 tick passate >= 95%.
- P2 (55%): a x1,0 le passate a tick superano quelle a 1 minuto di almeno 5 punti (il tick ha gia' parte dello slippage).
- P3 (55%): a x1,0 (tick) passate < 60%.
- P4 (80%): ScalpTommy a x2 ha ancora netto positivo (indici, slippage in punti piccoli).
- P5 (60%): a x0,55 (tick) passate >= 85%.
- P6 (65%): la finestra e' favorevole (oro in rialzo 2025-26): il giorno mediano dei passati a x0 e' <= 150.

## Limiti dichiarati prima
22 mesi = ~5 blocchi indipendenti; oro in rialzo; Jack/Artu a 1 minuto; 7 gambe su 11; nessun flottante; slippage da 6 fill sull'oro; nessun consiglio su taglie.
