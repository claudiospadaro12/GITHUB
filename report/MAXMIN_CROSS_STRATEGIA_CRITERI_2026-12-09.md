# Incrocio EMA 9/21 dentro il box notturno COME STRATEGIA (ingresso, stop, target, costi): criteri e previsioni scritti PRIMA, 09/12/2026

**Perche:** la misura del 09/12 (`MAXMIN_CROSS_EMA921_RISULTATI`) ha mostrato che dopo l'incrocio il prezzo tende a continuare (oro +0,35 ATR a 60 minuti, EURUSD +0,40), ma quasi tutto lo stesso vale per lo stato 'EMA9 sopra/sotto EMA21'. Claudio (scelta B): provarlo come regola vera, con stop, target e costi, su oro ed EURUSD.

## Regola (una sola, nessun ritocco dopo i numeri)
- Box notturno = max/min 00:00-05:59 CET. Barre M5 (e M15 come seconda cella), EMA 9 e 21 sulle chiusure, riavviate ogni giorno da 00:00.
- **Segnale:** a chiusura di barra EMA9 incrocia EMA21 con la chiusura DENTRO il box, nella finestra 08:00-12:00 CET (ingresso entro le 12:00). **Un solo trade al giorno: il primo segnale.**
- **Ingresso:** apertura del minuto successivo alla barra del segnale, nella direzione dell'incrocio (EMA9 sopra = buy).
- **Stop:** k x ATR(14) della barra del segnale (k = 1 o 2). **Target:** m x rischio (m = 1 o 2). **Uscita a tempo:** chiusura del minuto 18:00 CET (tutto intraday, nessun weekend). Se stop e target sono toccati nello stesso minuto vale lo stop.
- **Griglia (dichiarata, 8 celle per mercato):** timeframe {M5, M15} x k {1, 2} x m {1, 2}. Contatore prove = 16 (oro + EURUSD) + i 10 look della misura precedente.
- **Costi (per trade, in prezzo):** oro 0,50 USD, EURUSD 1,2 pip (0,00012). Prova a costi doppi.
- Dati: oro FTMO M1 2004-26 (riga 00:00 con tickvol > 2000 scartata), EURUSD FTMO M1 2014-2020 (non c'e' di piu sul server). Periodi: oro IS 2004-14, OOS 2015-22, hold-out 2023-26 (solo riportato); EURUSD IS 2014-16, OOS 2017-18, hold-out 2019-20 (solo riportato, 3 periodi corti: lo dichiaro).

## Controllo ingressi casuali (cancello DURO: e' un sistema a pattern)
Stessa uscita (stesso k, m, tempo), ma l'ingresso e' una barra a caso dentro il box e dentro la finestra, con la direzione = segno di EMA9-EMA21 in quel momento (cioe' lo stato, non l'incrocio), uno al giorno, 300 estrazioni. Si confronta il PF reale con la distribuzione: **rango >= 95** su IS e OOS.

## Cancelli (soglie del tribunale della Factory, non modificate)
Una cella e' CANDIDATA solo se: PF netto IS >= 1,25 e OOS >= 1,15; almeno 200 trade totali (IS+OOS); anni positivi >= 60%; PF a costi doppi >= 1,10; rango casuale >= 95 su IS e OOS; stessa cella con segno coerente (PF > 1) anche nell'hold-out (solo informativo, non decide). Plateau: la cella vale solo se almeno 3 delle 4 celle vicine (stesso timeframe, k e m adiacenti) hanno PF IS >= 1,10.

## Previsioni (prima dei numeri)
P1 nessuna delle 16 celle passa tutti i cancelli: 85%. P2 PF lordo (a costo zero) fra 0,95 e 1,15 in tutte le celle: 70%. P3 almeno una cella EURUSD ha PF IS >= 1,15 ma OOS < 1,10: 40%. P4 l'oro ha PF netto OOS < 1,0 in almeno 6 celle su 8: 65%. P5 il rango casuale mediano delle celle e' sotto 90: 70%. P6 i costi doppi portano sotto 1,0 almeno meta' delle celle: 70%.

## Dopo i risultati
Regola fissa del 01/12: se una cella ha abbastanza operazioni e non passa, la `ea_triage_routine` (leve una alla volta) puo essere chiesta, ma solo se Claudio la vuole (qui il lordo e' gia vicino a 1: probabile scarto). Nessun consiglio su taglie.

## Nota di attuazione (scritta prima della corsa, nel codice)
Griglia 2x2 per timeframe: il plateau '3 vicine su 4' non esiste; applicato come **almeno 2 delle altre 3 celle dello stesso timeframe con PF IS >= 1,10**. Controllo casuale sugli STESSI giorni dei segnali reali (una barra eleggibile a caso per giorno, direzione = stato EMA9-EMA21, stessa uscita e stessi costi), 300 estrazioni, seme 20261209. Anni positivi: solo anni con almeno 5 trade. Entrata = apertura del primo minuto valido entro 3 minuti dal segnale.
