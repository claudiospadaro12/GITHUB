# R53: plateau di ST1_HL_strength_R su US100_4, risultato (12/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR53_20261212_1241`, parser `backtest_pipeline/ubs_r53_parse.py`, dati `UBS_NOTTE/RISULTATI_R53_2026-12-12.csv`. 18/18 passate valide (W 1 minuto qualita 100%, T tick reali 99%). Criteri e previsioni: `UBS_R53_CRITERI_2026-12-12.md` (scritti prima). Controllo R=26 da R50: W 157 op PF 1,43 / T 136 op PF 1,13.

| R | W op | W PF | T op | T PF | T / W | migliorativo |
|---|---|---|---|---|---|---|
| 17 | 245 | 1,53 | 216 | 1,30 | 0,85 | si |
| 18 | 227 | 1,67 | 199 | 1,39 | 0,83 | si |
| 19 | 221 | 1,70 | 195 | 1,40 | 0,82 | si |
| 20 | 211 | 1,96 | 186 | **1,65** | 0,84 | si |
| 21 (verifica) | 198 | 1,87 | 175 | 1,53 | 0,82 | si |
| 22 | 184 | 1,72 | 161 | 1,38 | 0,80 | si |
| 23 | 176 | 1,66 | 154 | 1,33 | 0,80 | si |
| 24 | 165 | 1,63 | 144 | 1,27 | 0,78 | si |
| 25 | 161 | 1,54 | 140 | 1,21 | 0,79 | NO (T < 1,23) |
| 26 (R50) | 157 | 1,43 | 136 | 1,13 | 0,79 | controllo |

## Cancelli
1. **Riproduzione PASSA:** la ripetizione di 21 da' W 198 op PF 1,87 e T 175 op PF 1,53 = R50 al centesimo.
2. **Valori migliorativi:** 7 degli 8 nuovi (17-20, 22-24); il 25 manca per 0,02 sul tick (1,21 contro 1,23), pur restando sopra il controllo (1,13).
3. **ALTOPIANO: PASSA** (>= 6/8 e sia 20 sia 22 migliorativi). Il PF sale in modo regolare dal 26 verso il 20 e scende dopo: una collina, non un picco isolato sul 21.
4. **Valore da usare secondo la regola scritta:** intervallo contiguo 17-24 (8 valori), mediana fra 20 e 21, a pari il piu vicino a 26 = **21**. Il PF massimo e a 20 (T 1,65, W 1,96): non si sceglie per questo.

## Previsioni: 4 su 7 giuste
P1 (ripetizione riproduce, 90%) giusta; P2 (altopiano, 40%) SBAGLIATA: e' avvenuto; P3 (20 e 22 migliorativi, 55%) giusta; P4 (21 ha il T piu alto, 35%) giusta: il piu alto e il 20; P5 (un valore 17-19 sotto 1,13, 30%) giusta; P6 (>= 2 valori 23-25 con T < 1,23, 50%) sbagliata: solo il 25; P7 (un valore con T > 1,53, 35%) SBAGLIATA: il 20 con 1,65.

## Lettura e limiti
- La leva `HL_strength_R` (21 contro 26) non e' un colpo di fortuna del singolo valore: tutti i valori 17-25 battono il controllo sia a 1 minuto sia a tick, e il rapporto tick/1 minuto resta 0,78-0,85 (nessun gonfiamento del 1 minuto).
- **Non e' una conferma indipendente:** W e T sono gli STESSI 26 mesi (2024-26, Nasdaq in rialzo), la leva e' stata scelta guardando quella finestra, il set e' di terzi con IS non noto. Contatore prove della famiglia US100_4: 46 (R50) + 18 = 64.
- Calando R salgono le operazioni (245 con 17 contro 157 con 26): piu segnali e DD piccolo a 0,1 lotti (0,07-0,12%), ma piu esposizione per un set non scalato al prezzo.
- Prossimo passo gia pronto: **R54** (`RIGA_UBS_R54.txt`: 21 e 23 contro 26 su `NASUSD_F_T` 2013-2022, 16 passate), il vero controllo fuori da questi 26 mesi. Poi correlazione con NasLory (stesso motore e mercato: attesa alta) e, solo se R54 regge, set PROP/MEDIO/ALTO con venerdi e nome scelto da Claudio PRIMA dell'uso.
- Nessun consiglio su taglie.
