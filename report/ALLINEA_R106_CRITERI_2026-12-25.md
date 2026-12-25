# R106: allineamento per regime, i buchi veri rimasti (25/12/2026)

Scritto PRIMA di lanciare. Domanda di Claudio (25/12): "se qualche EA non ha lo stesso periodo di backtest che abbiamo stabilito, farlo per allinearli con tutti". Standard stabilito (`ALLINEA_TEST_CRITERI_2026-12-21.md`): PF per regime (rialzo / ribasso / laterale) con le finestre di ogni mercato, 1 minuto, set MEDIO con venerdi, + tick 2025-26. Cancelli **non cambiati**; nessuna promozione.

## Controllo dei buchi (tabella unica del 21/12 + EA nati dopo)
- **LoryDaq (Nasdaq H1, R103): manca ogni regime** (ha solo 2024-26 e 2020-23 aggregato). NasLory, che e lo stesso mercato, ha gia 2013-15, 2016, 2018, 2020-21, 2022. -> R106.
- DowCla, ScalpTommy, **DowMax**: ribasso non coperto (nessuno storico Dow ribassista: US30F_T parte dal 2020). Non si puo colmare con un test: resta "n/g" dichiarato.
- ZoeNikkey: storico EXT con qualita 3% e spread 0, solo relativo (gia dichiarato).
- **AAPP07 (Apple)**: i regimi si leggono per anno dai report gia fatti (R105, 2017-26): niente nuova passata, serve solo lo zip R105 sul container per il parser per anno.
- Zoe, Artu, Goldichi, ClauBigben, Jack/Artu/Kira Tsla, YenZoe, Golden*, set oro UBS: coperti (tabella unica).
- R43 (4 EA nostri sulle stesse finestre): resta bloccata dalle sessioni di Natale di BCM (venerdi chiuso su oro e GBPUSD): da rifare quando le Specifiche mostrano il venerdi normale.

## Passate (5, 1 minuto, deposito 80.000)
`LoryDaq_MEDIO_F.set` (R103, venerdi 20:30 + hard SL, byte identico) su `NASUSD_F_T` (storico NY importato, spread fisso 1,80), override solo `Risk=0` e `ForceSymbol`: 2013-15 (rialzo), 2016 (laterale +5,8%), 2018 (laterale), 2020-21 (rialzo), 2022 (ribasso).

## Cancelli (per cella)
- Coperta: >= 1 anno completo e >= 30 operazioni nel regime.
- Regge i regimi ostili: PF aggregato ribasso+laterale >= 1,10 con >= 30 operazioni.
- Il lotto reale scala col prezzo (Nasdaq 2013-15 ~2.800-4.700 contro 12-26k): il DD non e confrontabile, si giudica solo il PF.

## Previsioni (probabilita che l'evento avvenga)
- P1: tutte le 5 passate valide: 85%.
- P2: ribasso 2022 con >= 30 operazioni: 75%.
- P3: ribasso 2022 PF >= 1,10: 55%.
- P4: laterale (2016+2018) PF >= 1,10: 45%.
- P5: LoryDaq regge i regimi ostili (P3 e P4 insieme): 30%.
- P6: 2013-15 PF < 1,00 come NasLory (0,78): 55%.
- P7: PF 2020-21 >= 1,40: 60%.

## Limiti
1 minuto non tick; storico importato (spread fisso, qualita 0%); un'unica passata per cella; set di terzi in campione (IS di Wim 2020-23: 2020-21 e 2022 sono dentro l'IS, solo 2013-19 sono fuori).
