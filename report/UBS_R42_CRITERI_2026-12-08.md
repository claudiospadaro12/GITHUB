# UBS R42 - compatibilita del motore UBS 9.99 con i nostri set (08/12/2026)

**Perche:** sul terminale FTMO 510359516 Claudio ha messo `Ultimate_Breakout_EA_FES_V9.99.ex5` (misura del 08/12). Nei test abbiamo usato solo la 9.5 (WSC) e la 9.93 (FES): su GoldJack erano identiche al centesimo (R8). La 9.99 e uscita il 06/12; dopo la 9.93 Wim ha cambiato le funzioni prop (9.95 Max Daily DD, 9.98 chiusura di gruppo) e i nostri set sono formato V9.0 senza i parametri nuovi (prendono il predefinito). Nessuna misura sulla 9.99: questo e il test.

## Prova (4 passate a 1 minuto, 2020-01..2026-11, deposito 80000, Modello 1)
| job | EA | set (stessi byte gia misurati) | simbolo/TF | riferimento sulla 9.5 |
|---|---|---|---|---|
| R42YC | WSC 9.5 (CONTROLLO) | HangsanJPY_MEDIO_F (= YenZoe MEDIO con venerdi 20:30) | USDJPY D1 | R27 W2: PF 2,10 / 131 op / +23.410 |
| R42Y | FES 9.99 | HangsanJPY_MEDIO_F | USDJPY D1 | idem |
| R42E | FES 9.99 | GoldenEmily_MEDIO_F | XAUUSD H1 | R25 T12B: PF 2,00 / 704 op / +49.396 / DD 4,77% |
| R42D | FES 9.99 | DowNostro_MEDIO_F60 (= DowCla MEDIO) | US30F_T M15 | R29: PF 2,76 / 295 op / +26.510 |

## Cancelli (scritti prima, soglie non toccate)
0. **Ambiente:** il controllo R42YC deve riprodurre 131 op (+-3%) e PF 2,10 (+-0,03). Se no, i confronti con la 9.99 NON valgono (qualcosa e cambiato nel PC o nei dati) e si rifa.
1. **Parita per gamba:** operazioni entro +-3% del riferimento, PF entro +-0,05 (Dow +-0,10), netto entro +-5%. Una gamba che non passa NON si carica su FTMO finche non si capisce la differenza.
2. **Esito di famiglia:** 9.99 compatibile solo se le 3 gambe passano. Altrimenti: tornare alla 9.93 (se scaricabile) o chiedere a Wim.
Limiti: 1 minuto (non tick), Emily e Dow su una sola finestra, non prova niente su licenza, prop settings nuove o comportamento dal vivo.

## Previsioni (scritte prima)
P1 controllo riproduce R27: 90%. P2 YenZoe 9.99 identico alla 9.5 (stesse operazioni e PF): 70%. P3 Emily entra in parita: 60%. P4 Dow entra in parita: 55%. P5 le tre gambe passano tutte: 40%. P6 almeno una gamba ha PIU operazioni sulla 9.99: 25%.
