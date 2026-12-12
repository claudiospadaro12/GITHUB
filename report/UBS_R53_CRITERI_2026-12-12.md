# R53: plateau di ST1_HL_strength_R su US100_4, criteri e previsioni scritti PRIMA (12/12/2026)

Richiesta di Claudio (12/12): 'prepara la riga per il plateau di HL_strength_R'. Punto di partenza R50 (set NAS100_US100_4 di malek/Wim, USTEC H1, NASUSD_T, lotto 0,1, deposito 100.000): R = 26 (controllo) W 157 op PF 1,43 / T 136 op PF 1,13; R = 21 W 198 op PF 1,87 / T 175 op PF 1,53; R = 31 peggiore (W 1,17 / T 0,94). Una sola leva su 22 era migliorativa: serve sapere se 21 e un picco isolato (rumore) o un altopiano.

**Disegno:** `ST1_HL_strength_R` = 17, 18, 19, 20, 21 (ripetizione di verifica), 22, 23, 24, 25; tutti gli altri parametri come il controllo; finestre W 1 minuto 2024.01-2026.11.13 e T tick reali 2025.01-2026.11.13 su `NASUSD_T`: 9 x 2 = **18 passate** (`UBS_NOTTE/JOBS_R53.csv`), stima 3-5 ore. Controlli 26 non rifatti (valori R50). Contatore prove della famiglia US100_4: 46 (R50) + 18 = 64.

**Cancelli (scritti prima):**
1. Riproduzione: la ripetizione R = 21 deve dare W entro +-3% operazioni e +-0,03 PF da 198 / 1,87 e T da 175 / 1,53. Se no, nulla si giudica (terminale aggiornato o altro).
2. Un valore e MIGLIORATIVO se: T PF >= 1,23 (controllo 1,13 + 0,10) con >= 70% delle operazioni del controllo T (>= 96) e >= 50 operazioni; W PF >= 1,33 (controllo 1,43 - 0,10) con >= 70% delle operazioni del controllo W (>= 110).
3. ALTOPIANO se: almeno 6 degli 8 valori nuovi (17-20, 22-25) sono migliorativi E i due vicini diretti (20 e 22) lo sono entrambi. Altrimenti il 21 e un picco isolato e la leva NON e confermata.
4. Se c'e l'altopiano, il valore da usare NON si sceglie sul PF massimo: e la mediana dell'intervallo contiguo di valori migliorativi (a pari, il piu vicino a 26 per prudenza). Nessuna scelta sull'hold-out.
5. Il tick resta il giudice; T e W si sovrappongono (stessi 26 mesi) e il set e di terzi con IS non noto: un altopiano NON e una conferma indipendente. Passo successivo se passa: storico `NASUSD_F_T` (2013-2022, spread fisso 1,80: solo confronto relativo), correlazione con NasLory, set PROP/MEDIO/ALTO con venerdi (nome di Claudio PRIMA dell'uso).

**Previsioni:** P1 la ripetizione 21 riproduce R50 90%; P2 altopiano (cancello 3) 40%; P3 sia 20 sia 22 migliorativi 55%; P4 il 21 ha il PF T piu alto dei 9 valori 35%; P5 almeno un valore fra 17-19 con T < 1,13 (peggiora il controllo) 30%; P6 almeno due valori fra 23-25 con T < 1,23 (tornano al comportamento del controllo) 50%; P7 almeno un valore con T > 1,53 (meglio del 21) 35%.

**Cosa NON misura:** unicita dei trade (le varianti hanno 68-99% di ingressi in comune), venerdi/hard SL/festivi, `US100.cash` FTMO, correlazione con NasLory (stesso motore e mercato: attesa alta), vero fuori campione. Nessun consiglio su taglie.
