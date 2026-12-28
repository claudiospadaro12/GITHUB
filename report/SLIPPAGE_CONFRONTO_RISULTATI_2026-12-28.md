# Confronto slippage FTMO (510359516) contro reale BCM (10105439) - 28/12/2026
Criteri e previsioni: `SLIPPAGE_CONFRONTO_CRITERI_2026-12-28.md`. Dati: `SLIPPAGE_CONFRONTO_DATI_2026-12-28.txt`, `..._INGRESSI_...csv` (zip `SLIPPAGE_CONFRONTO_20261228_0854`, 120 giorni, stesso VPS).

## Oro (XAUUSD), ingressi su ordine stop, USD/oncia
| | FTMO (n 11, 7 episodi, dicembre) | Reale (n 390, ott-dic, lotto mediano 0,01) |
|---|---|---|
| mediana | 0,67 | 0,17 |
| media | 1,57 (0,93 senza lo spike del 9/12) | 0,32 |
| 90 percentile / max | 2,72 / 7,94 | 0,70 / 3,91 |
| ritardo trigger-fill mediano / p90 | 1.108 / 1.743 ms | 174 / 209 ms |
| mediana in punti base | 1,84 | 0,42 |
Verdetto alla lettera dei cancelli: **FTMO PEGGIORE** (differenza mediana 1,42 bps, IC90 0,47..5,92, rapporto 4,4). Costo dello slippage sugli 11 ingressi FTMO circa 553 USD; con lo slippage mediano / medio del reale circa 61 / 114 USD.
**Limiti:** FTMO 11 ingressi (< 20 e < 10 episodi del kit); lotti 30 volte diversi; set e orari diversi (reale include altri sistemi); i 6 eventi appaiati (stesso fill entro 120 s) vanno al contrario (FTMO meno reale -1,89 bps; 21/12 reale +3,71 USD contro FTMO +0,16). La causa del ritardo non e nel dato (carico del server, EA nello stesso secondo, lotto). Non prova un'intenzione.
Altri simboli: indici FTMO slippage quasi zero (US30.cash -0,04 bps mediano, US100.cash 0,31, TSLA 0,79 su 1); reale senza ingressi stop su indici: non confrontabile. Commissione oro 2,375 FTMO contro 2,00 reale EUR/lotto.

## 28/12 YenZoe -492
Ingresso 162,232 -> fill 162,235 (0,2 bps): non e slippage. Chiusura a 162,061 con magic 779001 = Guardian (reason expert), prima dello SL 161,974 (perdita attesa circa -705): lockdown totale a 72.400 con equity ~72.371. Coerente con nessun pendente; da verificare nel giornale Esperti.

## Previsioni (P1-P7)
P1 reale >= 8 ingressi oro: giusta (390). P2 XAUUSD nessuna differenza: sbagliata (FTMO peggiore). P3 >= meta con tick: giusta (371/390). P4 >= 5 coppie: giusta (6). P5 commissione diversa: giusta (2,0 contro 2,375). P6 indici piu bassi dell'oro: FTMO si, reale non misurabile. P7 ritardo piu basso sul reale: sbagliata come previsione (45%): e piu basso (174 contro 1.108 ms). Giuste 4, sbagliate 2, 1 parziale.

## Prossimo
Ripetere ogni settimana (>= 20 ingressi e >= 10 episodi FTMO). Test utile: ordine di prova 0,01 lotti su oro con stop su FTMO a mercato aperto, per separare effetto lotto da effetto server; chiedere a FTMO il ritardo di esecuzione sugli stop. Nessun consiglio su taglie.
