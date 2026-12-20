# UBS R82 - ritardo di esecuzione del tester su YenZoe, DowCla, NasLory, ScalpTommy: risultati (20/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR82_20261220_1134`, 16/16 passate valide (tick reali 2025-01..2026-11-13, deposito 80.000, motore UBS 9.5, ExecutionMode 0 / 250 / 1000 ms / casuale). Parser `backtest_pipeline/ubs_r82_parse.py`, tabella completa in `report/UBS_NOTTE/RISULTATI_R82_2026-12-20.txt`.

## Risultati (PF / operazioni / netto / DD equity)
| Set | 0 ms | 250 ms | 1000 ms | casuale |
|---|---|---|---|---|
| YenZoe (USDJPY D1) | 2,14 / 35 / +6.150 / 2,81% | 2,14 / 35 / +6.150 | 2,13 / 35 / +6.117 | 2,14 / 35 / +6.140 |
| DowCla (U30USD_T M15) | 2,00 / 103 / +6.524 / 4,07% | **1,46** / 103 / +4.020 / 4,21% | **1,39** / 103 / +3.453 / 4,74% | **1,44** / 103 / +3.929 / 5,33% |
| NasLory (NASUSD_T H1) | 1,25 / 158 / +5.729 / 5,35% | 1,25 / 158 / +5.684 | 1,24 / 158 / +5.647 | 1,24 / 158 / +5.528 |
| ScalpTommy (U30USD_T H1) | 1,48 / 273 / +16.491 / 3,94% | 1,47 / 273 / +16.391 | 1,49 / 277 / +17.169 | 1,54 / 277 / +18.862 |

Controlli C1 (ritardo 0 = riferimenti R27/R29/R33/R63): 4/4 riprodotti (35 op 2,14; 103 op 2,00; 158 op 1,25; 273 op 1,48 contro 1,47).

## Lettura
- **Tre set su quattro non sentono il ritardo** (YenZoe, NasLory, ScalpTommy: PF entro +-1%, ScalpTommy +1/+4% per 4 operazioni in piu, rumore). Come Emily e Stefy in R81.
- **DowCla sembra l'unico sensibile (ma vedi la CORREZIONE in fondo: e un solo trade): PF 2,00 -> 1,46 gia a 250 ms (-27%), 1,39 a 1000 ms (-30%), 1,44 casuale (-28%); netto -38/-47%, DD 4,07% -> 4,2-5,3%.** Non e graduale: il salto c'e gia a 250 ms. Dalle operazioni (chiusure dei report): vincenti 73 su 103 e media circa +180 invariate; **perdita media -197 -> -273/-280 (+40%)**: sono le uscite in perdita a peggiorare, non gli ingressi. Causa NON verificata (ipotesi: con ritardo lo stop/trailing viene eseguito o spostato in ritardo); non indagata.
- Nessuna passata sotto 1,15 (minimo DowCla 1,39): C3 non scatta.
- Slippage d'ingresso del tester sugli stop identico a tutti i ritardi (NasLory e ScalpTommy). Media 5,7 / 4,6 punti, trascinata da pochi valori fino a 235-369 punti (probabili ordini riempiti dopo gap); mediana 0,33 / 0,82 punti contro 1,3 reale. YenZoe 0,003 (in prezzo JPY). DowCla: non misurabile con il parser (nessun ordine stop abbinato).

## Previsioni (scritte prima): 6/9
P1 giusta (80%: 4/4 controlli). P2 SBAGLIATA (65%: DowCla -30% a 1000 ms). P3 giusta (65%: slippage uguale a tutti i ritardi). P4 giusta (55%: YenZoe -0,5%, NasLory -0,8%, entrambi nulli). P5 giusta (50%: casuale fra 250 e 1000 in 3 set su 4; ScalpTommy no). P6 SBAGLIATA (70%: DowCla 1,39 < 1,80). P7 giusta (65%: NasLory 1,24). P8 giusta (20%: nessuno sotto 1,15). P9 SBAGLIATA (60%: slippage medio 4,6-5,7 punti, ma dominato da outlier; le mediane sono 0,33 e 0,82).

## Limiti e uso
Una sola esecuzione per set, 23 mesi, set di terzi. Il ritardo del tester sposta l'istante dell'ordine, non riproduce spike o spread variabile; il ritardo reale del VPS non e misurato. Nessun set vivo e stato toccato (DowCla 984012 invariato). Se Claudio vuole capire il -40% di perdita media del DowCla: confrontare le uscite per operazione a 0 e 250 ms (prossimo passo possibile, nessuna riga lanciata). Contatore prove +16.

## CORREZIONE (20/12, confronto operazione per operazione D0/D250/D1000/casuale)
**La sensibilita di DowCla viene da UN SOLO trade: il sell del 21/01/2025 alle 02:00 server (notte, mercato sottile).** Con ritardo 0 ms il trade e chiuso alle 02:02:27 da uno stop stretto (`sl 43403.98`, 20 punti sopra l'ingresso) per -53,65. Con 250 ms, 1000 ms e ritardo casuale quello stop non scatta e la posizione resta aperta fino al 23/01 alle 15:37-15:41, quando prende lo stop iniziale del set (`sl 44253` circa, 870 punti dall'ingresso): -2.262 (-2,8% di 80.000). Il resto: stessi ingressi (103 su 103), 101 uscite `sl` su 101 con lo stesso orario nelle varianti; differenze di pochi euro per trade (ingresso scivolato di 1-2 punti: solo 31 su 103 con prezzo d'ingresso identico), somma -158 circa a 250 ms (vincenti 73 invariate, media +180).
Senza quel trade il PF e 2,26 (0 ms), 2,24 (250), 2,12 (1000), 2,19 (casuale) = **-1/-6%, nei limiti del rumore (dal ricalcolo sulle operazioni, senza costi: i PF assoluti del report sono 2,00/1,46/1,39/1,44)**. L'affermazione "la perdita media peggiora del 40%" del paragrafo precedente era un effetto di quel solo trade (-54 sostituito da -2.262), non un peggioramento diffuso delle uscite.
- Lo stop iniziale del set (circa 870 punti) e il limite di perdita del set: le perdite piu grandi dei controlli (-2.198, -2.044) sono dello stesso ordine anche a 0 ms. Quindi il caso non e un rischio nuovo oltre il progetto del set, ma lo stop stretto che nel tester ideale chiude in 2 minuti puo non scattare se arriva in ritardo.
- Causa NON verificata: probabilmente la modifica dello stop a 20 punti dopo l'apertura viene applicata troppo tardi o il prezzo non lo ritocca piu; da guardare solo se serve (richiede il log del tester o una passata con il solo giorno 21/01/2025).
- Verdetto aggiornato: DowCla NON e "sensibile al ritardo" in modo diffuso; e esposto a un caso singolo notturno. Previsioni P2 e P6 restano sbagliate alla lettera (le prove scritte guardavano il PF totale), ma la lettura corretta e che il PF totale a 23 mesi e dominato da un episodio.
