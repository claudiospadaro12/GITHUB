# Giornata peggiore insieme NasLory + DowCla — criteri e previsioni (09/12/2026, scritti PRIMA del calcolo)

**Domanda (Claudio):** quanto perde, nel peggior giorno, un conto 80.000 che gira NasLory e DowCla insieme?
**Dati:** operazioni vere dei report del tester BCM (NasLory R33 `*FW`, DowCla R29 `*F60`, 1 minuto), flottante con barre M1 del Nasdaq (HistData, fino al 31/07/2026) e del Dow (US30.cash FTMO) sul orologio FTMO (stesso metodo di `nas_serie.py` / `dow_serie.py`). Finestra comune: 2024-09-26..2026-07-31 (NasLory); Dow anche 2020-26 da solo.
**Misure:**
1. **Equity congiunta al minuto** E_nas(t)+E_dow(t) (profitto realizzato nel giorno + flottante), minimo del giorno in % di 80.000; 9 coppie di profili (PROP/MEDIO/ALTO x PROP/MEDIO/ALTO).
2. Confronto con la somma dei due minimi giornalieri separati (limite prudente: assume che i minimi coincidano) e con il peggior giorno di ciascuno.
3. **Coincidenza forzata (stress):** peggior giorno Dow di tutta la storia 2020-26 + peggior giorno NasLory (limite superiore teorico).
4. **Rimescolamento:** 2.000 allineamenti casuali dei giorni NasLory contro i giorni Dow della finestra comune: 99° percentile del peggior giorno congiunto (se la correlazione stimata su 22 mesi fosse sbagliata).
**Soglie di lettura (non cancelli di promozione):** 4,0% (margine interno) / 4,7% (Guardian) / 5,0% (limite FTMO giornaliero). Baseline = 80.000 fissi (FTMO usa saldo/equity di inizio giorno: differenza non misurata).
**Previsioni:** P1 peggior giorno congiunto MEDIO/MEDIO fra 2,0% e 2,6% (prima misura 2,41% come somma dei minimi). P2 il peggior giorno congiunto reale e <= la somma dei minimi separati in tutte le 9 coppie. P3 ALTO/ALTO supera il 4,0% almeno nella coincidenza forzata. P4 MEDIO/MEDIO nella coincidenza forzata resta sotto il 4,7%. P5 99° percentile del rimescolamento MEDIO/MEDIO sotto il 4,0%.
**Limiti dichiarati:** 22 mesi con indici in rialzo; flottante M1 (non tick); gap del lunedi/slippage non simulati; baseline fissa 80.000.
