# UBS R67: i 3 EA Tesla nostri (KiraTsla, ArtùTsla, JackTsla) nel tester — risultati (15/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR67_20261215_1959`, parser `backtest_pipeline/ubs_r67_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R67_2026-12-15.csv` e `CANCELLI_R67_2026-12-15.csv`. Criteri e previsioni scritti prima: `UBS_R67_CRITERI_2026-12-15.md`. 36/36 passate valide, qualita 97%, 0 posizioni aperte a fine passata. Selezione per stagione (S con ingresso in ora legale USA, I altrimenti) come R66.

## Scoperta principale: il tester non puo provare MEDIO e ALTO (tetto di 100 azioni)
Nei report il volume di ogni operazione e **100** per MEDIO e ALTO di tutti e 3 gli EA (MEDIO e ALTO danno risultati IDENTICI al centesimo): `MaxLots` 107-257 non viene rispettato perche il volume massimo del simbolo personalizzato `TSLAD_T` (clone di `NASUSD_T`) e 100. Il PROP (54-77 azioni) e invece esatto al 100% delle operazioni. **Correzione della mia nota precedente: i test R65/R66 non erano a "99 azioni" ma a 100 (tetto del simbolo); le azioni dei profili erano calcolate su 99: errore del 1%.** Per provare MEDIO/ALTO serve alzare `SYMBOL_VOLUME_MAX` di `TSLAD_T` (FTMO: TSLA max 10.000) e rilanciare le 24 passate MEDIO/ALTO.

## Cosa si misura
| EA | Profilo | Azioni (set) | Volume nel tester | DD equity su 80.000 | x obiettivo | PF A / B | Peggior giorno chiuso |
|---|---|---|---|---|---|---|---|
| KiraTsla | PROP | 68 | 68 | 3,00% | 1,00 | 1,25 / 1,46 | 0,56% |
| KiraTsla | MEDIO | 136 | 100 (tetto) | 4,41% | 0,73* | 1,25 / 1,46 | 0,82% |
| KiraTsla | ALTO | 227 | 100 (tetto) | 4,41% | 0,44* | 1,25 / 1,46 | 0,82% |
| ArtùTsla | PROP | 54 | 54 | 3,02% | 1,01 | 1,45 / 1,28 | 0,66% |
| ArtùTsla | MEDIO | 107 | 100 | 5,59% | 0,93* | 1,45 / 1,28 | 1,22% |
| ArtùTsla | ALTO | 179 | 100 | 5,59% | 0,56* | 1,45 / 1,28 | 1,22% |
| JackTsla | PROP | 77 | 77 | 2,99% | 1,00 | 1,88 / 1,55 | 0,79% |
| JackTsla | MEDIO | 154 | 100 | 3,88% | 0,65* | 1,88 / 1,55 | 1,03% |
| JackTsla | ALTO | 257 | 100 | 3,88% | 0,39* | 1,88 / 1,55 | 1,03% |

\* valori non validi: volume troncato a 100. Estrapolando linearmente dal PROP, MEDIO e ALTO darebbero circa 6% e 10% di DD (per costruzione); NON misurato.

## Cancelli (scritti prima)
- G0 passate valide, qualita >= 95%, >= 40 op in A e B: **passa** (tutti e 3).
- G1 lotto = MaxLots in >= 95% delle operazioni: **fallisce** per MEDIO/ALTO (cap 100); PROP 100%.
- G2 MEDIO riproduce R66 (op +-3%, PF +-0,08): passa (banale: stesso volume 100).
- G3 DD 0,8-1,2x l'obiettivo: **PROP passa (1,00 / 1,01 / 1,00)**; MEDIO/ALTO non valutabili (cap).
- G4 linearita: non valutabile (cap).
- G5 giorno peggiore (PROP <= 1,5%, MEDIO <= 3%, ALTO <= 5%): passa, ma a lotti troncati per MEDIO/ALTO (non una prova).
- G6 notte (>= 99,6% stesso giorno, 0 posizioni aperte a fine): passa.
- G7 PF MEDIO >= 1,20 in A e B: passa (Kira 1,25/1,46, Artu 1,45/1,28, Jack 1,88/1,55).
**Esito: nessun EA passa tutti i cancelli; PROP e confermato, MEDIO/ALTO da rifare dopo aver alzato il volume massimo del simbolo.**

## Altre misure
- **Weekend:** 0 posizioni per KiraTsla e JackTsla; ArtùTsla 1 sola operazione (29/11/2024 -> 02/12/2024, Black Friday a mezza giornata) in ciascun profilo: caso del FestiviGuard, i magic 995011-995033 non sono ancora nei suoi default.
- **Correlazione mensile MEDIO (profitti chiusi):** KiraTsla-ArtùTsla 0,52, KiraTsla-JackTsla -0,02, ArtùTsla-JackTsla 0,17: KiraTsla e ArtùTsla non sono del tutto indipendenti (R66: BKD e V07). 
- **Nozionale/margine (prezzo massimo d'ingresso ~476-495 USD, margine FTMO 30%):** PROP 26-38k di nozionale (margine 10-14% di 80.000); MEDIO 53-76k (20-29%); ALTO 88-127k (33-48%). Il margine non e provato nel tester BCM.
- Anni positivi (2021-2026): Kira 5/6, Artu 6/6, Jack 6/6.

## Previsioni (scritte prima)
P1 partono tutte e aprono operazioni (85%): giusta. P2 lotto = MaxLots per tutti e 9 (85%): sbagliata (cap 100). P3 MEDIO riproduce R66 (75%): giusta. P4 DD 0,8-1,2x per tutti e 9 (55%): sbagliata. P5 linearita (80%): sbagliata. P6 giorno peggiore (55%): giusta (con riserva: lotti troncati). P7 stesso giorno >= 99% (90%): giusta. P8 PF MEDIO >= 1,20 (70%): giusta. P9 tutti e 9 passano G1-G7 (25%): giusta (non e successo). P10 ALTO sopra il 5% in almeno un EA (35%): giusta (non e successo, ma non e provato a lotto vero). **7 su 10.**

## Limiti
1 minuto non tick; set di terzi probabilmente in campione; un solo titolo, un solo feed Dukascopy; spread fisso 13 punti; MEDIO/ALTO non provati; nome e magic congelati (KiraTsla 995011-13, ArtùTsla 995021-23, JackTsla 995031-33); FestiviGuard senza 995xxx. Nessun consiglio su taglie.
