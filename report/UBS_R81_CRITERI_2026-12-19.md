# UBS R81: ritardo di esecuzione sul tester, GoldenEmily e StefyGold (19/12/2026) - criteri e previsioni scritti PRIMA

Domanda: se il tester simula un ritardo di esecuzione, gli ingressi a stop di Emily e Stefy (oro H1) sbandano come nel reale (media circa 2,5 USD/oz sull'ingresso)? E il PF a tick scende dove lo ha messo la sottrazione di `SLIPPAGE_PF_RISULTATI_2026-12-19.md` (Emily 1,06 / Stefy 1,03 a x1)?

## Prove (10 passate a tick reali, XAUUSD BCM, 2025-01..2026-11-13, deposito 80.000, motore UBS 9.5)
- Set: `GoldenEmily_MEDIO_F.set` (R70/R25) e `StefyGold_MEDIO.set` (R37), cosi come provati (override Risk=0 e ForceSymbol come in R70/R37).
- `ExecutionMode` del tester: 0 (controllo, deve riprodurre C0T R70: 175 op PF 2,67; S3MT R37: 202 op PF 2,56), 50, 250, 1000 ms e -1 (ritardo casuale). Variante del tester `ANNO80K_WIM_TESTER_SEL_DELAY.ps1`: cambia solo la riga ExecutionMode del .ini (da `$env:ABTG_EXECMODE`).
- Per ogni passata: PF, operazioni, netto; slippage di ingresso per ordine dei deal `in` contro il prezzo dell'ordine stop quando il report lo permette (altrimenti confronto dei netti). Cancelli:
  - C1 controllo riprodotto: operazioni +-3% e PF +-0,05 contro i riferimenti.
  - C2 il ritardo "realistico" (50-250 ms) taglia il PF almeno del 10% rispetto al controllo oppure no (misura, non soglia di accettazione).
  - C3 un valore di ritardo e "compatibile col reale" se il PF scende a 1,00-1,35 (Emily) e 1,00-1,30 (Stefy), cioe nella fascia tra x0,5 e x1 della sottrazione (Emily 1,71-1,06, Stefy 1,64-1,03).

## Previsioni (probabilita)
- P1: il controllo (mode 0) riproduce i riferimenti entro i cancelli: 75%.
- P2: con 50 ms il PF scende meno del 5% (il tester a tick fa gia eseguire lo stop al primo tick, il ritardo pesa poco): 55%.
- P3: con 1000 ms il PF di Emily scende sotto 1,35: 60%.
- P4: con 1000 ms il PF di Stefy scende sotto 1,30: 60%.
- P5: il ritardo casuale (-1) dia un PF compreso fra il 250 ms e il 1000 ms: 50%.
- P6: nessuna delle 8 passate con ritardo sale sopra il controllo di oltre il 3%: 70%.
- P7: nessun ritardo porta il PF sotto 1,00 (non riproduce il x1 della sottrazione): 65%.

## Limiti dichiarati
- Il ritardo del tester sposta il tempo di esecuzione dopo il segnale, ma non riproduce spike e liquidita di una barra del reale: puo sottostimare lo slippage di giornate come il 09/12 e il 16/12.
- Il significato esatto di `ExecutionMode=-1` nel tester MT5 e un ritardo casuale deciso dal tester: non e verificato qui.
- Una sola finestra (2025-26, oro in rialzo), set di terzi.
- Nessuna modifica ai set; nessun consiglio su lotti.
