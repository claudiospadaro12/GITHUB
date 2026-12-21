# Giorno peggiore della flotta con il FLOTTANTE: criteri e previsioni (scritti PRIMA, 21/12/2026)

**Cosa si misura:** equity al minuto (profitti chiusi + flottante delle posizioni aperte) della flotta riga 4 (+ JackTsla e ArtuTsla), peggior giorno e DD su 80.000, 2021-01..2026-11.
**Dati:** barre M1 BCM di USDJPY, US30F_T e TSLAD_T (gli stessi simboli usati dal tester nei test R27, R29/R63, R68), ora server BCM; oro dai M1 FTMO gia in mano (Emily, Zoe, Artu, Goldichi); ClauBigben (GBPUSD) resta al tetto per costruzione (non esportato).
**Operazioni:** quelle vere dei report del tester (R25 Emily, R27 YenZoe, R29 DowCla, R63 ScalpTommy, R68 Kira/Artu/Jack) e i simulatori Python per Zoe/Artu/Goldichi; flottante per operazione = (prezzo M1 - ingresso) x lato x volume x valore per punto.

## Cancelli (invariati)
- G1 peggior giorno con flottante <= 3,5% di 80.000 (limite di lavoro) e G2 <= 4,7% (Guardian).
- G3 DD massimo dal picco <= 10%.
- Validita dei dati: le prime e ultime date di ogni CSV coprono 2021-01..2026-11; il prezzo di ingresso delle operazioni cade nella barra M1 (entro 0,5% per Dow e Tesla, 0,05 JPY per USDJPY) in >= 95% dei casi, altrimenti la misura non e giudicabile.

## Previsioni
- P1 il peggior giorno con flottante della riga 4 + Jack + Artu e SOTTO 4,7%: 55%.
- P2 e sopra 3,5%: 60%.
- P3 il giorno peggiore coincide con quello chiuso (02/12/2021): 35%.
- P4 il flottante peggiora il giorno peggiore di almeno 0,5 punti rispetto al chiuso (-3,54%): 70%.
- P5 senza Jack e Artu il peggior giorno con flottante resta sotto 3,5%: 40%.
- P6 la validita dei dati (>= 95% degli ingressi nella barra) passa per tutti e tre i simboli: 75%.

Limiti dichiarati: stesso feed dei test ma non il feed FTMO (Dow importato, Tesla Dukascopy: i giorni anomali di un feed possono mancare nell'altro); slippage e gap fuori sessione non simulati; una sola storia.
