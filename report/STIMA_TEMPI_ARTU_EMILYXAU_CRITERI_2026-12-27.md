# Stima dei tempi per superare una FTMO 2-Step con GoldenArtu + EmilyXau (criteri e previsioni, scritti PRIMA)

Data: 27/12/2026. Origine: il PDF "CHALLENGE_FTMO_vs_IFUNDS_PER_CLAUDIO" dava 4-6 / 3-4 / 1-2 mesi di passaggio con rendimenti annui +8/+12/+18%. Aritmetica: 10% + 5% a quei rendimenti richiede ~22 / 15 / 10 mesi. Qui si misura con le operazioni vere.

## Dati e metodo
- Operazioni vere di EmilyXau (report R58, set PROP e MEDIO con venerdi, 1 minuto, 80.000) e di GoldenArtu (simulatore FTMO, R per operazione), con lotti/rischio FISSI in % di 80.000 (niente composizione).
- Slippage: A nessuno (tester), B medio misurato (oro ingresso 1,95 / uscita SL 0,32 USD/oncia), M meta di B, C stress (4,286 / 0,745). Stessa formula di `emilyxau_artu_combinato.py`.
- Finestre: 2020-26 (partenze mensili 01/2020-05/2025, orizzonte fino al 01/11/2026) e 2013-15 (oro in calo; partenze 01/2013-06/2014, orizzonte fino al 31/12/2015). Artu 0,9% e 1,0% per operazione.
- Regole FTMO 2-Step: Fase 1 +10%, Fase 2 +5%, minimo 4 giorni con operazioni per fase, perdita totale 10% statica, giornaliero 5%. Fallita = serie chiusa che tocca -9,5% totale o -4,7% in un giorno (soglie del Guardian: stop definitivo, scelta prudente). La Fase 2 parte il giorno dopo la Fase 1 con saldo di nuovo 80.000.
- Esiti per partenza: completata (entrambe le fasi), fallita, non finita entro i dati. Tempi = giorni di calendario dalla partenza.
- Limiti dichiarati prima: perdite sui soli profitti CHIUSI (niente flottante: Emily non ha la serie intraday), rischio fisso, una finestra con oro in rialzo + una con oro in calo, set community sul motore di terzi, partenze mensili sovrapposte (campione effettivo piccolo).

## Previsioni (probabilita che si verifichino)
- P1: con slippage B meno del 10% delle partenze completa la Fase 1 entro i dati (90%).
- P2: con slippage A il tempo mediano della sola Fase 1 supera 365 giorni (70%).
- P3: nessuna combinazione finestra/slippage ha tempo mediano totale (due fasi) sotto 6 mesi (95%).
- P4: con slippage M (meta) meno del 50% delle partenze completa entrambe le fasi (70%).
- P5: con slippage B almeno il 10% delle partenze fallisce (60%).
- P6: Emily MEDIO accorcia i tempi rispetto a PROP in A ma aumenta le fallite in B (65%).
