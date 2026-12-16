# Indicatore di ciclo PL_CICLO_HTF_V08_8: esportazione dal tester (zip CICLOEXP_20261216_183304)

Indicatore usato come scatola nera (hash uguale al file ricevuto, input di default). Oro BCM, 3 corse: M15 e M5 2025-07-01..2026-11-12 (32.395 e 96.333 barre), M1 2026-06-01..2026-11-12 (161.761 barre). Compilazione EA 0 errori.

## Risultati
1. **Buffer:** b0 = b1 = valore del ciclo (min -44 / max +44, media ~0); b2 = 0 sempre (indice colore non informativo: il colore e il segno); b3..b11 vuoti.
2. **Ridisegno: NESSUNO sulle barre chiuse.** I valori letti alla chiusura della barra (shift 1) coincidono al centesimo con i valori FINALI delle ultime 1.500 barre, in tutte e tre le corse (differenza massima 0,0). Limite: confronto su 1.500 barre per timeframe, non sull'intera storia; la barra in formazione non e stata misurata.
3. **Il ciclo cambia segno spesso:** ~18% delle barre (una campana ogni ~5-6 barre in ogni timeframe).
4. **Ricostruzione in Python (approssimata, NON esatta):** composito = somma pesata dei 4 stocastici (K/Slow/peso 5/3/4,1, 14/3/2,5, 45/14/1,0, 75/20/4,0; %K con media semplice di `Slow` barre) meno la sua SMA(9). Correlazione col valore reale 0,958-0,963; segno uguale nel 92-93% delle barre, pendenza uguale nell'89%; ampiezza reale ~1,37x la mia (std 14,9 contro 10,9), pesi ricavati dalla regressione coerenti coi pesi degli Input (coeff./peso ~0,1 per tutti e 4). Residuo (rmse ~4 su ±40) non spiegato: variante di stocastico, prezzo usato o normalizzazione diversi. Provate: media MT5 a somma, SMA, EMA, RMA, nessuna media: la migliore SMA.

## Conseguenza per il test di Midas
- Con il ciclo reale esportato: solo 17 mesi (M15/M5) e 5 mesi (M1), un solo regime (oro in rialzo).
- Con la ricostruzione: 22 anni, ma 7-8% delle barre con segno sbagliato (cicli allineati su 3 timeframe: errore composto circa 20%): il test dira se la regola ha un vantaggio, non il PF vero di Midas.
- Terza via: EA Midas completo nel tester BCM (oro dal 2004), che legge il ciclo vero con iCustom (input "Timeframe del ciclo" = M5/M15 su grafico M1): fedele, ma da scrivere e lento.
