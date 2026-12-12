# R54: conferma storica della leva HL_strength_R su US100_4, criteri e previsioni scritti PRIMA (12/12/2026)

Richiesta di Claudio (12/12): 'prepara R54 e metti in coda' mentre R53 (plateau 17-25) gira. Contenuto scelto da me (non specificato da lui): la leva `ST1_HL_strength_R` 26 -> 21 di R50 e stata trovata solo sul 2024-26 (Nasdaq in rialzo, 26 mesi); R54 la guarda su 2013-2022 sullo storico importato `NASUSD_F_T`, valori FISSATI ORA e indipendenti dal risultato di R53: 26 (controllo), 21 (leva), 23 (punto di mezzo).

**Disegno:** set `NAS100_US100_4.set` (`UBS_R34_SET.zip`, gia sul Desktop), H1, 1 minuto, lotto 0,1, deposito 100.000. 3 valori x 4 finestre (2013-15, 2018, 2020-21, 2022) su `NASUSD_F_T` = 12 passate; validita dello storico: 26 e 21 su `NASUSD_T` e su `NASUSD_F_T` 2024.01-2026.08 = 4 passate. **16 passate** (`UBS_NOTTE/JOBS_R54.csv`), stima 2-4 ore. Contatore prove famiglia US100_4: 46 + 18 (R53) + 16 = 80.

**Cancelli (scritti prima):**
0. Validita dello storico (come R44): per 26 e per 21 sulla sovrapposizione, operazioni `F_T` entro +-15% di `T`, PF entro +-0,25, ingressi in comune (stessa direzione, entro 5 minuti) >= 70%. Se fallisce per uno dei due valori: nulla di storico si giudica.
1. Il 21 e MIGLIORATIVO in una finestra se PF(21) >= PF(26) + 0,10 con >= 30 operazioni per entrambi. Conferma storica se migliorativo in >= 3 finestre su 4 E nel PF aggregato (somma profitti lordi / somma perdite lorde sulle 4 finestre) PF(21) >= PF(26) + 0,10.
2. Nessuna finestra con PF(21) < PF(26) - 0,15 (un tracollo localizzato annulla la conferma anche se il resto passa).
3. Il 23 e coerente se il PF aggregato sta fra quello del 26 e quello del 21 (estremi inclusi, tolleranza 0,05).
4. Il risultato NON modifica i cancelli di R53; se R53 fallisce l altopiano e R54 passa, il 21 e un picco isolato che regge nel passato (da segnalare, non da usare).

**Previsioni:** P1 cancello 0 passa per entrambi 65%; P2 conferma storica (cancello 1) 35%; P3 PF aggregato (21) > PF aggregato (26) 55%; P4 almeno una finestra con PF(26) >= 1,20 50%; P5 il 23 coerente (cancello 3) 45%; P6 almeno una finestra con < 30 operazioni per il 26 o il 21 25%; P7 nel 2013-15 PF(21) < 1,00 40%.

**Limiti dichiarati prima:** set in PUNTI non scalato al prezzo (Nasdaq 2.800-4.700 nel 2013-15 contro 17-28k oggi: stop e distanze pesano molto di piu in % a prezzi bassi, quindi il 2013-15 non e un test pulito del segnale); spread fisso 1,80 sullo storico importato (qualita non da tick); 2020-22 probabilmente dentro l IS di chi ha ottimizzato il set (non noto); set di terzi; finestre sovrapposte a NasLory (stesso motore e mercato); 1 minuto gonfia i set veloci rispetto al tick (fattore non misurato su questo set); nessuna misura di unicita dei trade ne di venerdi/hard SL. Nessun consiglio su taglie.
