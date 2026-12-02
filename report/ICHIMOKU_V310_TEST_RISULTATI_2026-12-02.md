# Gold_Ichimoku_TK v3.10 (chiusura del venerdi) nel tester BCM: risultati (02/12/2026)
Zip `ICHIMOKUVEN_20261202_213517` (report HTML copiati in `ICHIMOKU_V310_TEST_20261202/`). Criteri e previsioni scritti prima: `ICHIMOKU_V310_TEST_CRITERI_2026-12-02.md`. Preset venerdi (chiusura 20:30 server, niente ingressi dopo le 19:30), rischio 0,5%, default per il resto. **Compilazione: 0 errori, 0 avvisi.**

| Finestra | Qualita | v3.00: op / PF | v3.10: op / PF | netto v3.00 -> v3.10 | operazioni nel weekend v3.00 -> v3.10 |
|---|---|---|---|---|---|
| TICK 10/07/2024-01/11/2026 | 100% | 197 / 1,53 | **196 / 1,41** | +37.873 -> +25.383 | 38 (19,3%) -> **0** |
| 1 minuto, stessa finestra | 99% | 197 / 1,56 | 196 / 1,42 | | 38 -> 0 |
| 1 minuto 2015-01..2024-07 (ripesato swap 5,5%) | 98% | 780 / 1,13 | 750 / 1,08 | +27.262 -> +14.606 | 131 (16,8%) -> 2 |
| 1 minuto 2004-01..2015-01 (ripesato swap 5,5%) | 97% | 854 / 1,42 | 832 / **1,46** | +87.582 -> +96.767 | 171 (20,0%) -> 26 |
- **La chiusura funziona:** nei test recenti i trade chiusi il venerdi escono alle 20:30:00 (34 su 35 al secondo preciso nel tick), nessun ingresso dopo le 19:30 (0 contro 3-33 prima), nessun trade attraversa il weekend nella finestra tick e 1 minuto.
- **Residui:** 2015-24: 2 trade (giovedi 02/07/2015 -> lunedi: il 03/07 mercato chiuso; 09/04/2020 -> Venerdi Santo, mercato chiuso: non chiudibili). 2004-14: 26, di cui 20 nel 2004-08 (storico vecchio con ticks sparsi e orari diversi) e 6 dal 2009; 6 chiusure fra 20:38 e 20:49 (ritardo di ticks sparsi). Nei dati moderni il cancello regge, nei vecchi no.
- **Costo della regola:** tick -33% di netto (2025: +37.143 -> +22.843; il 2026 migliora da -672 a +805), DD chiuso 13.798 -> 8.946; 2015-24 netto -46%; 2004-14 invece meglio (+10%, anni positivi 82% -> 91%). PF tick 1,41 (>= 1,15), rapporto tick/1 minuto 0,99.
- **Cancelli:** n >= 90% della v3.00 (99,5% / 96% / 97%) passato; PF tick e rapporto passati; PF ripesato 2004-14 >= 1,10 passato (1,46); "0 operazioni oltre il venerdi 20:35 e <= 1% nel weekend" passato nelle finestre moderne (tick 0, 2015-24 0,3%), **non nel 2004-14 (3,1% e 6 chiusure oltre 20:35, quasi tutte 2004-08)**.
**Previsioni:** P1 giusta; **P2 meta sbagliata** (weekend 0-1%: tick 0%, 2015-24 0,3%, 2004-14 3,1%); P3 giusta (PF tick 1,41); P4 giusta (196 contro 192 attesi); P5 giusta (ripesato 2015-24 1,08 < 1,13); P6 giusta (0,99). 5,5/6. La replica Python dava tick 1,36: in linea.
**Lettura:** v3.10 implementa la regola come progettato e rende Ichimoku compatibile con il funded Standard nei dati moderni, al prezzo di circa un terzo del guadagno (nel 2025 i weekend in trend erano il grosso del profitto). Resta candidato B (non adottato nulla, nessuna soglia modificata). Ichimoku e oro come Zoe e Artu: vantaggio di tempo, non diversificazione. Nessun consiglio su taglie.
