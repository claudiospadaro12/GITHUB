# UBS R54, conferma storica della leva HL_strength_R su US100_4 (12/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR54_20261212_1337`, 16/16 passate valide (qualita 99-100%), `backtest_pipeline/ubs_r54_parse.py`, dati `UBS_NOTTE/RISULTATI_R54_2026-12-12.csv`. Criteri e previsioni: `UBS_R54_CRITERI_2026-12-12.md` (scritti prima).

## Risultati (US100_4, H1, 1 minuto, lotto 0,1, `NASUSD_F_T`, PF / operazioni)
| Finestra | R=26 (controllo) | R=21 | R=23 | PF(21)-PF(26) |
|---|---|---|---|---|
| 2013-15 | 0,64 / 262 | 0,73 / 333 | 0,75 / 297 | +0,09 |
| 2018 | 1,40 / 79 | 1,59 / 97 | 1,42 / 83 | **+0,19** |
| 2020-21 | 1,59 / 171 | 1,49 / 209 | 1,56 / 195 | -0,10 |
| 2022 | 1,56 / 82 | 1,45 / 96 | 1,52 / 89 | -0,11 |
| Aggregato (profitti lordi / perdite lorde) | 1,018 | 1,060 | 1,084 | +0,042 |

## Cancelli
- **Gate 0 (validita storico importato): PASSA sulla sovrapposizione vera (dal 01/10/2024, come R44).** 26: T 137 op PF 1,36 / F 147 op PF 1,33 (rapporto 1,07, dPF -0,03, ingressi comuni T->F 77%, F->T 72%); 21: T 171 / 1,68, F 183 / 1,67 (1,07, -0,01, 80% / 75%). **Alla lettera sulla finestra delle passate (2024.01-2026.08) NON passerebbe:** il clone nativo `NASUSD_T` parte il 26/09/2024, quindi F ha 207/251 operazioni contro 137/171 (rapporto 1,5). Errore di disegno mio (la finestra G doveva partire dal 10/2024); lo dichiaro e uso la sovrapposizione come in R44.
- **Gate 1 (conferma storica): NON PASSA.** Migliorativo (>= +0,10) in 1 finestra su 4 (2018); aggregato +0,042 < +0,10.
- **Gate 2 (nessun tracollo > 0,15): passa** (peggiore -0,11).
- **Gate 3 (23 coerente): passa con la tolleranza di 0,05** (1,084 contro intervallo 1,018-1,060 piu 0,05); lettura debole.
- Verdetto: **il 21 NON e confermato nel passato.** Nel 2020-22 e peggiore del 26, nel 2013-15 e piu alto ma sotto 1 (set in punti non scalato al prezzo: Nasdaq 2.800-4.700, stop pesanti), nel 2018 meglio. Il miglioramento di R50/R53 (tick 1,13 -> 1,53; sullo storico F 2024-26 1,33 -> 1,67) resta specifico del 2024-26, cioe la finestra su cui e stato scelto.

## Previsioni: 5 su 7 giuste
P1 (gate 0 passa 65%): giusta sulla sovrapposizione. P2 (conferma 35%): giusta, non avvenuta. P3 (aggregato 21 > 26, 55%): giusta. P4 (almeno una finestra con PF(26) >= 1,20, 50%): giusta. P5 (23 coerente, 45%): sbagliata, avvenuta. P6 (< 30 op, 25%): giusta, non avvenuta. P7 (2013-15 PF(21) < 1, 40%): sbagliata, avvenuto.

## Letture e limiti
- Edge del US100_4 sul passato: PF 1,4-1,6 in 2018/2020-22 anche col controllo 26, ma 2013-15 sotto 1 (0,64-0,75, DD 0,5%): il set non regge in tutti i regimi, e non e fuori campione per Wim (IS ignoto).
- Contatore prove famiglia US100_4: 46 + 18 + 16 = 80.
- Una leva trovata su una finestra e non confermata altrove e un adattamento: **non si adotta R=21 come miglioramento**; US100_4 resta con R=26 originale (tick 1,13, cade sul cancello 1,15 di R34B). Niente correlazione con NasLory ne set PROP/MEDIO/ALTO per US100_4. Nessun consiglio su taglie.
