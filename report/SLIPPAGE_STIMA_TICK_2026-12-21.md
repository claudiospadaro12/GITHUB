# Stima dello slippage per il Monte Carlo (21/12/2026)

**Cosa misura:** quanto slippage d'ingresso c'e' nel tester a tick rispetto al reale della challenge, e quale "x" del Monte Carlo (`MONTECARLO_FLOTTA_RISULTATI_2026-12-21.md`) corrisponde alla realta'. Nessun test lanciato: solo report gia' in mano (R70 C0T/C0U, R37 S3MT/S3MB) e i fill reali (`SLIPPAGE_CHALLENGE_DATI_2026-12-19.csv`).

## Misure
| Fonte | n | media USD/oz | mediana | p90 | max |
|---|---|---|---|---|---|
| Reale, ingressi stop oro (challenge 03-18/12) | 6 | 2,48 (IC90 bootstrap 0,8-4,8) | 1,73 (0,4-5,3) | - | 7,94 |
| Reale, stessi senza lo spike del 09/12 | 5 | 1,38 | - | - | - |
| Reale, uscite SL oro | 11 | 0,26 (0,00-0,55) | 0,13 | - | - |
| Tester tick, Emily (R70 C0T) | 175 | 0,54 | 0,09 | 1,13 | 13,15 |
| Tester tick, Stefy (R37 S3MT) | 202 | 0,50 | 0,08 | 1,21 | 12,83 |
| Tester 1 minuto (Emily, Stefy) | 175/198 | 0,00 | 0,00 | 0,00 | 0,00 |

Netto per operazione, tick contro 1 minuto, stessa finestra 2025-26: Emily 90,2 contro 87,7 EUR (+0,08 USD/oz a favore del tick), Stefy 113,5 contro 130,7 EUR (-0,41 USD/oz; 202 contro 198 operazioni).

## Letture
1. **Il tick NON sposta il netto per operazione in modo apprezzabile** rispetto al 1 minuto (da +0,08 a -0,41 USD/oz, rumore dello stesso ordine): lo slippage del tester (0,5) e' quasi tutto in poche operazioni e non si vede nella media.
2. **Correzione di quanto avevo scritto nel Monte Carlo ("intervallo di lavoro x0,5-0,75" perche' il tick include 0,54 USD/oz):** i report usati nel Monte Carlo sono a **1 minuto, slippage zero**: per loro vale il reale pieno. L'argomento del tick non si applica. L'intervallo x0,5-0,75 era troppo ottimistico.
3. Scala del Monte Carlo (x1 = 2,5 USD/oz ingresso + 0,3 uscita): media reale = x1 (IC90 x0,3-x1,9); senza lo spike unico x0,55; mediana x0,7. Per report a tick il residuo reale-tester e' circa 2,0 USD/oz = x0,8 (la media), x0,5 (la mediana).
4. **Intervallo onesto: x0,55-1,0**, dove il Monte Carlo (K=1) da' da circa 90% a 39% di passate e da 3% a 43% di fallite. Con 6 fill (3 nello stesso spike) non si puo' stringere di piu'.

## Limiti
6 ingressi e 11 uscite d'oro in 16 giorni, un dicembre di inversione; le uscite SL di Emily/Stefy sono su stop trascinati; il tester tick sottostima le code (max 13 contro 7,9 reale su 6 fill: la coda reale non e' esclusa). Serve piu' campione (altre 3-4 settimane di fill) e una seconda rimisura quando c'e'.

Nessun consiglio su taglie.
