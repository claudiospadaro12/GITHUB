# UBS R69: 8 set argento di terzi, risultato (16/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR69_20261216_0157`, parser `backtest_pipeline/ubs_r69_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R69_2026-12-16.csv`. 40/40 passate valide (qualita 96-100%). Criteri e previsioni: `UBS_R69_CRITERI_2026-12-15.md` (soglie invariate).

## Esito: 0 set su 8 passano i cancelli
| Set | TF set | A 2010-15 PF/op | B 2016-19 | C 2020-26 | T tick 2025-26 (U 1 min) | DD max (su 100k) | Motivo |
|---|---|---|---|---|---|---|---|
| S1 AGA04 | H2 | 0,81 / 293 | 0,69 / 143 | 1,11 / 333 | 0,96 / 92 (1,06) | 10,6% | G1 A e B < 1,15, G2, G3 |
| S2 AGA06 | H2 | 0,72 / 283 | 0,56 / 119 | 1,02 / 332 | 0,73 / 90 (0,75) | 16,0% | G1, G2, G3 |
| S3 AGA09 | H2 | 0,78 / 313 | 0,60 / 134 | 0,95 / 359 | 1,11 / 95 (1,16) | 16,7% | G1, G2, G3 |
| S4 AGA12 | H2 | 0,94 / 379 | 0,59 / 141 | 1,01 / 430 | 0,71 / 121 (0,75) | 17,2% | G1, G2, G3 |
| S5 AGX09 | H8 | 0,89 / 173 | 0,43 / 50 | 1,07 / 221 | 1,14 / 53 (1,23) | 8,9% | G1 A e B; G2 per 0,01 (rapporto T/U 0,93 ok) |
| S6 DS | D1 | 1,58 / 13 | 0 op | 1,94 / 17 | 1,90 / 17 (1,94) | 11,9% | G1 un solo blocco giudicabile, DD |
| S7 Kg | D1 | 1,77 / 15 | 0 op | 4,75 / 20 | 4,27 / 21 (4,75) | 15,8% | G1 solo 35 operazioni (< 100), DD |
| S8 SILVERR3 | H4 | 0 op | 0 op | 0,47 / 6 | 0,42 / 6 | 13,4% | NG: 6 operazioni in tutto |

## Letture
- **I 5 set multi-giorno di Till (H2/H8) NON hanno vantaggio:** PF 2010-19 sempre < 1 (0,43-0,94), 2020-26 intorno a 1 (0,95-1,11), tick 0,71-1,14. Lo swap BCM di oggi mangia piu del netto (C: swap -2.667..-7.753 su netto +345..+3.151), ma anche senza swap il PF 2010-19 resta sotto 1 (netto -3.143..-16.246 con swap -3.480..-11.779: senza swap restano negativi in A/B per S2, S4 e S5; PF senza swap non calcolato). Weekend: 45-110 posizioni per blocco C = non Friday-safe.
- **DS e Kg (D1, set hangsan): PF alti ma 13-21 operazioni per blocco, lotto 1-2 (non 0,1: il lotto scala col saldo/prezzo), DD 12-16%.** Non giudicabili come campione: 30 e 35 operazioni in 17 anni contro 127 e 156 dichiarate nell'Excel di Zairex (probabile periodo/broker/volume diverso). Nessuna stima di vantaggio.
- **SILVERR3 (H4): 6 operazioni contro 456 dichiarate: non replicato**, set non utilizzabile cosi com'e (causa non diagnosticata).
- **Operazioni dei set Till: 734-950 in A+B+C contro 1.159-1.462 dichiarate** (stesso ordine di grandezza, ~0,6x): i set H2 girano su grafico H1 e leggono il loro TF (16386 = H2); il PF dichiarato non si riproduce.
- Argento fortemente correlato con l'oro e rialzo 2025: nessun set aggiunge una gamba scorrelata.

## Previsioni (scritte prima)
- P1 (>= 3 set passano, 40%): NON avvenuta, 0 su 8 = giusta.
- P2 (4 set Till H2 >= 100 operazioni in C, 75%): avvenuta (333, 332, 359, 430) = giusta.
- P3 (DS e Kg NG in >= 2 blocchi su 3, 70%): DS si (A 13, B 0), Kg no (A 15, B 0 = solo 1 NG): alla lettera sbagliata.
- P4 (blocco A il piu debole, 60%): NON avvenuta, il piu debole e B (PF mediano A 0,85, B 0,50, C 1,05) = sbagliata.
- P5 (rapporto T/U < 0,9 nei 4 Till H2, 65%): NON avvenuta (0,91, 0,97, 0,96, 0,95) = sbagliata.
- P6 (PF senza swap supera il PF con swap di >= 0,10 in >= 3 set, 55%): NON MISURATO (PF senza swap non calcolato); il netto senza swap e +4.000..+8.100 nei 5 set multi-giorno in C contro +345..+3.151, quindi probabile si.
- P7 (nessun set con 3 blocchi su 3 >= 1,15 e tick >= 1,15, 50%): avvenuta (nessuno) = giusta.
- P8 (stop AGA04/06/09/12 < 0,25 USD, 55%): NON MISURATO (le distanze non sono nel report: Exit_stop 64,5 / 172 / 172 / 129 in unita del set, TF H2).
Giuste 3 su 6 valutabili (P1, P2, P7); sbagliate P3, P4, P5.

## Conclusione
Argento di terzi (8 set disponibili) CHIUSO senza candidati. Contatore prove argento +40. Restano 11 set argento non nel container (4h4xag, 5h4xag, 8h4xag, 10h4xag, 4h1xag, 4d1xag, XAG(2), storyG D1): solo se Claudio manda i file. Nessun consiglio su taglie.
