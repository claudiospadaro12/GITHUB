# DAX ORB: perche' il loro PF 1,7-2,6 e il nostro R30 1,07 (17/12/2026)

Fonti: report di terzi nell'archivio Telegram (`DAX.zip`: DAX_M15 a/c/f su ICMarketsSC-MT5-2, 2018-01..2025-09, tick 2025, deposito 100.000, 2,3 lotti, qualita 98%) e `UBS_NOTTE/TRADES_R30_2026-12-06.csv` (nostro, BCM `D30EUR_T`, tick 2025-01..2026-11). Nessun test nuovo: solo confronto dei trade.

## Fatti misurati
1. **Stesso set**: Exit_stop 25000 / Exit_limit 20000, finestra 09:00-10:30 (Time_Source=2, ora del broker), `Broker_GMT_OFFSET` 2/3, AutoGMT.
2. **Orario d'ingresso in ora CET** (gen-set 2025, a tick): loro 08:00-09:29 CET = 73 ingressi (9 + 15 + 49), **0 dopo le 09:30**; nostri 89 ingressi, **0 prima delle 09:00**, 44 fra 09:00-09:29, 21 fra 09:30-09:59, 24 fra 10:00-10:29. Le due distribuzioni sono sfasate di circa 1 ora.
3. **Causa**: IC ha il server a GMT+2 d'inverno / GMT+3 d'estate (= CET+1, = New York +7). Il BCM e GMT+1 fisso (CET d'inverno, CET-1 d'estate). La finestra 09:00-10:30 del set e in ora SERVER di un broker 'tipo IC': vale 08:00-09:30 CET, non l'apertura 09:00-10:30 CET. Conferma sul US500 M15 di IC: ingressi a 16:30-16:35 e 15:30 SERVER = 09:30 e 08:30 New York (apertura cash e dati macro): la finestra USA 15:30-17:00 e' 08:30-10:00 NY.
4. In R30 avevo tradotto la finestra come 'apertura CET' (DAX 09:00-10:30 CET, USA 15:30-17:00 CET = 09:30-11:00 NY in inverno) e provato solo due versioni: W (orari originali) e S (-1 h). Per replicare IC su BCM serve **-1 h con ora solare USA e -2 h con ora legale USA** (IC cambia server con l'ora USA). Entrambe le mie versioni erano in ritardo di 1 ora o piu.
5. **Anche il periodo pesa**: nostro DAX_a a tick 2025-01..09 PF 1,62 (89 op) contro loro 2,59 (73 op); nostro 2025-10..2026-11 PF 0,81 (120 op); per anno loro 2018-2025 PF 1,55-2,10 ogni anno. Con i nostri orari sbagliati non possiamo distinguere 'edge perso nel 2026' da 'orario sbagliato'.

## Conclusione
La chiusura di R30 sulle famiglie ORB Master (DAX_M15_a/c, US500_M15_c, USTEC_M15_a) **non e valida**: sono state testate a un'ora diversa da quella per cui sono state costruite. Il PF 1,07 / 0,98 non dice niente sull'edge del set. Non e invece toccato nessun EA della flotta: DowCla, YenZoe, NasLory, Golden e simili hanno finestre 00:00-23:59 (solo FridayEnd), nessun problema di orologio.

## Test da fare (non lanciato, decide Claudio)
R75: DAX_M15_a/c, US500_M15_c, USTEC_M15_a con orari -1 h (versione A) e -2 h (versione B) su `D30EUR_T`/`SPXUSD_T`/`NASUSD_T`, 1 minuto 2024-09..2026-11 e tick 2025-01..2026-11; analisi per stagione USA (-1 h con ora solare USA, -2 h con ora legale USA). Criteri e previsioni da scrivere prima, cancelli di R30 invariati (tick >= 1,15 con >= 50 op, rapporto >= 0,75, PF 1 minuto >= 1,20). Storico lungo DAX (2018-2025): solo FTMO `GER40.cash` (stesso orologio NY+7, nessuna conversione) se si esporta; il feed FTMO nel tester non va.
