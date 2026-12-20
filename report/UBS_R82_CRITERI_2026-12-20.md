# UBS R82 - ritardo di esecuzione del tester su YenZoe, DowCla, NasLory, ScalpTommy: criteri e previsioni (scritti PRIMA, 20/12/2026)

Contesto: R81 (19/12) ha dato su Emily e Stefy (oro, stop su H1) un effetto minimo del ritardo (PF 2,65 -> 2,52 a 1000 ms; lo slippage d'ingresso del tester non cambia). R82 estende la stessa misura alle 4 gambe non oro (stop su indici e USDJPY), dove lo slippage reale misurato e di 1-3 punti-indice (ingresso 1,3 / uscita 1,2 in media).

## Prove (16 passate a tick reali 2025-01..2026-11-13, deposito 80.000, motore UBS 9.5, `ANNO80K_WIM_TESTER_SEL_DELAY.ps1`)
Set cosi come provati (byte identici agli zip R27/R29/R33/R63; override solo Risk=0 e ForceSymbol): YenZoe `HangsanJPY_MEDIO_F` (USDJPY D1; commento ancora 'HangsanJPY', e solo etichetta), DowCla `DowNostro_MEDIO_F60` (U30USD_T M15), NasLory `NasLory_MEDIO` (NASUSD_T H1), ScalpTommy `ScalpTommy_MEDIO_F` v2 (U30USD_T H1). ExecutionMode: 0 (controllo), 250, 1000 ms, -1 (casuale).
Riferimenti del controllo: YenZoe 35 op PF 2,14; DowCla 103 op PF 2,00 (DD 4,35%); NasLory 158 op PF 1,25; ScalpTommy 273 op PF 1,47.

## Cancelli (scritti prima)
- C1 controllo riprodotto: operazioni +-3% e PF +-0,05 (YenZoe PF +-0,15: solo 35 operazioni). Se un controllo cade, quel set non e giudicabile.
- C2 set "sensibile al ritardo" se a 1000 ms o col ritardo casuale il PF scende oltre il 10% dal controllo; "robusto" se meno del 5%. Fra i due: intermedio.
- C3 set "a rischio" se a un ritardo qualsiasi il PF scende sotto 1,15 (soglia dei nostri cancelli a tick).
- Misura descrittiva (non cancello): slippage d'ingresso medio in punti dei deal 'in' contro il prezzo dell'ordine stop, per ritardo; confronto col reale (ingresso 1,3 punti sugli indici).

## Previsioni
P1 tutti e 4 i controlli passano C1: 80%. P2 nessun set perde piu del 10% di PF a 1000 ms (come Emily/Stefy): 65%. P3 lo slippage d'ingresso medio non cresce con il ritardo in nessun set: 65%. P4 YenZoe (D1) e il meno sensibile: 55%. P5 il ritardo casuale cade fra i risultati di 250 e 1000 ms in almeno 3 set su 4: 50%. P6 DowCla a 1000 ms resta >= 1,80: 70%. P7 NasLory a 1000 ms resta >= 1,15: 65%. P8 almeno un set cade sotto 1,15 a un ritardo: 20%. P9 lo slippage d'ingresso misurato nel tester (qualsiasi ritardo) resta sotto meta di quello reale (0,65 punti sugli indici): 60%.

## Limiti dichiarati
Il ritardo del tester sposta l'istante dell'ordine, non riproduce spike, liquidita o spread variabile: se il risultato e ancora 'nessun effetto', il divario col reale (R81) resta non spiegato dal tester. Un'esecuzione. Set di terzi. Nessun set vivo viene toccato. Contatore prove +16.
