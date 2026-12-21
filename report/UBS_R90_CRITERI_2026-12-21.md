# UBS R90 - ritardo di esecuzione su ArtuGolden, ClauOro, GinoLeoPro, GinoLeoRush: criteri e previsioni (scritti PRIMA, 21/12/2026)

Contesto: dopo la riesecuzione dei report con 3 scenari di slippage (22/12: `SLIPPAGE_RIESECUZIONE_2026-12-22_RISULTATI.md`) restano non misurati nel tester con ritardo i set oro D1 "sensibili" o "degradanti" non ancora coperti da R81 (Emily, Stefy) e R82 (YenZoe, DowCla, NasLory, ScalpTommy). R81/R82: il ritardo del tester non cambia lo slippage d'ingresso (media 0,5 USD/oz contro 2,5 reale) e sposta il PF di poco (Emily -5% a 1000 ms), tranne un caso isolato su DowCla. R90 chiude il giro sugli altri 4 set oro D1.
Non incluse: GoldenArtu e GoldenZoe H4 (EA nostri con un tester e una riga propri, da preparare a parte se vuoi), Tesla (nessun tick: il ritardo a 1 minuto non e misurabile).

## Prove (12 passate a tick reali 2025-01-01..2026-11-13, XAUUSD D1, deposito 80.000, motore UBS 9.5, `ANNO80K_WIM_TESTER_SEL_DELAY.ps1`)
Set byte-identici a quelli provati (R37: ArtuGolden_MEDIO, ClauOro_MEDIO; R38: GinoLeoPro_MEDIO, GinoLeoRush_MEDIO; override solo Risk=0 e ForceSymbol). Attenzione: GinoLeoPro/Rush MEDIO provati hanno `KillPending=false` (il repo oggi ha `true`): qui si misura il set provato, non quello nuovo. ExecutionMode: 0 (controllo), 250, 1000 ms.
Riferimenti del controllo (tick, 2025-26): ArtuGolden 73 op PF 2,18 (+19.222, DD 5,23%); ClauOro 118 op PF 1,91 (+6.500, DD 1,98%); GinoLeoPro 82 op PF 2,43 (+30.131, DD 5,50%); GinoLeoRush 103 op PF 2,12 (+21.784, DD 5,65%).

## Cancelli (scritti prima)
- C1 controllo riprodotto: operazioni +-3% (o +-2 operazioni) e PF +-0,05. Se cade, il set non e giudicabile.
- C2 "sensibile al ritardo" se a 1000 ms il PF scende oltre il 10% dal controllo; "robusto" se meno del 5%; fra i due: intermedio.
- C3 "a rischio" se a un ritardo qualsiasi il PF scende sotto 1,15.
- Misura descrittiva (non cancello): slippage d'ingresso medio in USD/oncia dei deal 'in' contro il prezzo dell'ordine stop, per ritardo; confronto col reale (media 1,95, mediana 0,90 sugli 8 fill FTMO).

## Previsioni
P1 tutti e 4 i controlli passano C1: 85%. P2 nessun set perde piu del 10% di PF a 1000 ms: 70%. P3 lo slippage d'ingresso medio del tester non cresce con il ritardo in nessun set: 65%. P4 il risultato a 250 ms e identico al controllo (PF entro 0,02) in almeno 3 set su 4: 40%. P5 nessun set cade sotto 1,15 a un ritardo: 90%. P6 il numero di operazioni cambia di oltre il 3% in almeno un set: 35%. P7 lo slippage d'ingresso misurato nel tester (qualsiasi ritardo) resta sotto meta di quello reale medio (0,98 USD/oz): 75%.

## Limiti dichiarati
Il ritardo del tester sposta l'istante dell'ordine, non riproduce spike, liquidita o spread variabile: un esito "nessun effetto" lascia non spiegato il divario col reale (R81). Un'esecuzione, finestra 23 mesi con oro in rialzo, set di terzi, pochi trade per set (73-118). Nessun set vivo viene toccato. Contatore prove +12.
