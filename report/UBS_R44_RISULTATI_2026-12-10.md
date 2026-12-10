# UBS R44 - NasLory v2 su storico Nasdaq importato (NASUSD_F_T): RISULTATO (10/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR44_20261209_2355` (rilancio dopo l'import riuscito alle 23:36). Parser `backtest_pipeline/ubs_r44_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R44_2026-12-10.csv`. Criteri e previsioni scritti prima: `UBS_R44_CRITERI_2026-12-09.md` (soglie invariate). **14/14 passate valide, qualita 99-100%.**

## Cancello 0 - lo storico importato regge (PASSA)
Operazioni dal 01/10/2024 al 31/07/2026, MEDIO su `NASUSD_F_T` (importato) contro `NASUSD_T` (nativo, spread vero): n 166 contro 158 (rapporto 1,05, limite +-15%), PF 1,68 contro 1,80 (delta -0,12, limite 0,25), ingressi in comune entro 5 minuti stessa direzione 78% / 76% (limite 70%). Quindi le altre 12 passate si leggono come prova (con i limiti sotto).

## Risultati (MEDIO; PROP/ALTO sono lo stesso set scalato: PF identico)
| Finestra | Op | PF | Netto MEDIO | DD su 80k (PROP/MEDIO/ALTO) | Peggior giorno MEDIO/ALTO |
|---|---|---|---|---|---|
| 2013-15 (rialzo, fuori campione di Wim) | 323 | **0,78** | -13.558 | 11,2 / 22,3 / 37,2% | -2,47 / -4,11% |
| 2018 (calo 4 trim.) | 90 | 1,27 | +4.176 | 2,5 / 5,0 / 8,4% | -2,10 / -3,50% |
| 2020-21 (dentro l'IS di Wim) | 189 | 1,77 | +19.422 | 2,3 / 4,6 / 7,6% | -2,04 / -3,40% |
| 2022 (calo ~ -33%, dentro l'IS) | 91 | 1,64 | +8.416 | 2,8 / 5,7 / 9,6% | -2,32 / -3,91% |
PF MEDIO per anno: 2013 0,65 / 2014 0,92 / 2015 0,83 / 2018 1,27 / 2020 2,38 / 2021 1,31 / 2022 1,64. 2013-15 + 2018 insieme: PF 0,88 su 413 op (-9.382).

## Cancelli
1. Valide e operazioni: PASSA (14/14; minimo 90 op).
2. DD <= 1,5x obiettivo: **FALLISCE solo 2013-15** (11,2 / 22,3 / 37,2% contro 4,5 / 9 / 15%); le altre 9 passate sono dentro. Ordine PROP < MEDIO < ALTO: passa.
3. PF MEDIO >= 1,00 in ogni finestra: **FALLISCE (2013-15: 0,78)**; PF MEDIO >= 1,15 su 2013-15 + 2018: **FALLISCE (0,88)**.
4. Peggior giorno ALTO <= 5%, MEDIO <= 4%: PASSA (max ALTO -4,11%, MEDIO -2,47%).
5. Weekend <= 2 per anno: PASSA alla lettera (2013-15: 2 in 3 anni = Venerdi Santo 2013 e 2015; 2020-21: Black Friday 26/11/2021; 2022: 2, di cui Pasqua 14-17/04 e **18/03/2022 ven 19:25 -> lun 08:18, un weekend vero non festivo**: la chiusura del venerdi 20:30 non l'ha chiuso, NON diagnosticato).
**Verdetto: NON PROMOSSO come robusto fuori dal rialzo 2024-26.** Il vantaggio c'e nelle finestre 2018, 2020-21, 2022 (PF 1,27-1,77) ma la sola finestra davvero fuori campione di Wim con un lungo rialzo (2013-15) perde.

## Previsioni (8 su 9 giuste)
P1 controllo superato (55%): giusta. P2 PF 2013-15 >= 1,15 (45%): non avvenuta, giusta. P3 2018 >= 1,00 (55%): giusta (1,27). P4 2022 >= 1,00 (55%): giusta (1,64). P5 DD entro 1,5x in tutti e 12 (30%): non avvenuta, giusta. P6 PF 2013-15 < PF 2020-21 (65%): giusta. P7 ordine PROP<MEDIO<ALTO (90%): giusta. **P8 peggior giorno ALTO <= 5% ovunque (40%): avvenuta, sbagliata.** P9 nessuna passata sotto il minimo (60%): giusta.

## Limiti da leggere con i numeri
- **Il set e in PUNTI e non e scalato al prezzo:** nel 2013-15 il Nasdaq sta a 2.800-4.700 contro 17.000-26.000 del 2024-26: stop e distanze in punti pesano 4-6 volte di piu in percentuale e il lotto reale e 3-6 volte piu grande (MEDIO mediano 33 lotti nel 2013 contro 5,3 nel 2024-26). Il DD del 2013-15 e il PF 0,78 sono quindi il set cosi com'e a quel livello di prezzo, non un test pulito del 'segnale'. NON MISURATO come andrebbe con parametri in percentuale.
- Spread fisso 1,80 punti (mediana del clone 2024-26): nel 2013-15 su 3.000 punti e relativamente piu caro del vero. Volume = proxy, 1 minuto (non tick), 2023 degradato, 2026 fino al 31/07.
- 2020-21 e 2022 sono DENTRO l'IS di Wim (2020-23): non sono fuori campione. Un solo edge, set di terzi, nessuna promozione automatica.
- Quel che conta per la flotta: NasLory resta un diversificatore del rialzo recente; gli anni in calo 2018 e 2022 reggono (PF 1,27 / 1,64) ma con 90 operazioni ciascuno.
